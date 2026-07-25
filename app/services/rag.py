from sqlalchemy.orm import Session
from typer import prompt

from app.repositories.document_repository import search_similar_chunks
from app.services.embeddings import EmbeddingService
from app.services.llm import LLMService
from app.services.prompt_builder import PromptBuilder


class RAGService:

    def __init__(self):
        self.embedding_service = EmbeddingService()

    def answer_question(
        self,
        db: Session,
        question: str,
    ) -> str:

        query_embedding = self.embedding_service.embed_query(question)

        chunks = search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
        )
        
        print("\n=== RETRIEVED CHUNKS ===")
        for i, chunk in enumerate(chunks):
            print(f"\nChunk {i+1}")
            print(chunk.content)

        context_chunks = [
            chunk.content
            for chunk in chunks
        ]

        prompt = PromptBuilder.build_prompt(
            question=question,
            context_chunks=context_chunks,
        )
        print("\n========== PROMPT ==========")
        print(prompt)

        answer = LLMService.generate(prompt)

        return answer