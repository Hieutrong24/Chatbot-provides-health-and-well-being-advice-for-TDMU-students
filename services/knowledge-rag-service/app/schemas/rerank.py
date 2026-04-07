from pydantic import BaseModel


class RerankItem(BaseModel):
    chunk_id: str
    content: str
    score: float | None = None


class RerankRequest(BaseModel):
    query: str
    items: list[RerankItem]


class RerankResponseItem(BaseModel):
    chunk_id: str
    content: str
    score: float


class RerankResponse(BaseModel):
    items: list[RerankResponseItem]
