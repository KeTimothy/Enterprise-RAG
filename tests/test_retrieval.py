from app.db.database import SessionLocal
from app.repositories.document_repository import search_similar_chunks
from app.services.embeddings import EmbeddingService


def test_retrieval_returns_chunks():
    embedding_service = EmbeddingService()

    query_embedding = embedding_service.embed_query(
        "What is the annual leave policy?"
    )

    with SessionLocal() as db:
        results = search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            top_k=3,
        )

    assert len(results) <= 3

    for chunk, distance in results:
        assert chunk.content
        assert chunk.document.filename
        assert isinstance(distance, float)