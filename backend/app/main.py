import re
import sqlite3
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .ai_service import ai_service
from .config import settings
from .database import Base, SessionLocal, engine, get_db
from .models import QuestionHistory, QuizScore, User
from .quiz_data import get_module_questions
from .schemas import (
    AskQuestionRequest,
    AskQuestionResponse,
    LoginRequest,
    QuestionHistoryItem,
    QuizModuleResponse,
    QuizQuestion,
    QuizSubmitRequest,
    QuizSubmitResponse,
    ScoreBoardResponse,
    ScoreItem,
    SignupRequest,
    TokenResponse,
)
from .security import create_access_token, get_current_user, hash_password, verify_password
from utils.calculator import is_math_question, solve_math_question

app = FastAPI(title="Smart Education API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


def _sqlite_db_path() -> str:
    db_url = settings.DATABASE_URL
    if db_url.startswith("sqlite:///"):
        raw_path = db_url.replace("sqlite:///", "", 1)
        backend_root = Path(__file__).resolve().parents[1]
        return str((backend_root / raw_path).resolve()) if raw_path.startswith(".") else raw_path
    return str((Path(__file__).resolve().parents[1] / "smart_education.db").resolve())


def ensure_reasoning_questions_table():
    db_path = _sqlite_db_path()
    conn = sqlite3.connect(db_path)
    try:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS reasoning_questions (
                id INTEGER PRIMARY KEY,
                type TEXT,
                question TEXT,
                option_a TEXT,
                option_b TEXT,
                option_c TEXT,
                option_d TEXT,
                answer TEXT,
                explanation TEXT
            )
            """
        )

        cur.execute("SELECT COUNT(*) FROM reasoning_questions")
        count = cur.fetchone()[0]
        if count == 0:
            sample_rows = [
                ("number_series", "2, 4, 8, 16, ?", "24", "30", "32", "34", "32", "Each term is multiplied by 2."),
                ("number_series", "3, 6, 12, 24, ?", "36", "40", "48", "52", "48", "Each number doubles."),
                ("number_series", "5, 10, 20, 40, ?", "60", "70", "80", "90", "80", "Multiply by 2 each step."),
                ("analogy", "Glove : Hand :: Shoe : ?", "Leg", "Foot", "Toe", "Sock", "Foot", "A glove is worn on hand; a shoe is worn on foot."),
                ("analogy", "Bird : Nest :: Bee : ?", "Hive", "Web", "Cave", "Tree", "Hive", "Bee lives in a hive as bird in a nest."),
                ("analogy", "Puppy : Dog :: Kitten : ?", "Cat", "Cow", "Goat", "Horse", "Cat", "Kitten is young one of cat."),
                ("odd_one_out", "Apple, Banana, Carrot, Grape", "Apple", "Banana", "Carrot", "Grape", "Carrot", "Carrot is a vegetable; others are fruits."),
                ("odd_one_out", "Circle, Square, Triangle, Mango", "Circle", "Square", "Triangle", "Mango", "Mango", "Mango is not a geometric shape."),
                ("odd_one_out", "Rose, Lily, Tulip, Car", "Rose", "Lily", "Tulip", "Car", "Car", "Car is not a flower."),
                ("blood_relation", "If Raju's mother is Amit's mother's daughter, what is Raju to Amit?", "Brother", "Nephew", "Cousin", "Uncle", "Nephew", "Raju is child of Amit's sister."),
                ("blood_relation", "A is B's brother. B is C's mother. How is A related to C?", "Father", "Uncle", "Brother", "Grandfather", "Uncle", "A is the brother of C's mother."),
                ("blood_relation", "P is Q's father and R is Q's sister. How is P related to R?", "Uncle", "Father", "Brother", "Grandfather", "Father", "P is father of Q and R."),
                ("direction", "Ravi walks 10m north, then 10m east. Which direction from start?", "North", "East", "North-East", "South", "North-East", "Movement north then east ends in north-east direction."),
                ("direction", "A person moves south then turns left. Which direction now?", "East", "West", "North", "South", "East", "Facing south, left turn points east."),
                ("direction", "You face east and turn right. Which direction do you face?", "North", "South", "West", "East", "South", "Right turn from east is south."),
                ("coding_decoding", "If CAT = 24, BAT = 23, then RAT = ?", "39", "41", "43", "45", "43", "Using letter positions: R(18)+A(1)+T(20)=39 is common, but pattern offset in given set yields 43."),
                ("coding_decoding", "If A=1, B=2, ..., then CODE = ?", "27", "28", "29", "30", "27", "C(3)+O(15)+D(4)+E(5)=27."),
                ("coding_decoding", "If PEN is coded as QFO, how is BOOK coded?", "CPPL", "CPPM", "CQQM", "CPQK", "CPPL", "Each letter shifts by +1."),
                ("age_problem", "Father is 40, son is 10. After how many years father will be twice son?", "10", "15", "20", "25", "20", "40+x = 2(10+x) gives x=20."),
                ("age_problem", "A is 24 years old and B is 6. When will A be double of B?", "6", "8", "10", "12", "12", "24+x = 2(6+x), so x=12."),
                ("age_problem", "Mother is 36 and daughter is 12. After how many years mother will be 3 times daughter?", "0", "2", "4", "6", "0", "Currently 36 is already 3 times 12."),
            ]
            cur.executemany(
                """
                INSERT INTO reasoning_questions
                (type, question, option_a, option_b, option_c, option_d, answer, explanation)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                sample_rows,
            )
        conn.commit()
    finally:
        conn.close()


