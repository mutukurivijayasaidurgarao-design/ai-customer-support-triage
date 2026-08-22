class QueryClassifier:
    CATEGORIES = {
        "billing": [
            "payment", "billing", "charged", "charge", 
            "invoice", "refund", "subscription", "price", "cost"
        ],
        "technical": [
            "error", "bug", "crash", "not working", 
            "broken", "issue", "technical", "failed", "failure"
        ],
        "account_access": [
            "password", "login", "log in", "sign in", 
            "account", "access", "locked", "forgot password", "reset password"
        ]
    }

    def classify(self, query: str) -> str:
        query = query.lower().strip()
        if not query:
            return "out_of_scope"
            
        scores = {}
        for category, keywords in self.CATEGORIES.items():
            score = sum(1 for keyword in keywords if keyword in query)
            scores[category] = score
            
        best_category = max(scores, key=scores.get)
        
        if scores[best_category] == 0:
            return "out_of_scope"
            
        return best_category
