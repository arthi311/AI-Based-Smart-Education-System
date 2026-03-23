from datetime import datetime
from typing import List

from pydantic import BaseModel, EmailStr, Field


class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=4, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_name: str


class AskQuestionRequest(BaseModel):
    question: str = Field(min_length=3)


class AskQuestionResponse(BaseModel):
    matched_question: str
    answer: str
    category: str


class QuestionHistoryItem(BaseModel):
    id: int
    question: str
    answer: str
    timestamp: datetime

    class Config:
        from_attributes = True


class QuizQuestion(BaseModel):
    id: int
    question: str
    options: List[str]
    correct_index: int


class QuizModuleResponse(BaseModel):
    category: str
    module_name: str
    questions: List[QuizQuestion]


class QuizSubmitRequest(BaseModel):
    category: str
    module_name: str
    answers: List[int]


class QuizSubmitResponse(BaseModel):
    module_name: str
    score: int
    total_marks: int


class ScoreItem(BaseModel):
    id: int
    module_name: str
    score: int
    total_marks: int
    date: datetime

    class Config:
        from_attributes = True


class ScoreBoardResponse(BaseModel):
    attempts: List[ScoreItem]
    highest_score: int
