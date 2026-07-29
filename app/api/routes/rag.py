from sqlalchemy.orm import Session

from fastapi import APIRouter, Depends

from app.api.dependencies import get_db, get_rag_service
from app.schemas.rag import QuestionRequest, RAGResponse
from app.services.rag import RAGService


router = APIRouter(
    prefix="/rag",
    tags=["RAG"],
)


@router.post("/ask", response_model=RAGResponse)
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db),
    rag_service: RAGService = Depends(get_rag_service),
) -> RAGResponse:

    return rag_service.answer_question(
        db=db,
        question=request.question,
    )