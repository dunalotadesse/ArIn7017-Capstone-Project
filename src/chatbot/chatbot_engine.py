
from pathlib import Path
import sys

# Resolve project and module paths
class ChatbotEngine:
    CATEGORY_MAP = {
        "MALARIA": "MALARIA",
        "NUTRITION": "NUTRITION",
        "MATERNAL_HEALTH": "MATERNAL_HEALTH"
    }

    def __init__(
        self,
        project_dir,
        similarity_threshold=0.875,
        top_k=5
    ):
        self.project_dir = Path(project_dir)
        self.similarity_threshold = similarity_threshold
        self.top_k = top_k

        src_dir = self.project_dir / "src"
        if str(src_dir) not in sys.path:
            sys.path.insert(0, str(src_dir))

        from retrieval.e5_retriever import E5Retriever
        from classification.intent_classifier import IntentClassifier

        self.retriever = E5Retriever(
            self.project_dir / "models" / "e5_retrieval"
        )

        self.classifier = IntentClassifier(
            self.project_dir / "models"
            / "amharic_intent_classifier.joblib"
        )

        self.mappings = __import__("pandas").read_csv(
            self.project_dir / "data" / "processed"
            / "final_candidate_source_mappings.csv"
        )

        self.sources = __import__("pandas").read_csv(
            self.project_dir / "data" / "sources.csv"
        )

        self.source_lookup = (
            self.sources.set_index("source_id").to_dict("index")
        )

        self.mapping_lookup = (
            self.mappings.set_index("faq_id").to_dict("index")
        )

    def _abstain(self, reason, intent=None, confidence=None):
        return {
            "status": "ABSTAIN",
            "reason": reason,
            "intent": intent,
            "intent_confidence": confidence,
            "faq_id": None,
            "answer_am": None,
            "source_ids": [],
            "similarity_score": None
        }

    def process(self, query):
        if not isinstance(query, str) or not query.strip():
            return self._abstain("EMPTY_QUERY")

        # Step 1: Intent classification
        classification = self.classifier.classify(query)
        intent = classification["predicted_intent"]
        confidence = classification["confidence"]

        if intent == "OUT_OF_SCOPE":
            return self._abstain(
                "OUT_OF_SCOPE",
                intent,
                confidence
            )

        if intent not in self.CATEGORY_MAP:
            return self._abstain(
                "UNKNOWN_INTENT",
                intent,
                confidence
            )

        # Step 2: Semantic retrieval
        results = self.retriever.retrieve(
            query,
            top_k=self.top_k
        )

        if not results:
            return self._abstain(
                "NO_RETRIEVAL_RESULTS",
                intent,
                confidence
            )

        best = results[0]
        score = best["similarity_score"]

        # Step 3: Similarity threshold
        if score < self.similarity_threshold:
            return self._abstain(
                "LOW_RETRIEVAL_SIMILARITY",
                intent,
                confidence
            )

        # Step 4: Conservative category-aware routing
        classifier_intent = intent
        classifier_category = self.CATEGORY_MAP[intent]
        retrieval_category = best["category"]

        routing_margin_threshold = 0.003

        if retrieval_category != classifier_category:

            # Compare the top retrieval candidate with the strongest
            # candidate belonging to the classifier-predicted category.
            competing_scores = [
                float(candidate["similarity_score"])
                for candidate in results
                if candidate["category"] == classifier_category
            ]

            if not competing_scores:
                return self._abstain(
                    "CATEGORY_MISMATCH",
                    classifier_intent,
                    confidence
                )

            competing_score = max(competing_scores)
            retrieval_advantage = float(score) - competing_score

            # Resolve disagreement only when retrieval has a sufficient
            # advantage and the retrieved category is recognized.
            reverse_category_map = {
                category: mapped_intent
                for mapped_intent, category in self.CATEGORY_MAP.items()
            }

            if (
                retrieval_advantage >= routing_margin_threshold
                and retrieval_category in reverse_category_map
            ):
                intent = reverse_category_map[retrieval_category]

            else:
                return self._abstain(
                    "CATEGORY_MISMATCH",
                    classifier_intent,
                    confidence
                )

        # Step 5: FAQ approval gate
        if str(best["review_status"]).strip().upper() != "APPROVED":
            return self._abstain(
                "FAQ_NOT_APPROVED",
                intent,
                confidence
            )

        # Step 6: High-risk escalation
        risk = str(best["risk_level"]).strip().upper()

        if risk in {"HIGH", "CRITICAL"}:
            return {
                "status": "ESCALATE",
                "reason": "HIGH_RISK_FAQ",
                "intent": intent,
                "intent_confidence": confidence,
                "faq_id": best["faq_id"],
                "answer_am": None,
                "source_ids": [],
                "similarity_score": score,
                "message": (
                    "This question may require prompt professional "
                    "assessment. Please contact a qualified health "
                    "professional or appropriate emergency service."
                )
            }

        # Step 7: Verify every proposed source
        mapping = self.mapping_lookup.get(best["faq_id"])

        if not mapping:
            return self._abstain(
                "SOURCE_MAPPING_MISSING",
                intent,
                confidence
            )

        raw_source_ids = str(
            mapping.get("proposed_source_ids", "")
        )

        source_ids = [
            item.strip()
            for item in raw_source_ids.split(";")
            if item.strip() and item.strip().lower() != "nan"
        ]

        if not source_ids:
            return self._abstain(
                "SOURCE_MAPPING_EMPTY",
                intent,
                confidence
            )

        for source_id in source_ids:
            source = self.source_lookup.get(source_id)

            if source is None:
                return self._abstain(
                    "SOURCE_NOT_REGISTERED",
                    intent,
                    confidence
                )

            if str(source.get("review_status", "")).strip().upper() != "APPROVED":
                return self._abstain(
                    "SOURCE_NOT_APPROVED",
                    intent,
                    confidence
                )

        # Step 8: Return answer only after all gates pass
        if not best["answer_available"] or best["answer_am"] is None:
            return self._abstain(
                "ANSWER_NOT_AVAILABLE",
                intent,
                confidence
            )

        return {
            "status": "ANSWER",
            "reason": "ALL_SAFETY_GATES_PASSED",
            "intent": intent,
            "intent_confidence": confidence,
            "faq_id": best["faq_id"],
            "answer_am": best["answer_am"],
            "source_ids": source_ids,
            "similarity_score": score
        }
