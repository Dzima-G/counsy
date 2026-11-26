from uuid import UUID

from pydantic import BaseModel


class SearchQuery(BaseModel):
    question: str


class SearchResult(BaseModel):
    content: str
    """Chunk content."""
    title: str
    """Document title."""
    source: str
    """Document source."""
    document_id: UUID
    """Document ID."""


class AskResponse(BaseModel):
    answer: str
    """Response LLM."""
    sources: list[SearchResult]
    """Search Result."""
