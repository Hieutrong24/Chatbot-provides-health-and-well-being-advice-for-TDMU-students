from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator


class IndexDocumentRequest(BaseModel):
    document_id: str = Field(min_length=36, max_length=36)
    chunk_size: int | None = Field(default=None, ge=1, le=4000)
    chunk_overlap: int | None = Field(default=None, ge=0, le=2000)

    @model_validator(mode='after')
    def validate_overlap(self):
        if self.chunk_size is not None and self.chunk_overlap is not None and self.chunk_overlap >= self.chunk_size:
            raise ValueError('chunk_overlap must be smaller than chunk_size')
        return self


class IndexDocumentResponse(BaseModel):
    job_id: str
    document_id: str
    status: str
    processed_chunks: int


class IndexingJobRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    document_id: str
    status: str
    processed_chunks: int
    error_message: str | None
    created_at: datetime
    updated_at: datetime
