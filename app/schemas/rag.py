from pydantic import BaseModel


class QuestionRequest(BaseModel):
    question: str


class Source(BaseModel):
    document: str
    chunk_index: int
    similarity_score: float


class RAGResponse(BaseModel):
    answer: str
    sources: list[Source]


class AnswerResponse(BaseModel):
    answer: str