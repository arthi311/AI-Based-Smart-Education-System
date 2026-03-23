import { useContext, useEffect, useState } from "react";
import { useLocation } from "react-router-dom";
import { apiRequest } from "../api";
import { AuthContext } from "../App";

export default function ScoreBoardPage() {
  const { token } = useContext(AuthContext);
  const { state } = useLocation();
  const [scores, setScores] = useState([]);
  const [highest, setHighest] = useState(0);
  const [error, setError] = useState("");

  useEffect(() => {
    apiRequest("/scores", { token })
      .then((data) => {
        setScores(data.attempts);
        setHighest(data.highest_score);
      })
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div>
      <div className="page-heading-block">
        <h1>Score Board</h1>
        <p className="muted">View your attempts, highest score, and improvement journey.</p>
      </div>
      {state?.score !== undefined && (
        <div className="card success">
          Latest Result: <strong>{state.module_name}</strong> - {state.score}/{state.total_marks}
        </div>
      )}

      <section className="card">
        <h2>Highest Score: {highest}</h2>
        {error && <p className="error">{error}</p>}
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Module</th>
                <th>Score</th>
                <th>Total</th>
                <th>Date</th>
              </tr>
            </thead>
            <tbody>
              {scores.map((s) => (
                <tr key={s.id}>
                  <td>{s.module_name}</td>
                  <td>{s.score}</td>
                  <td>{s.total_marks}</td>
                  <td>{new Date(s.date).toLocaleString()}</td>
                </tr>
              ))}
              {scores.length === 0 && (
                <tr>
                  <td colSpan="4" className="muted">No quiz attempts yet.</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
