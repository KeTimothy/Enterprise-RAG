from sqlalchemy.orm import Session

from fastapi import APIRouter, Depends

from app.api.dependencies import get_db, get_rag_service
from app.schemas.rag import QuestionRequest, AnswerResponse
from app.services.rag import RAGService


router = APIRouter(
    prefix="/rag",
    tags=["RAG"],
)


@router.post("/ask", response_model=AnswerResponse)
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db),
    rag_service: RAGService = Depends(get_rag_service),
) -> AnswerResponse:

    answer = rag_service.answer_question(
        db=db,
        question=request.question,
    )

    return AnswerResponse(answer=answer)