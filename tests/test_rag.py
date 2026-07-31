from unittest.mock import MagicMock, patch

from app.schemas.rag import RAGResponse
from app.services.rag import RAGService


def test_answer_question():
    db = MagicMock()

    rag_service = RAGService()

    rag_service.embedding_service.embed_query = MagicMock(
        return_value=[0.1, 0.2, 0.3]
    )

    mock_chunk_1 = MagicMock()
    mock_chunk_1.content = "Annual leave is 20 days per year."
    mock_chunk_1.chunk_index = 3
    mock_chunk_1.document.filename = "employee_handbook.pdf"

    mock_chunk_2 = MagicMock()
    mock_chunk_2.content = "Employees may carry forward unused leave."
    mock_chunk_2.chunk_index = 4
    mock_chunk_2.document.filename = "employee_handbook.pdf"

    retrieved_chunks = [
        (mock_chunk_1, 0.1),
        (mock_chunk_2, 0.2),
    ]

    with patch(
        "app.services.rag.search_similar_chunks",
        return_value=retrieved_chunks,
    ) as mock_search, patch(
        "app.services.rag.PromptBuilder.build_prompt",
        return_value="TEST PROMPT",
    ) as mock_prompt, patch(
        "app.services.rag.LLMService.generate",
        return_value="Employees receive 20 days of annual leave.",
    ) as mock_llm:

        response = rag_service.answer_question(
            db=db,
            question="How much annual leave do employees receive?",
        )

    # Check query embedding
    rag_service.embedding_service.embed_query.assert_called_once_with(
        "How much annual leave do employees receive?"
    )

    # Check retrieval
    mock_search.assert_called_once_with(
        db=db,
        query_embedding=[0.1, 0.2, 0.3],
    )

    # Check prompt construction
    mock_prompt.assert_called_once_with(
        question="How much annual leave do employees receive?",
        context_chunks=[
            "Annual leave is 20 days per year.",
            "Employees may carry forward unused leave.",
        ],
    )

    # Check LLM generation
    mock_llm.assert_called_once_with("TEST PROMPT")

    # Check response
    assert isinstance(response, RAGResponse)
    assert response.answer == "Employees receive 20 days of annual leave."

    # Check sources
    assert len(response.sources) == 2

    assert response.sources[0].document == "employee_handbook.pdf"
    assert response.sources[0].chunk_index == 3
    assert response.sources[0].similarity_score == 0.9

    assert response.sources[1].document == "employee_handbook.pdf"
    assert response.sources[1].chunk_index == 4
    assert response.sources[1].similarity_score == 0.8