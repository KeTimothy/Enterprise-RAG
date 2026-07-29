from sqlalchemy.orm import Session
from typer import prompt

from app.repositories.document_repository import search_similar_chunks
from app.schemas.rag import RAGResponse, Source
from app.services.embeddings import EmbeddingService
from app.services.llm import LLMService
from app.services.prompt_builder import PromptBuilder
from app.core.logging import logger

from time import time


class RAGService:

    def __init__(self):
        self.embedding_service = EmbeddingService()

    def answer_question(
        self,
        db: Session,
        question: str,
    ) -> RAGResponse:
        overall_start = time()
        start = time()
        query_embedding = self.embedding_service.embed_query(question)
        embedding_time = time() - start
        logger.info("Embedding query :%.2f seconds.", embedding_time)


        start = time()
        chunks = search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
        )
        similarity_time = time() - start
        logger.info("Searching similar chunks :%.2f seconds.", similarity_time)

        context_chunks = [
            chunk.content
            for chunk, distance in chunks
        ]

        sources = [
            Source(
                document=chunk.document.filename,
                chunk_index=chunk.chunk_index,
                similarity_score= round(1 - distance, 3),  # Convert distance to similarity
            )
            for chunk, distance in chunks
        ]
        for source in sources:
            logger.info("Source: %s, Chunk Index: %d", source.document, source.chunk_index)

        start = time()
        prompt = PromptBuilder.build_prompt(
            question=question,
            context_chunks=context_chunks,
        )
        prompt_time = time() - start
        logger.info("Building prompt :%.2f seconds.", prompt_time)

        start = time()
        answer = LLMService.generate(prompt)
        answer_time = time() - start
        logger.info("Generating answer :%.2f seconds.", answer_time)

        logger.info("Total time for RAGService.answer_question: %.2f seconds.", time() - overall_start)

        return RAGResponse(
            answer=answer,
            sources=sources,
        )