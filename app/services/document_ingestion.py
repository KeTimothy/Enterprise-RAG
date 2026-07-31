from pathlib import Path

from sqlalchemy.orm import Session

from app.repositories.document_repository import (
    create_document,
    create_document_chunk,
    get_document_by_filename,
)
from app.services.embeddings import EmbeddingService
from app.services.ingest import IngestionService


class DocumentIngestionService:

    def __init__(
        self,
        ingestion_service: IngestionService,
        embedding_service: EmbeddingService,
    ) -> None:

        self.ingestion_service = ingestion_service
        self.embedding_service = embedding_service

    def ingest_pdf(
        self,
        db: Session,
        pdf_path: str | Path,
    ) -> None:
        filename = Path(pdf_path).name

        if get_document_by_filename(
            db=db,
            filename=filename,
        ):
            raise ValueError(
                f"Document already exists: {filename}"
            )

        try:
            text = self.ingestion_service.extract_text(pdf_path)
            chunks = self.ingestion_service.chunk_text(text)
            embeddings = self.embedding_service.embed_batch(chunks)

            document = create_document(
                db=db,
                filename=filename,
            )

            db.flush()

            for index, (chunk, embedding) in enumerate(
                zip(chunks, embeddings)
            ):
                create_document_chunk(
                    db=db,
                    document_id=document.id,
                    chunk_index=index,
                    content=chunk,
                    embedding=embedding,
                )

            db.commit()

        except Exception:
            db.rollback()
            raise