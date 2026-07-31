from argparse import ArgumentParser
from pathlib import Path

from app.core.logging import logger
from app.db.database import SessionLocal
from app.services.document_ingestion import DocumentIngestionService
from app.services.embeddings import EmbeddingService
from app.services.ingest import IngestionService


def ingest_document(pdf_path: str) -> None:
    pdf = Path(pdf_path)

    if not pdf.exists():
        raise FileNotFoundError(f"File not found: {pdf}")

    db = SessionLocal()

    try:
        service = DocumentIngestionService(
            ingestion_service=IngestionService(),
            embedding_service=EmbeddingService(),
        )

        logger.info("Ingesting '%s'...", pdf.name)

        service.ingest_pdf(
            db=db,
            pdf_path=pdf,
        )

        logger.info("Successfully ingested '%s'.", pdf.name)

    except ValueError as exc:
        logger.warning("%s", exc)

    finally:
        db.close()


def main() -> None:
    parser = ArgumentParser(
        description="Ingest a PDF into the Enterprise RAG database."
    )

    parser.add_argument(
        "pdf_paths",
        nargs="+",
        help="Paths to the PDF files.",
    )

    args = parser.parse_args()

    for pdf_path in args.pdf_paths:
        ingest_document(pdf_path)


if __name__ == "__main__":
    main()