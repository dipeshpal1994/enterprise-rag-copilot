from pydantic import BaseModel, Field


class DocumentInput(BaseModel):
    tenant_id: str = Field(min_length=1, max_length=100)
    document_id: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1, max_length=200_000)


class QueryInput(BaseModel):
    tenant_id: str = Field(min_length=1, max_length=100)
    question: str = Field(min_length=2, max_length=4_000)
    top_k: int = Field(default=5, ge=1, le=20)
