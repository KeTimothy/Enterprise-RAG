from argparse import ArgumentParser
from pathlib import Path

from app.db.database import SessionLocal
from app.repositories.document_repository import (
    create_document,
    create_document_chunk,
    get_document_by_filename,
)
from app.services.embeddings import EmbeddingService
from app.services.ingest import ingestion_service
from app.core.logging import logger


def ingest_document(pdf_path: str) -> None:
    db = SessionLocal()

    try:
        filename = Path(pdf_path).name

        logger.info(f"Ingesting '{filename}'...")

        # Validate the input file
        pdf = Path(pdf_path)

        if not pdf.exists():
            raise FileNotFoundError(f"File not found: {pdf}")

        existing_document = get_document_by_filename(
            db=db,
            filename=filename,
        )

        if existing_document is not None:
            logger.info(
                f"Document '{filename}' already exists "
                f"(id={existing_document.id})."
            )
            logger.info("Skipping ingestion.")
            return

        # Extract text
        text = ingestion_service.extract_text(str(pdf))

        # Chunk
        chunks = ingestion_service.chunk_text(
            text,
            chunk_size=500,
            chunk_overlap=100,
        )

        # Embed
        embedding_service = EmbeddingService()
        embeddings = embedding_service.embed_batch(chunks)

        # Insert document
        document = create_document(db, filename)

        # Insert chunks
        for chunk_index, (chunk, embedding) in enumerate(
            zip(chunks, embeddings)
        ):
            create_document_chunk(
                db=db,
                document_id=document.id,
                chunk_index=chunk_index,
                content=chunk,
                embedding=embedding,
            )

        db.commit()

        logger.info(f"✓ Successfully ingested {len(chunks)} chunks.")

    finally:
        db.close()


def main() -> None:
    parser = ArgumentParser(
        description="Ingest a PDF into the Enterprise RAG database."
    )

    parser.add_argument(
        "pdf_path",
        help="Path to the PDF file.",
    )

    args = parser.parse_args()

    ingest_document(args.pdf_path)


if __name__ == "__main__":
    main()