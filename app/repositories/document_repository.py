from pgvector.sqlalchemy import Vector
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.orm import joinedload

from app.models import Document, DocumentChunk


def create_document(
    db: Session,
    filename: str,
) -> Document:
    """
    Create a new document in the database.

    Args:
        db (Session): The database session.
        filename (str): The filename of the document.

    Returns:
        Document: The created document.
    """
    
    document = Document(filename=filename)

    db.add(document)
    db.flush()

    return document

def get_document_by_filename(
    db: Session,
    filename: str,
) -> Document | None:
    """
    Retrieve a document by its filename.

    Args:
        db (Session): The database session.
        filename (str): The filename to search for.

    Returns:
        Document | None: The matching document, if found.
    """

    stmt = (
        select(Document)
        .where(Document.filename == filename)
    )

    return db.scalar(stmt)

def create_document_chunk(
    db: Session,
    document_id: int,
    chunk_index: int,
    content: str,
    embedding: list[float],
) -> DocumentChunk:
    """
    Create a new document chunk in the database.

    Args:
        db (Session): The database session.
        document_id (int): The ID of the document to which the chunk belongs.
        chunk_index (int): The index of the chunk within the document.
        content (str): The content of the chunk.
        embedding (list[float]): The embedding vector for the chunk.

    Returns:
        DocumentChunk: The created document chunk.
    """

    chunk = DocumentChunk(
        document_id=document_id,
        chunk_index=chunk_index,
        content=content,
        embedding=embedding,
    )

    db.add(chunk)

    return chunk

def search_similar_chunks(
    db: Session,
    query_embedding: list[float],
    top_k: int = 5,
) -> list[tuple[DocumentChunk, float]]:
    """
    Search for the most similar document chunks based on the provided embedding.

    Args:
        db (Session): The database session.
        query_embedding (list[float]): The embedding vector to search against.
        top_k (int): The number of top similar chunks to return.

    Returns:
        list[tuple[DocumentChunk, float]]:
            Tuples of (document chunk, cosine distance)
    """
    distance = DocumentChunk.embedding.cosine_distance(query_embedding).label("distance")
    
    stmt = (
        select(DocumentChunk, distance)
        .options(joinedload(DocumentChunk.document))
        .order_by(distance)
        .limit(top_k)
    )
    return db.execute(stmt).all()