from collections.abc import Generator

from app.db.database import SessionLocal

from fastapi import Request

from app.services.rag import RAGService


def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_rag_service(request: Request) -> RAGService:
    return request.app.state.rag_service