from pydantic import BaseModel


class LLMMessage(BaseModel):
    role: str
    content: str


class LLMRequest(BaseModel):
    messages: list[LLMMessage]
    temperature: float = 0.2


class LLMResponse(BaseModel):
    answer: str
    usage_tokens: int = 0
