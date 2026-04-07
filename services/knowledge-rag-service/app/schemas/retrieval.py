from pydantic import BaseModel, Field


class RetrievalRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    collection_slug: str = Field(min_length=2, max_length=150)
    top_k: int | None = Field(default=None, ge=1, le=20)


class Citation(BaseModel):
    document_id: str
    document_title: str
    chunk_id: str
    chunk_index: int
    score: float
    source_uri: str | None = None


class RetrievalResult(BaseModel):
    document_id: str
    document_title: str
    chunk_id: str
    chunk_index: int
    content: str
    score: float
    source_uri: str | None = None
    citation: Citation


class RetrievalResponse(BaseModel):
    query: str
    results: list[RetrievalResult]
