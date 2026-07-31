from app.db.database import SessionLocal
from app.models.document import Document
from app.repositories.document_repository import (
    create_document,
    create_document_chunk,
    search_similar_chunks,
)


def make_vector(index: int) -> list[float]:
    vector = [0.0] * 384
    vector[index] = 1.0
    return vector


def test_search_similar_chunks():
    db = SessionLocal()

    filename = "pytest_test_document.pdf"

    try:
        document = create_document(
            db=db,
            filename=filename,
        )

        db.flush()

        create_document_chunk(
            db=db,
            document_id=document.id,
            chunk_index=0,
            content="This is the most relevant chunk.",
            embedding=make_vector(0),
        )

        create_document_chunk(
            db=db,
            document_id=document.id,
            chunk_index=1,
            content="This is the second most relevant chunk.",
            embedding=make_vector(0),
        )

        create_document_chunk(
            db=db,
            document_id=document.id,
            chunk_index=2,
            content="This is the least relevant chunk.",
            embedding=make_vector(1),
        )

        db.commit()

        query_embedding = make_vector(0)

        results = search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            top_k=2,
        )

        assert len(results) == 2

        result_chunks = [chunk for chunk, distance in results]

        result_contents = {
            chunk.content
            for chunk in result_chunks
        }

        assert result_contents == {
            "This is the most relevant chunk.",
            "This is the second most relevant chunk.",
        }

        distances = [distance for chunk, distance in results]

        assert distances[0] == 0
        assert distances[1] == 0

    finally:
        document = (
            db.query(Document)
            .filter_by(filename=filename)
            .first()
        )

        if document:
            db.delete(document)
            db.commit()

        db.close()