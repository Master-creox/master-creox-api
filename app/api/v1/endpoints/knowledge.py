"""Knowledge endpoints: search the field-pack knowledge base.

Any valid API key may search (same pattern as GET /developer/me) — the
knowledge base is the shared brain for Akash's projects, so every key
that can chat can also look things up directly.
"""
from fastapi import APIRouter, Depends, Query

from app.core.security import require_key
from app.schemas.knowledge import (
    KnowledgeCategoriesResponse,
    KnowledgeSearchResponse,
)
from app.services.knowledge_base import (
    knowledge_categories,
    search_knowledge,
    total_entries,
)

router = APIRouter(tags=["knowledge"])


@router.get("/knowledge/search", response_model=KnowledgeSearchResponse,
            dependencies=[Depends(require_key)])
def knowledge_search(q: str = Query(min_length=1, max_length=500),
                     field: str | None = Query(default=None, max_length=60),
                     limit: int = Query(default=5, ge=1, le=20)):
    return {
        "query": q,
        "field": field,
        "total_entries": total_entries(),
        "results": search_knowledge(q, field=field, limit=limit),
    }


@router.get("/knowledge/categories", response_model=KnowledgeCategoriesResponse,
            dependencies=[Depends(require_key)])
def knowledge_category_list():
    return {"total_entries": total_entries(),
            "categories": knowledge_categories()}
