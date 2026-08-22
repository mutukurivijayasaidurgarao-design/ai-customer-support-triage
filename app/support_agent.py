from app.classifier import QueryClassifier
from app.retriever import KnowledgeBaseRetriever

class SupportAgent:
    def __init__(self, knowledge_base_path: str, confidence_threshold: float = 0.25):
        self.classifier = QueryClassifier()
        self.retriever = KnowledgeBaseRetriever(knowledge_base_path)
        self.confidence_threshold = confidence_threshold

    def handle_query(self, query: str) -> dict:
        category = self.classifier.classify(query)

        # Handle empty or unsupported queries
        if category == "out_of_scope":
            return {
                "status": "escalate",
                "category": category,
                "answer": "I'm escalating this request to a human support agent.",
                "reason": "The request is outside the supported customer-support categories."
            }

        # Retrieve relevant knowledge-base documents
        results = self.retriever.search(query, top_k=3)

        # No documents found
        if not results:
            return {
                "status": "escalate",
                "category": category,
                "answer": "I'm escalating this request to a human support agent.",
                "reason": "No relevant knowledge-base results were found."
            }

        best_result = results[0]
        confidence = best_result["score"]

        # Low-confidence retrieval
        if confidence < self.confidence_threshold:
            return {
                "status": "escalate",
                "category": category,
                "answer": "I'm escalating this request to a human support agent.",
                "reason": f"Retrieval confidence is too low ({confidence:.2f}).",
                "confidence": confidence
            }

        # High-confidence answer
        return {
            "status": "answered",
            "category": category,
            "answer": best_result["answer"],
            "source_question": best_result["question"],
            "confidence": confidence
        }
