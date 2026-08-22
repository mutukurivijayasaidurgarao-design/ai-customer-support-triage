from app.retriever import KnowledgeBaseRetriever


def create_retriever():
    return KnowledgeBaseRetriever("data/knowledge_base.json")


def test_retriever_returns_results():
    retriever = create_retriever()

    results = retriever.search("password reset")

    assert results is not None
    assert len(results) > 0


def test_retriever_returns_top_k_results():
    retriever = create_retriever()

    results = retriever.search("password reset", top_k=2)

    assert len(results) <= 2


def test_retriever_empty_query():
    retriever = create_retriever()

    results = retriever.search("")

    assert results == []


def test_retriever_result_structure():
    retriever = create_retriever()

    results = retriever.search("password reset")

    assert len(results) > 0

    result = results[0]

    assert "id" in result
    assert "category" in result
    assert "question" in result
    assert "answer" in result
    assert "score" in result