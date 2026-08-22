from app.classifier import QueryClassifier


def test_billing_classification():
    classifier = QueryClassifier()

    result = classifier.classify("Why was I charged twice?")

    assert result == "billing"


def test_technical_classification():
    classifier = QueryClassifier()

    result = classifier.classify("The application keeps crashing")

    assert result == "technical"


def test_account_access_classification():
    classifier = QueryClassifier()

    result = classifier.classify("I forgot my password")

    assert result == "account_access"


def test_out_of_scope_classification():
    classifier = QueryClassifier()

    result = classifier.classify("What is the weather tomorrow?")

    assert result == "out_of_scope"


def test_empty_query():
    classifier = QueryClassifier()

    result = classifier.classify("")

    assert result == "out_of_scope"