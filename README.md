# Enterprise RAG Assistant

![Enterprise RAG Assistant](assets/enterprise-rag-hero.png)

## Overview

A local-first Retrieval-Augmented Generation (RAG) application that turns PDF documents into a searchable knowledge base, allowing users to ask questions and receive answers grounded in the source material.

Built with FastAPI, PostgreSQL, pgvector, and locally hosted LLMs through Ollama, the project demonstrates an end-to-end RAG pipeline without relying on external LLM APIs.

## Key Features

- **PDF Ingestion:** Extracts text from PDF documents and splits it into overlapping chunks.
- **Semantic Retrieval:** Finds relevant document passages using vector embeddings and similarity search.
- **Context-Grounded Answers:** Generates responses using retrieved passages, with a fallback when the documents do not contain relevant information.
- **Local LLM Inference:** Runs Qwen3 4B Instruct locally through Ollama.
- **Source Tracking:** Returns document names, chunk indices, and similarity scores alongside answers.
- **REST API:** Exposes question-answering functionality through FastAPI.

## System Architecture

The application follows a two-stage RAG pipeline: document ingestion and question answering.

![System Architecture](assets/architecture.png)

1. **Document Ingestion:** PDF text is extracted and divided into overlapping chunks.
2. **Embedding Generation:** Each chunk is converted into a vector representation.
3. **Vector Storage:** Embeddings and document metadata are stored in PostgreSQL using pgvector.
4. **Retrieval:** User questions are embedded and matched against stored chunks using cosine similarity.
5. **Answer Generation:** Retrieved passages are added to the prompt, which is sent to the local LLM to generate a grounded response.

## Technical Implementation

- **Document Processing:** Uses PyPDF for text extraction and overlapping chunking to preserve context across passages. Duplicate document filenames are detected during ingestion.
- **Embeddings:** Uses `BAAI/bge-small-en-v1.5` through Sentence Transformers, producing 384-dimensional embeddings.
- **Vector Retrieval:** Stores embeddings in PostgreSQL with pgvector and retrieves the top 5 most similar chunks using cosine similarity.
- **Answer Generation:** Passes retrieved context to Qwen3 4B Instruct through Ollama. The prompt instructs the model to answer using the supplied context, with a predefined fallback when the information is unavailable.
- **API & Backend:** Uses FastAPI and SQLAlchemy, with separate services and repositories for document processing, retrieval, and answer generation.

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| API | FastAPI |
| Database | PostgreSQL, pgvector |
| ORM | SQLAlchemy |
| Embeddings | Sentence Transformers, BGE-small |
| LLM | Qwen3 4B Instruct |
| LLM Runtime | Ollama |
| Document Processing | PyPDF |
| Testing | Pytest |
| Environment | Docker, Docker Compose |

## Getting Started

### Prerequisites

- Python
- Docker
- Ollama
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/KeTimothy/Enterprise-RAG.git
cd Enterprise-RAG
```

### 2. Start PostgreSQL

```bash
docker compose up -d
```

### 3. Initialize the Database

Run the migration to enable pgvector and create the required tables:

```bash
docker exec -i enterprise-rag-db psql -U postgres -d enterprise_rag < migrations/001_init.sql
```

### 4. Set Up the Python Environment

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5433/enterprise_rag
```

### 6. Start Ollama

Pull the model:

```bash
ollama pull qwen3:4b-instruct-2507-q4_K_M
```

Ensure Ollama is running before starting the application.

### 7. Start the API

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

### 8. Ingest PDF Documents

Run the ingestion script with one or more PDF files:

```bash
python -m scripts.ingest_document path/to/document.pdf
```

Multiple documents can also be ingested in one command:

```bash
python -m scripts.ingest_document document1.pdf document2.pdf
```

## Usage

Once the application is running and documents have been ingested, send a question to the RAG endpoint.

**Endpoint:** `POST /rag/ask`

**Request:**

```json
{
  "question": "What is the main contribution of the paper?"
}
```

**Example Response:**

```json
{
  "answer": "The paper introduces ...",
  "sources": [
    {
      "document": "example.pdf",
      "chunk_index": 0,
      "similarity_score": 0.85
    }
  ]
}
```

The response includes the generated answer and the retrieved source passages' metadata.

Interactive API documentation is available at `http://localhost:8000/docs`.

## Testing

The project includes Pytest coverage for core components, including:

- Document ingestion and processing
- Embedding generation
- Vector retrieval
- RAG pipeline
- API endpoints

Run the test suite with:

```bash
pytest
```

Some tests require supporting services or local model dependencies to be available.

## Limitations & Future Improvements

- **RAG Evaluation:** The current evaluation workflow is limited. A more complete question-and-ground-truth dataset, retrieval metrics, and answer-quality evaluation would help measure system performance.
- **Retrieval Quality:** Experiment with alternative chunking strategies, hybrid keyword and semantic retrieval, metadata filtering, and reranking.
- **Document Management:** Add support for document deletion, updates, versioning, and re-indexing.
- **Scalability:** Introduce asynchronous document ingestion and background processing for larger document collections.
- **Production Readiness:** Improve authentication, authorization, logging, monitoring, and deployment workflows.