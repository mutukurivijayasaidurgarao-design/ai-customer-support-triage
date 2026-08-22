from app.support_agent import SupportAgent


def create_agent():
    return SupportAgent(
        "data/knowledge_base.json",
        confidence_threshold=0.25
    )


def test_agent_returns_answer_for_supported_query():
    agent = create_agent()

    result = agent.handle_query(
        "How do I reset my password?"
    )

    assert result["status"] == "answered"
    assert result["category"] == "account_access"
    assert result["answer"]


def test_agent_escalates_out_of_scope_query():
    agent = create_agent()

    result = agent.handle_query(
        "What is the weather tomorrow?"
    )

    assert result["status"] == "escalate"
    assert "reason" in result
    assert result["reason"]


def test_agent_contains_confidence_for_answer():
    agent = create_agent()

    result = agent.handle_query(
        "How do I reset my password?"
    )

    assert "confidence" in result
    assert 0 <= result["confidence"] <= 1