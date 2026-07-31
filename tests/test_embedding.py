from unittest.mock import MagicMock

from app.services.embeddings import (
    EmbeddingService,
    EmbeddingServiceConfig,
)


def test_embed_batch():
    service = EmbeddingService()

    mock_model = MagicMock()
    mock_model.encode.return_value.tolist.return_value = [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
    ]

    service._model = mock_model

    result = service.embed_batch(["hello", "world"])

    assert result == [
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
    ]

    mock_model.encode.assert_called_once_with(
        ["hello", "world"],
        normalize_embeddings=True,
    )


def test_embed_query_adds_query_instruction():
    config = EmbeddingServiceConfig(
        model_name="test-model",
        query_instruction="Search query: ",
    )

    service = EmbeddingService(config=config)

    service.embed_batch = MagicMock(
        return_value=[[0.1, 0.2, 0.3]]
    )

    result = service.embed_query("What is RAG?")

    assert result == [0.1, 0.2, 0.3]

    service.embed_batch.assert_called_once_with(
        ["Search query: What is RAG?"]
    )


def test_embed_query_without_instruction():
    config = EmbeddingServiceConfig(
        model_name="test-model",
        query_instruction=None,
    )

    service = EmbeddingService(config=config)

    service.embed_batch = MagicMock(
        return_value=[[0.1, 0.2, 0.3]]
    )

    result = service.embed_query("What is RAG?")

    assert result == [0.1, 0.2, 0.3]

    service.embed_batch.assert_called_once_with(
        ["What is RAG?"]
    )