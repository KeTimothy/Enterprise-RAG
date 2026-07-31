from unittest.mock import MagicMock

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Enterprise RAG is running!"
    }


def test_health_db():
    response = client.get("/health/db")

    assert response.status_code == 200
    assert response.json() == {
        "result": 1
    }


def test_ask_question():
    mock_rag_service = MagicMock()

    mock_rag_service.answer_question.return_value = {
        "answer": "Employees receive 20 days of annual leave.",
        "sources": [
            {
                "document": "employee_handbook.pdf",
                "chunk_index": 3,
                "similarity_score": 0.92,
            }
        ],
    }

    app.dependency_overrides[
        __import__(
            "app.api.dependencies",
            fromlist=["get_rag_service"],
        ).get_rag_service
    ] = lambda: mock_rag_service

    try:
        response = client.post(
            "/rag/ask",
            json={
                "question": "How much annual leave do employees receive?"
            },
        )

        assert response.status_code == 200

        assert response.json() == {
            "answer": "Employees receive 20 days of annual leave.",
            "sources": [
                {
                    "document": "employee_handbook.pdf",
                    "chunk_index": 3,
                    "similarity_score": 0.92,
                }
            ],
        }

        mock_rag_service.answer_question.assert_called_once()

    finally:
        app.dependency_overrides.clear()