from app.db.database import SessionLocal
from app.services.rag import RAGService

db = SessionLocal()

try:
    rag_service = RAGService()

    answer = rag_service.answer_question(
        db=db,
        question="What is the Transformer architecture?",
    )

    print(answer)

finally:
    db.close()