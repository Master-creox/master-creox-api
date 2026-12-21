"""Knowledge search schemas (field-pack knowledge base)."""
from pydantic import BaseModel


class KnowledgeResult(BaseModel):
    id: str
    field: str
    title: str
    content: str
    source: str
    score: int


class KnowledgeSearchResponse(BaseModel):
    query: str
    field: str | None = None
    total_entries: int
    results: list[KnowledgeResult]


class KnowledgeCategory(BaseModel):
    field: str
    description: str
    entries: int


class KnowledgeCategoriesResponse(BaseModel):
    total_entries: int
    categories: list[KnowledgeCategory]
