import { useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import keyConcepts from "../../data/keyConcepts.json";

const subjects = Object.keys(keyConcepts);

export default function KeyConceptsPage() {
  const navigate = useNavigate();
  const [subject, setSubject] = useState(subjects[0] || "English Grammar");

  const topics = useMemo(() => keyConcepts[subject]?.topics || [], [subject]);

  return (
    <div>
      <div className="page-header-with-back">
        <button type="button" className="back-arrow-btn" onClick={() => navigate(-1)} aria-label="Go back">
          ←
        </button>
        <div>
          <h1>Key Concepts</h1>
          <p className="muted">Quick revision notes and formulas across subjects.</p>
        </div>
      </div>

      <section className="card">
        <div className="quiz-selectors">
          <select value={subject} onChange={(e) => setSubject(e.target.value)}>
            {subjects.map((s) => (
              <option key={s}>{s}</option>
            ))}
          </select>
        </div>
      </section>

      <section className="card">
        <h2>{subject}</h2>
        <div className="history-grid">
          {topics.map((topic) => (
            <article key={topic.title} className="history-card">
              <p><strong>{topic.title}</strong></p>
              <p>{topic.formula}</p>
              <p className="muted"><strong>Example:</strong> {topic.example}</p>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
