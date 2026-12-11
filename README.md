# Enterprise RAG Assistant

<p align="center">
  <img src="assets/enterprise-rag-hero.png"
       alt="Enterprise RAG Assistant"
       width="100%">
</p>

An end-to-end Retrieval-Augmented Generation (RAG) system built to explore how documents can be searched and used to generate context-grounded answers.

The main goal of this project was to build a complete RAG pipeline and get hands-on experience with the different components involved.

## Tech Stack

* Python
* FastAPI
* PostgreSQL
* pgvector
* SQLAlchemy
* Docker
* Sentence Transformers
* Ollama
* Pytest

## Architecture

The system follows a simple RAG pipeline:

**Document → Text Extraction → Chunking → Embeddings → Vector Database → Similarity Search → Context → LLM → Answer**

The backend is split into separate services, repositories, API routes, and schemas to keep the different parts of the system organized.

## Current Features

* PDF document ingestion
* Text extraction and chunking
* Sentence-transformer embeddings
* Vector storage and similarity search using PostgreSQL and pgvector
* Local LLM inference through Ollama
* Context-grounded question answering
* FastAPI REST API
* Modular service and repository structure
* Dockerized PostgreSQL environment
* Duplicate document detection
* Automated tests for core components
* Basic performance measurement

## Evaluation Documents

The system was tested with a few different types of documents, including:

* *Attention Is All You Need*
* NVIDIA Annual Report

These were mainly used to test ingestion, retrieval, and question answering.

## Project Status

The main RAG pipeline is complete and working end-to-end.

Throughout the project, I noticed some parts that can be improved / investigated more to better increase the technology performance.

## Known Limitations

* Retrieval mainly relies on dense vector similarity search
* No formal retrieval evaluation dataset
* No systematic Recall@K or Precision@K measurements
* Limited experimentation with chunking strategies
* No hybrid keyword + semantic retrieval
* No dedicated reranking stage
* Limited metadata-aware retrieval
* No query rewriting or query expansion
* Limited handling of document versions and updated knowledge
* Answer evaluation is not automated
* Limited production monitoring and observability

Most of the limitations stated above are from the retrieval part and how the database store the dataset. Overhaul of how the dataset are stored could be possible.

## Future Development

Below are the possible improvements I can think of for the future development.

### Retrieval Evaluation

* Build a question-and-ground-truth evaluation dataset
* Measure Recall@K and Precision@K
* Compare different retrieval approaches

### Retrieval Improvements

* Experiment with different chunking strategies
* Test alternative embedding models (more dimensions)
* Add metadata-aware filtering
* Experiment with hybrid keyword and semantic search
* Add reranking with a cross-encoder

### Answer Evaluation

* Evaluate answer faithfulness
* Detect unsupported claims (hallucinations)
* Measure answer relevance and completeness

### Enterprise Knowledge

* Document versioning
* Document metadata and access control
* Handling updated or superseded documents
* Structured representations of enterprise knowledge

### Productionization

* Background document ingestion
* Better logging and observability
* Authentication and authorization
* CI/CD
* Scalable deployment and model serving

## Conclusion

This will be the final version for now. When I revisit this, the main focus would be improving the retrieval quality.