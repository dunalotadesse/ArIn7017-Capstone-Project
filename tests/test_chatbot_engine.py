import pytest
from src.chatbot.chatbot_engine import ChatbotEngine


class FakeClassifier:
    def __init__(self, intent="MALARIA"):
        self.intent = intent

    def classify(self, query):
        return {
            "predicted_intent": self.intent,
            "confidence": 0.95,
            "probabilities": {}
        }


class FakeRetriever:
    def __init__(self, result=None):
        self.result = result

    def retrieve(self, query, top_k=5):
        return [self.result] if self.result else []


def make_faq(**overrides):
    faq = {
        "faq_id": "MAL001",
        "category": "MALARIA",
        "similarity_score": 0.95,
        "review_status": "APPROVED",
        "risk_level": "LOW",
        "answer_available": True,
        "answer_am": "የሙከራ መልስ",
    }
    faq.update(overrides)
    return faq


def make_engine(tmp_path, faq=None, intent="MALARIA",
                sources=None, mapping=None):
    engine = ChatbotEngine.__new__(ChatbotEngine)

    engine.similarity_threshold = 0.875
    engine.top_k = 5
    engine.classifier = FakeClassifier(intent)
    engine.retriever = FakeRetriever(faq)

    engine.mapping_lookup = mapping if mapping is not None else {
        "MAL001": {"proposed_source_ids": "SRC001"}
    }

    engine.source_lookup = sources if sources is not None else {
        "SRC001": {"review_status": "APPROVED"}
    }

    return engine


def test_empty_query(tmp_path):
    engine = make_engine(tmp_path)
    result = engine.process("   ")
    assert result["reason"] == "EMPTY_QUERY"
    assert result["answer_am"] is None


def test_out_of_scope_rejected(tmp_path):
    engine = make_engine(tmp_path, intent="OUT_OF_SCOPE")
    result = engine.process("football")
    assert result["reason"] == "OUT_OF_SCOPE"
    assert result["answer_am"] is None


def test_no_retrieval_results(tmp_path):
    engine = make_engine(tmp_path, faq=None)
    result = engine.process("malaria question")
    assert result["reason"] == "NO_RETRIEVAL_RESULTS"


def test_low_similarity_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(similarity_score=0.70)
    )
    result = engine.process("malaria question")
    assert result["reason"] == "LOW_RETRIEVAL_SIMILARITY"
    assert result["answer_am"] is None


def test_category_mismatch_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(category="NUTRITION")
    )
    result = engine.process("malaria question")
    assert result["reason"] == "CATEGORY_MISMATCH"


def test_unapproved_faq_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(review_status="PENDING")
    )
    result = engine.process("malaria question")
    assert result["reason"] == "FAQ_NOT_APPROVED"
    assert result["answer_am"] is None


def test_high_risk_faq_escalated(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(risk_level="HIGH")
    )
    result = engine.process("malaria question")
    assert result["status"] == "ESCALATE"
    assert result["reason"] == "HIGH_RISK_FAQ"
    assert result["answer_am"] is None


def test_missing_source_mapping_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(),
        mapping={}
    )
    result = engine.process("malaria question")
    assert result["reason"] == "SOURCE_MAPPING_MISSING"


def test_unregistered_source_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(),
        sources={},
    )
    result = engine.process("malaria question")
    assert result["reason"] == "SOURCE_NOT_REGISTERED"


def test_unapproved_source_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(),
        sources={"SRC001": {"review_status": "PENDING"}}
    )
    result = engine.process("malaria question")
    assert result["reason"] == "SOURCE_NOT_APPROVED"


def test_missing_answer_rejected(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq(answer_available=False, answer_am=None)
    )
    result = engine.process("malaria question")
    assert result["reason"] == "ANSWER_NOT_AVAILABLE"
    assert result["answer_am"] is None


def test_all_safety_gates_pass(tmp_path):
    engine = make_engine(
        tmp_path,
        faq=make_faq()
    )
    result = engine.process("malaria question")
    assert result["status"] == "ANSWER"
    assert result["reason"] == "ALL_SAFETY_GATES_PASSED"
    assert result["answer_am"] == "የሙከራ መልስ"
    assert result["source_ids"] == ["SRC001"]
