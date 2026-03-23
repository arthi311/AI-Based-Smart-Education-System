import { useContext, useEffect, useState, useRef } from "react";
import { apiRequest } from "../api";
import { AuthContext } from "../App";

export default function DashboardPage() {
  const { userName, token } = useContext(AuthContext);
  const [question, setQuestion] = useState("");
  const [answerData, setAnswerData] = useState(null);
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");
  const [showHistory, setShowHistory] = useState(false);
  const historyPanelRef = useRef(null);

  const loadHistory = async () => {
    try {
      const data = await apiRequest("/questions/history", { token });
      setHistory(data);
    } catch (err) {
      setError(err.message);
    }
  };

  useEffect(() => {
    loadHistory();
  }, []);

  // Handle click outside to close history panel
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (historyPanelRef.current && !historyPanelRef.current.contains(event.target)) {
        setShowHistory(false);
      }
    };

    if (showHistory) {
      document.addEventListener("mousedown", handleClickOutside);
    }

    return () => {
      document.removeEventListener("mousedown", handleClickOutside);
    };
  }, [showHistory]);

  const askQuestion = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const data = await apiRequest("/api/ask-question", {
        method: "POST",
        token,
        body: { question },
      });
      setAnswerData(data);
      setQuestion("");
      loadHistory();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div>
      <div className="dashboard-header">
        <div>
          <h1>Welcome, {userName}</h1>
          <p className="muted">Continue your preparation with AI-powered guidance.</p>
        </div>
        <div className="history-panel-wrapper" ref={historyPanelRef}>
          <button type="button" className="history-btn" onClick={() => setShowHistory(!showHistory)}>
            <span className="icon">🕘</span>
            History
          </button>
          <div className={`history-panel ${showHistory ? 'open' : ''}`}>
            <h3>Question History</h3>
            {history.length > 0 ? (
              history.map((item) => (
                <div key={item.id} className="history-item">
                  <p><strong>Q:</strong> {item.question}</p>
                  <p><strong>A:</strong> {item.answer}</p>
                  <p className="timestamp">{new Date(item.timestamp).toLocaleString()}</p>
                </div>
              ))
            ) : (
              <p className="empty-state">No questions asked yet.</p>
            )}
          </div>
        </div>
      </div>

      <section className="card">
        <h2>Ask Question</h2>
        <p className="muted">Ask from English Grammar, Aptitude, Logical & Reasoning, General Knowledge</p>
        <form onSubmit={askQuestion} className="inline-form">
          <input
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="Type your question..."
            required
          />
          <button type="submit" className="btn btn-primary">Ask</button>
        </form>
        {answerData && (
          <div className="result">
            <p><strong>Answer:</strong> {answerData.answer}</p>
            <p><strong>Explanation:</strong> {answerData.explanation}</p>
          </div>
        )}
        {error && <p className="error">{error}</p>}
      </section>
    </div>
  );
}
