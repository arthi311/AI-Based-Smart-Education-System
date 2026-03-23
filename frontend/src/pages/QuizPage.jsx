import { useContext, useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { apiRequest } from "../api";
import { AuthContext } from "../App";

const categories = ["English Grammar", "Aptitude", "Logical & Reasoning", "General Knowledge"];
const modules = Array.from({ length: 10 }, (_, i) => `Module ${i + 1}`);
const ATTEMPTS_KEY = "quizAttemptsByModule";

const moduleTopics = {
  "English Grammar": [
    "Basic Tenses",
    "Articles",
    "Prepositions",
    "Voice",
    "Comparatives",
    "Conjunctions",
    "Sentence Correction",
    "Direct & Indirect Speech",
    "Question Tags",
    "Mixed Practice",
  ],
  Aptitude: [
    "Basic Arithmetic",
    "Percentages",
    "Ratio & Proportion",
    "Profit & Loss",
    "Time & Work",
    "Speed Distance Time",
    "Simple Interest",
    "Compound Interest",
    "Mixtures & Allegations",
    "Mixed Quantitative",
  ],
  "Logical & Reasoning": [
    "Number Series",
    "Analogy",
    "Odd One Out",
    "Coding & Decoding",
    "Blood Relations",
    "Direction Sense",
    "Logical Statements",
    "Puzzle Reasoning",
    "Data Sufficiency",
    "Mixed Reasoning",
  ],
  "General Knowledge": [
    "Geography",
    "Science",
    "History",
    "Indian Polity",
    "World Facts",
    "Important Inventions",
    "Famous Personalities",
    "National Symbols",
    "Current GK Basics",
    "Mixed GK",
  ],
};

export default function QuizPage() {
  const navigate = useNavigate();
  const { token } = useContext(AuthContext);
  const [category, setCategory] = useState(categories[0]);
  const [serverAttempts, setServerAttempts] = useState({});
  const [localAttempts, setLocalAttempts] = useState({});
  const [currentModule, setCurrentModule] = useState("");
  const [quiz, setQuiz] = useState(null);
  const [answers, setAnswers] = useState([]);
  const [reviewData, setReviewData] = useState(null);
  const [latestResult, setLatestResult] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const stored = localStorage.getItem(ATTEMPTS_KEY);
    setLocalAttempts(stored ? JSON.parse(stored) : {});
  }, []);

  useEffect(() => {
    apiRequest("/scores", { token })
      .then((data) => {
        const map = {};
        data.attempts.forEach((item) => {
          const [cat, mod] = item.module_name.split(" - ");
          if (!cat || !mod) return;
          if (!map[cat]) map[cat] = {};
          if (!map[cat][mod] || new Date(item.date) > new Date(map[cat][mod].date)) {
            map[cat][mod] = {
              score: item.score,
              total: item.total_marks,
              date: item.date,
            };
          }
        });
        setServerAttempts(map);
      })
      .catch(() => {});
  }, [token]);

  const categoryAttempts = useMemo(() => localAttempts[category] || {}, [localAttempts, category]);

  const getModuleState = (moduleName) => {
    const local = categoryAttempts[moduleName];
    const server = serverAttempts[category]?.[moduleName];
    const source = local || server;
    if (!source) return { status: "Not Attempted", scorePercent: null, completed: false, local: null };
    const percent = Math.round((source.score / source.total) * 100);
    return { status: "Completed", scorePercent: percent, completed: true, local: local || null };
  };

  const saveLocalAttempt = (moduleName, payload) => {
    setLocalAttempts((prev) => {
      const next = {
        ...prev,
        [category]: {
          ...(prev[category] || {}),
          [moduleName]: payload,
        },
      };
      localStorage.setItem(ATTEMPTS_KEY, JSON.stringify(next));
      return next;
    });
  };

  const startQuiz = async (moduleName) => {
    setError("");
    setReviewData(null);
    setLatestResult(null);
    try {
      const data = await apiRequest(
        `/quiz/module?category=${encodeURIComponent(category)}&module_name=${encodeURIComponent(moduleName)}`,
        { token }
      );
      setQuiz(data);
      setCurrentModule(moduleName);
      setAnswers(Array(data.questions.length).fill(-1));
    } catch (err) {
      setError(err.message);
    }
  };

  const openReview = async (moduleName) => {
    setError("");
    setQuiz(null);
    setLatestResult(null);

    const local = categoryAttempts[moduleName];
    if (local?.questions?.length) {
      setReviewData({
        moduleName,
        questions: local.questions,
        answers: local.answers,
      });
      return;
    }

    try {
      const data = await apiRequest(
        `/quiz/module?category=${encodeURIComponent(category)}&module_name=${encodeURIComponent(moduleName)}`,
        { token }
      );
      setReviewData({
        moduleName,
        questions: data.questions,
        answers: Array(data.questions.length).fill(-1),
      });
    } catch (err) {
      setError(err.message);
    }
  };

  const onModuleCardClick = (moduleName) => {
    const state = getModuleState(moduleName);
    if (state.completed) {
      openReview(moduleName);
      return;
    }
    startQuiz(moduleName);
  };

  const onRetake = () => {
    if (!reviewData) return;
    const ok = window.confirm("You have already completed this module. Do you want to retake the test?");
    if (!ok) return;
    startQuiz(reviewData.moduleName);
  };

  const submitQuiz = async () => {
    setError("");
    if (answers.some((a) => a === -1)) {
      setError("Please answer all questions before submitting.");
      return;
    }
    try {
      const result = await apiRequest("/quiz/submit", {
        method: "POST",
        token,
        body: {
          category,
          module_name: currentModule,
          answers,
        },
      });

      const attemptPayload = {
        score: result.score,
        total: result.total_marks,
        answers,
        questions: quiz.questions,
      };
      saveLocalAttempt(currentModule, attemptPayload);
      setLatestResult(result);
      setQuiz(null);
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div>
      <div className="page-header-with-back">
        <button type="button" className="back-arrow-btn" onClick={() => navigate(-1)} aria-label="Go back">
          ←
        </button>
        <div>
          <h1>Quiz</h1>
          <p className="muted">Practice module-wise and track your progress.</p>
        </div>
      </div>
      <section className="card">
        <div className="quiz-selectors">
          <select value={category} onChange={(e) => setCategory(e.target.value)}>
            {categories.map((c) => (
              <option key={c}>{c}</option>
            ))}
          </select>
        </div>
        {error && <p className="error">{error}</p>}
      </section>

      {latestResult && (
        <section className="card success">
          Latest Result: <strong>{latestResult.module_name}</strong> - {Math.round((latestResult.score / latestResult.total_marks) * 100)}%
        </section>
      )}

      {!quiz && !reviewData && (
        <section className="card">
          <h2>{category} Modules</h2>
          <p className="muted">Choose a module to start or open to review completed attempts.</p>
          <div className="modules-grid">
            {modules.map((moduleName) => {
              const state = getModuleState(moduleName);
              const topic = moduleTopics[category]?.[Number(moduleName.replace("Module ", "")) - 1] || "";
              return (
                <article key={moduleName} className="module-card" onClick={() => onModuleCardClick(moduleName)}>
                  <p className="module-title">{moduleName}</p>
                  {topic && <p className="module-topic">{topic}</p>}
                  <div className="module-status">
                    <span className={`status-badge ${state.completed ? 'completed' : 'not-attempted'}`}>
                      {state.status}
                    </span>
                    {state.completed && (
                      <span className="score-display">Score: {state.scorePercent}%</span>
                    )}
                  </div>
                  <button type="button" className="btn btn-primary" onClick={(e) => { e.stopPropagation(); onModuleCardClick(moduleName); }}>
                    {state.completed ? "Open Module" : "Start Quiz"}
                  </button>
                </article>
              );
            })}
          </div>
        </section>
      )}

      {quiz && (
        <section className="card">
          <h2>{quiz.category} - {quiz.module_name}</h2>
          {quiz.questions.map((q, idx) => (
            <div key={q.id} className="question-item">
              <p>{idx + 1}. {q.question}</p>
              <div className="options">
                {q.options.map((op, opIdx) => (
                  <label key={opIdx}>
                    <input
                      type="radio"
                      name={`q-${idx}`}
                      checked={answers[idx] === opIdx}
                      onChange={() =>
                        setAnswers((prev) => {
                          const next = [...prev];
                          next[idx] = opIdx;
                          return next;
                        })
                      }
                    />
                    {op}
                  </label>
                ))}
              </div>
            </div>
          ))}
          <button className="btn btn-primary" onClick={submitQuiz}>Submit Quiz</button>
        </section>
      )}

      {reviewData && (
        <section className="card">
          <h2>{category} - {reviewData.moduleName} (Review)</h2>
          {reviewData.questions.map((q, idx) => {
            const userIndex = reviewData.answers[idx];
            const yourAnswer = userIndex >= 0 ? q.options[userIndex] : "Not available";
            const correctAnswer = q.options[q.correct_index];
            return (
              <div key={q.id} className="question-item">
                <p><strong>Question:</strong> {q.question}</p>
                <p><strong>Your Answer:</strong> {yourAnswer}</p>
                <p><strong>Correct Answer:</strong> {correctAnswer}</p>
              </div>
            );
          })}
          <button className="btn btn-primary" onClick={onRetake}>Retake Test</button>
        </section>
      )}
    </div>
  );
}
