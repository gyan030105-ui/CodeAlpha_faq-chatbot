"""Load FAQs and retrieve the most similar question using TF-IDF."""
import json
from pathlib import Path
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_bot.preprocessing import preprocess

DEFAULT_THRESHOLD = 0.25
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "faqs.json"


class FAQMatcher:
    """Small retrieval-based FAQ engine backed by cosine similarity."""

    def __init__(self, data_path: Path = DATA_PATH, threshold: float = DEFAULT_THRESHOLD):
        with data_path.open(encoding="utf-8") as file:
            self.faqs: list[dict[str, str]] = json.load(file)["faqs"]
        if not self.faqs:
            raise ValueError("The FAQ dataset is empty.")
        self.threshold = threshold
        self.questions = [faq["question"] for faq in self.faqs]
        self.vectorizer = TfidfVectorizer(
            preprocessor=preprocess,
            tokenizer=str.split,
            token_pattern=None,
            lowercase=False,
        )
        self.question_vectors = self.vectorizer.fit_transform(self.questions)

    def answer(self, query: str) -> tuple[str | None, float]:
        """Return (answer, best score); answer is None below the threshold."""
        if not query.strip():
            return None, 0.0
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.question_vectors).ravel()
        best_index = int(scores.argmax())
        score = float(scores[best_index])
        if score < self.threshold:
            return None, score
        return self.faqs[best_index]["answer"], score
