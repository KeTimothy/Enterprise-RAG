from app.services.embeddings import EmbeddingService
from app.services.ingest import IngestionService


def test_ingestion_and_embedding_counts():
    ingestion_service = IngestionService()
    embedding_service = EmbeddingService()

    text = ingestion_service.extract_text(
        "./data/attention_is_all_you_need.pdf"
    )

    chunks = ingestion_service.chunk_text(
        text,
        chunk_size=500,
        chunk_overlap=100,
    )

    embeddings = embedding_service.embed_batch(chunks)

    assert len(chunks) == len(embeddings)