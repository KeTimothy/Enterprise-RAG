from app.db.database import SessionLocal
from app.services.rag import RAGService


rag_service = RAGService()

question = "How does NVIDIA's Data Center business relate to its AI strategy?"

with SessionLocal() as db:
    response = rag_service.answer_question(
        db=db,
        question=question,
    )

print(f"\nQuestion:\n{question}")
print(f"\nAnswer:\n{response.answer}")

print("\nSources:")
for source in response.sources:
    print(
        f"- {source.document} "
        f"(chunk {source.chunk_index}, "
        f"similarity={source.similarity_score})"
    )