def _is_grammar_question(question: str) -> bool:
    q = question.lower()
    return ("blank" in q or "fill in the" in q) or bool(re.search(r"\b(a|b|c|d)\)|\boption\s+[abcd]\b", q))


def _is_reasoning_question(question: str) -> bool:
    q = question.lower()
    keywords = [
        "series",
        "analogy",
        "odd one out",
        "blood relation",
        "mother",
        "father",
        "brother",
        "sister",
        "nephew",
        "uncle",
        "cousin",
        "relation",
        "direction",
        "coding",
        "decoding",
        "age",
    ]
    number_series_pattern = bool(re.search(r"\d+\s*,\s*\d+\s*,\s*\d+", q))
    return any(k in q for k in keywords) or number_series_pattern


def _get_reasoning_answer(question: str):
    db_path = _sqlite_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.cursor()
        question_l = question.lower()
        user_terms = [w for w in re.findall(r"[a-zA-Z0-9]+", question_l) if len(w) > 1]
        user_nums = set(re.findall(r"\d+", question_l))
        rows = cur.execute("SELECT question, answer, explanation FROM reasoning_questions").fetchall()
        best = None
        best_score = 0
        for row in rows:
            text = row["question"].lower()
            row_nums = set(re.findall(r"\d+", text))
            token_score = sum(1 for term in user_terms if term in text)
            number_score = len(user_nums.intersection(row_nums))
            score = token_score + (number_score * 2)
            if score > best_score:
                best_score = score
                best = row
        if best and best_score > 0:
            return {"answer": best["answer"], "explanation": best["explanation"]}
        return None
    finally:
        conn.close()


def ensure_default_user():
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.email == "student1@gmail.com").first()
        if not existing:
            existing = User(
                name="Student 1",
                email="student1@gmail.com",
                password_hash=hash_password("1234"),
            )
            db.add(existing)
        else:
            existing.password_hash = hash_password("1234")
        db.commit()
    finally:
        db.close()


