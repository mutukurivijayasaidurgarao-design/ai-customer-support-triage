from unittest.mock import MagicMock, patch

from app.llm import LLMClient


def test_llm_connection():

    knowledge = [
        {
            "id": "KB005",
            "question": "Why was my payment declined?",
            "answer": (
                "A payment may be declined because of an "
                "incorrect card number, insufficient funds, "
                "an expired card, or a bank authorization issue."
            )
        }
    ]

    mock_response = MagicMock()

    mock_response.choices[0].message.content = (
        "Your payment may have failed because of an "
        "incorrect card number, insufficient funds, "
        "an expired card, or a bank authorization issue."
    )

    with patch(
        "app.llm.OpenAI"
    ) as mock_openai:

        mock_client = mock_openai.return_value

        mock_client.chat.completions.create.return_value = (
            mock_response
        )

        llm = LLMClient()

        answer = llm.generate_answer(
            user_query="Why did my payment fail?",
            knowledge=knowledge
        )

    print("\nLLM Answer:")
    print(answer)

    assert answer
    assert isinstance(answer, str)
    assert "payment" in answer.lower()