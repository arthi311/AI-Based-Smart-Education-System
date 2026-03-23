from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .config import settings


class AIQuestionAnswerService:
    def __init__(self, dataset_path: str):
        self.dataset_path = Path(dataset_path)
        self.df = pd.DataFrame(columns=["question", "answer", "category"])
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.question_vectors = None
        self._load_dataset()

    def _load_dataset(self):
        if not self.dataset_path.exists():
            return

        df = pd.read_csv(self.dataset_path)
        required = {"question", "answer", "category"}
        if not required.issubset(df.columns):
            return

        self.df = df.dropna(subset=["question", "answer", "category"]).copy()
        if self.df.empty:
            return

        self.question_vectors = self.vectorizer.fit_transform(self.df["question"].astype(str))

    def ask(self, user_question: str):
        if self.df.empty or self.question_vectors is None:
            return {
                "matched_question": "No dataset loaded",
                "answer": "Dataset is unavailable. Please add a valid CSV dataset.",
                "category": "general",
            }

        query_vec = self.vectorizer.transform([user_question])
        similarities = cosine_similarity(query_vec, self.question_vectors).flatten()
        best_idx = similarities.argmax()
        row = self.df.iloc[best_idx]

        return {
            "matched_question": str(row["question"]),
            "answer": str(row["answer"]),
            "category": str(row["category"]),
        }


ai_service = AIQuestionAnswerService(settings.DATASET_PATH)
