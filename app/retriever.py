import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class KnowledgeBaseRetriever:

    def __init__(self, knowledge_base_path: str):
        self.knowledge_base_path = Path(knowledge_base_path)

        self.documents = self._load_knowledge_base()

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english"
        )

        self.document_texts = [
            f"{doc['question']} {doc['answer']}"
            for doc in self.documents
        ]

        self.document_vectors = self.vectorizer.fit_transform(
            self.document_texts
        )

    def _load_knowledge_base(self):
        with open(self.knowledge_base_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def search(self, query: str, top_k: int = 3):

        if not query.strip():
            return []

        query_vector = self.vectorizer.transform([query])

        similarities = cosine_similarity(
            query_vector,
            self.document_vectors
        )[0]

        ranked_indices = similarities.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            results.append({
                "id": self.documents[index]["id"],
                "category": self.documents[index]["category"],
                "question": self.documents[index]["question"],
                "answer": self.documents[index]["answer"],
                "score": float(similarities[index])
            })

        return results