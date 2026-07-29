from contextlib import asynccontextmanager

from fastapi import FastAPI

from sqlalchemy import text
from app.db.database import engine
from app.services.rag import RAGService
from app.api.routes import rag
from app.core.logging import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting Enterprise RAG application...")
    yield
    logger.info("Shutting down Enterprise RAG application...")


app = FastAPI(
    title="Enterprise RAG",
    version="1.0.0",
    lifespan=lifespan,
)

app.state.rag_service = RAGService()

app.include_router(rag.router)

@app.get("/")
def root():
    return {"message": "Enterprise RAG is running!"}


@app.get("/health/db")
def health_db():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        return {"result": result.scalar()}