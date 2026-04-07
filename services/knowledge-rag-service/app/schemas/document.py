from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CollectionCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    slug: str = Field(min_length=2, max_length=150, pattern=r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
    description: str | None = Field(default=None, max_length=2000)


class CollectionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    slug: str
    description: str | None
    created_at: datetime
    updated_at: datetime


class SourceCreate(BaseModel):
    kind: str = Field(min_length=1, max_length=50)
    uri: str | None = Field(default=None, max_length=2000)
    checksum: str = Field(min_length=64, max_length=128)


class SourceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    kind: str
    uri: str | None
    checksum: str
    created_at: datetime


class DocumentCreate(BaseModel):
    collection_id: str = Field(min_length=36, max_length=36)
    title: str = Field(min_length=1, max_length=255)
    content: str = Field(min_length=1, max_length=200000)
    mime_type: str = Field(default='text/plain', min_length=1, max_length=100)
    source_kind: str = Field(default='text', min_length=1, max_length=50)
    source_uri: str | None = Field(default=None, max_length=2000)


class DocumentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    collection_id: str
    source_id: str | None
    title: str
    content: str
    checksum: str
    mime_type: str
    status: str
    chunk_count: int
    indexed: bool
    created_at: datetime
    updated_at: datetime


class ChunkRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    document_id: str
    chunk_index: int
    content: str
    metadata_json: dict
    vector_id: str | None
    created_at: datetime
