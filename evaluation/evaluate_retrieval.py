import json

from app.core.database import SessionLocal
from app.repositories.document_repository import search_similar_chunks
from app.services.embeddings import EmbeddingService


DATASET_PATH = "evaluation/datasets/rag_baseline.json"


def load_dataset():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    dataset = load_dataset()

    embedding_service = EmbeddingService()

    db = SessionLocal()

    try:
        for item in dataset:
            question_id = item["id"]
            question = item["question"]
            expected_document = item["expected_document"]

            print("\n" + "=" * 80)
            print(f"ID: {question_id}")
            print(f"Question: {question}")
            print(f"Expected document: {expected_document}")
            print("=" * 80)

            query_embedding = embedding_service.embed_query(question)

            results = search_similar_chunks(
                db=db,
                query_embedding=query_embedding,
                top_k=5,
            )

            for rank, (chunk, distance) in enumerate(results, start=1):
                similarity = 1 - distance

                print(f"\nRank {rank}")
                print(f"Document: {chunk.document.filename}")
                print(f"Chunk index: {chunk.chunk_index}")
                print(f"Similarity: {similarity:.3f}")
                print(f"Content:\n{chunk.content[:1000]}")


    finally:
        db.close()


if __name__ == "__main__":
    main()