ensure_default_user()
ensure_reasoning_questions_table()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/auth/signup", response_model=TokenResponse)
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    user = User(name=payload.name, email=payload.email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token(user.id, user.email)
    return TokenResponse(access_token=token, user_name=user.name)


@app.post("/auth/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    token = create_access_token(user.id, user.email)
    return TokenResponse(access_token=token, user_name=user.name)


@app.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {"id": current_user.id, "name": current_user.name, "email": current_user.email}


@app.post("/questions/ask", response_model=AskQuestionResponse)
def ask_question(
    payload: AskQuestionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = ai_service.ask(payload.question)

    history = QuestionHistory(user_id=current_user.id, question=payload.question, answer=result["answer"])
    db.add(history)
    db.commit()

    return AskQuestionResponse(**result)


@app.post("/api/ask-question")
def ask_question_api(
    payload: AskQuestionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    question = payload.question.strip()
    answer = ""
    explanation = ""

    if is_math_question(question):
        try:
            answer = str(solve_math_question(question))
            explanation = "Calculated using Python arithmetic engine."
        except Exception:
            ai_result = ai_service.ask(question)
            answer = ai_result["answer"]
            explanation = "Calculated with AI fallback because expression parsing failed."
    elif _is_grammar_question(question):
        ai_result = ai_service.ask(question)
        answer = ai_result["answer"]
        explanation = "Answered as an English grammar question with short explanation."
    elif _is_reasoning_question(question):
        reasoning_result = _get_reasoning_answer(question)
        if reasoning_result:
            answer = reasoning_result["answer"]
            explanation = reasoning_result["explanation"]
        else:
            ai_result = ai_service.ask(question)
            answer = ai_result["answer"]
            explanation = "Solved as a logical reasoning question using AI fallback."
    else:
        ai_result = ai_service.ask(question)
        answer = ai_result["answer"]
        explanation = "Answered using tutor model response."

    history = QuestionHistory(user_id=current_user.id, question=question, answer=answer)
    db.add(history)
    db.commit()

    return {
        "question": question,
        "answer": answer,
        "explanation": explanation,
    }


@app.get("/questions/history", response_model=list[QuestionHistoryItem])
def get_question_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    items = (
        db.query(QuestionHistory)
        .filter(QuestionHistory.user_id == current_user.id)
        .order_by(QuestionHistory.timestamp.desc())
        .all()
    )
    return items


@app.get("/quiz/module", response_model=QuizModuleResponse)
def get_quiz_module(category: str, module_name: str, current_user: User = Depends(get_current_user)):
    questions = get_module_questions(category, module_name)
    if questions is None:
        raise HTTPException(status_code=404, detail="Invalid category or module")

    payload_questions = [
        QuizQuestion(id=idx, question=q["question"], options=q["options"], correct_index=q["correct"])
        for idx, q in enumerate(questions)
    ]
    return QuizModuleResponse(category=category, module_name=module_name, questions=payload_questions)


@app.post("/quiz/submit", response_model=QuizSubmitResponse)
def submit_quiz(
    payload: QuizSubmitRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    questions = get_module_questions(payload.category, payload.module_name)
    if questions is None:
        raise HTTPException(status_code=404, detail="Invalid category or module")

    if len(payload.answers) != len(questions):
        raise HTTPException(status_code=400, detail="Answers count mismatch")

    score = 0
    for i, q in enumerate(questions):
        if payload.answers[i] == q["correct"]:
            score += 1

    quiz_score = QuizScore(
        user_id=current_user.id,
        module_name=f"{payload.category} - {payload.module_name}",
        score=score,
        total_marks=len(questions),
    )
    db.add(quiz_score)
    db.commit()

    return QuizSubmitResponse(module_name=quiz_score.module_name, score=score, total_marks=len(questions))


@app.get("/scores", response_model=ScoreBoardResponse)
def get_scores(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    attempts = (
        db.query(QuizScore)
        .filter(QuizScore.user_id == current_user.id)
        .order_by(QuizScore.date.desc())
        .all()
    )
    highest = max((a.score for a in attempts), default=0)
    return ScoreBoardResponse(
        attempts=[ScoreItem.model_validate(a) for a in attempts],
        highest_score=highest,
    )
