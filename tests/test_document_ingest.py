from pathlib import Path
from unittest.mock import MagicMock, patch

from app.services.document_ingestion import DocumentIngestionService


def test_ingest_pdf_success():
    ingestion_service = MagicMock()
    embedding_service = MagicMock()
    db = MagicMock()

    ingestion_service.extract_text.return_value = "document text"
    ingestion_service.chunk_text.return_value = [
        "chunk one",
        "chunk two",
    ]

    embedding_service.embed_batch.return_value = [
        [0.1, 0.2],
        [0.3, 0.4],
    ]

    document = MagicMock()
    document.id = 123

    with patch(
        "app.services.document_ingestion.get_document_by_filename",
        return_value=None,
    ) as mock_get_document, patch(
        "app.services.document_ingestion.create_document",
        return_value=document,
    ) as mock_create_document, patch(
        "app.services.document_ingestion.create_document_chunk",
    ) as mock_create_chunk:

        service = DocumentIngestionService(
            ingestion_service=ingestion_service,
            embedding_service=embedding_service,
        )

        service.ingest_pdf(
            db=db,
            pdf_path="data/test.pdf",
        )

    mock_get_document.assert_called_once_with(
        db=db,
        filename="test.pdf",
    )

    ingestion_service.extract_text.assert_called_once_with(
        "data/test.pdf"
    )

    ingestion_service.chunk_text.assert_called_once_with(
        "document text"
    )

    embedding_service.embed_batch.assert_called_once_with(
        ["chunk one", "chunk two"]
    )

    mock_create_document.assert_called_once_with(
        db=db,
        filename="test.pdf",
    )

    db.flush.assert_called_once()

    assert mock_create_chunk.call_count == 2

    mock_create_chunk.assert_any_call(
        db=db,
        document_id=123,
        chunk_index=0,
        content="chunk one",
        embedding=[0.1, 0.2],
    )

    mock_create_chunk.assert_any_call(
        db=db,
        document_id=123,
        chunk_index=1,
        content="chunk two",
        embedding=[0.3, 0.4],
    )

    db.commit.assert_called_once()
    db.rollback.assert_not_called()


def test_ingest_pdf_rejects_duplicate():
    ingestion_service = MagicMock()
    embedding_service = MagicMock()
    db = MagicMock()

    existing_document = MagicMock()

    with patch(
        "app.services.document_ingestion.get_document_by_filename",
        return_value=existing_document,
    ) as mock_get_document:

        service = DocumentIngestionService(
            ingestion_service=ingestion_service,
            embedding_service=embedding_service,
        )

        try:
            service.ingest_pdf(
                db=db,
                pdf_path="data/test.pdf",
            )
        except ValueError as exc:
            assert str(exc) == "Document already exists: test.pdf"
        else:
            raise AssertionError("Expected ValueError")

    mock_get_document.assert_called_once_with(
        db=db,
        filename="test.pdf",
    )

    ingestion_service.extract_text.assert_not_called()
    embedding_service.embed_batch.assert_not_called()
    db.commit.assert_not_called()
    db.rollback.assert_not_called()


def test_ingest_pdf_rolls_back_on_error():
    ingestion_service = MagicMock()
    embedding_service = MagicMock()
    db = MagicMock()

    ingestion_service.extract_text.side_effect = RuntimeError(
        "Failed to extract PDF"
    )

    with patch(
        "app.services.document_ingestion.get_document_by_filename",
        return_value=None,
    ):
        service = DocumentIngestionService(
            ingestion_service=ingestion_service,
            embedding_service=embedding_service,
        )

        try:
            service.ingest_pdf(
                db=db,
                pdf_path=Path("data/test.pdf"),
            )
        except RuntimeError as exc:
            assert str(exc) == "Failed to extract PDF"
        else:
            raise AssertionError("Expected RuntimeError")

    db.rollback.assert_called_once()
    db.commit.assert_not_called()