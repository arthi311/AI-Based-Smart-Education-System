import { useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";

const paperModules = import.meta.glob("../../assets/question-papers/**/*.{pdf,svg,png,jpg,jpeg,webp}", {
  eager: true,
  import: "default",
});

function buildPaperTree() {
  const tree = {};
  Object.entries(paperModules).forEach(([path, url]) => {
    const normalized = path.replace(/\\/g, "/");
    const parts = normalized.split("/");
    const exam = parts[4];
    const year = parts[5];
    const fileName = parts[6];
    if (!exam || !year) return;
    const match = fileName?.match(/^paper(\d+)\.(pdf|svg|png|jpg|jpeg|webp)$/i);
    if (!match) return;

    const paperNumber = Number(match[1]);
    const extension = match[2].toLowerCase();

    if (!tree[exam]) tree[exam] = {};
    if (!tree[exam][year]) tree[exam][year] = {};

    const existing = tree[exam][year][paperNumber];
    if (existing && existing.isPdf) return;

    tree[exam][year][paperNumber] = {
      paperNumber,
      extension,
      url,
      isPdf: extension === "pdf",
    };
  });

  Object.keys(tree).forEach((exam) => {
    Object.keys(tree[exam]).forEach((year) => {
      tree[exam][year] = Object.values(tree[exam][year]).sort((a, b) => a.paperNumber - b.paperNumber);
    });
  });

  return tree;
}

export default function PreviousPapersPage() {
  const navigate = useNavigate();
  const [previewImage, setPreviewImage] = useState(null);
  const papers = useMemo(() => buildPaperTree(), []);
  const examNames = Object.keys(papers).sort();

  const openPaper = (paper) => {
    if (paper.isPdf) {
      window.open(paper.url, "_blank", "noopener,noreferrer");
      return;
    }
    setPreviewImage(paper.url);
  };

  const downloadPaper = (paper) => {
    const link = document.createElement("a");
    link.href = paper.url;
    link.download = `${paper.paperNumber}.${paper.extension}`;
    link.target = "_blank";
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div>
      <div className="page-header-with-back">
        <button type="button" className="back-arrow-btn" onClick={() => navigate(-1)} aria-label="Go back">
          ←
        </button>
        <div>
          <h1>Previous Papers</h1>
          <p className="muted">Explore and download year-wise question papers.</p>
        </div>
      </div>

      {examNames.map((exam) => {
        const allPapersForExam = Object.keys(papers[exam])
          .sort((a, b) => Number(b) - Number(a))
          .flatMap((year) => 
            papers[exam][year].map(paper => ({ ...paper, year }))
          );

        return (
          <section key={exam} className="card">
            <h2>{exam.replace(/_/g, " ")}</h2>
            <div className="paper-card-grid">
              {allPapersForExam.map((paper) => (
                <article key={`${exam}-${paper.year}-${paper.paperNumber}`} className="paper-card">
                  <div className="paper-preview-area">
                    {paper.isPdf ? (
                      <span className="pdf-icon">📄</span>
                    ) : (
                      <img src={paper.url} alt="Paper preview" />
                    )}
                  </div>
                  <div className="paper-info">
                    <p className="exam-name">{exam.replace(/_/g, " ")}</p>
                    <p className="meta-text">Year: {paper.year}</p>
                    <p className="meta-text">Paper {paper.paperNumber}</p>
                  </div>
                  <div className="paper-actions">
                    <button type="button" className="btn btn-primary" onClick={() => openPaper(paper)}>
                      View Paper
                    </button>
                    <button type="button" className="btn btn-secondary" onClick={() => downloadPaper(paper)}>
                      Download
                    </button>
                  </div>
                </article>
              ))}
            </div>
          </section>
        );
      })}

      {previewImage && (
        <div className="paper-preview-modal" role="dialog" aria-modal="true" onClick={() => setPreviewImage(null)}>
          <button
            type="button"
            className="paper-preview-close"
            onClick={() => setPreviewImage(null)}
            aria-label="Close image preview"
          >
            ✕
          </button>
          <img
            src={previewImage}
            alt="Question paper preview"
            className="paper-preview-fullscreen"
            onClick={(e) => e.stopPropagation()}
          />
        </div>
      )}
    </div>
  );
}
