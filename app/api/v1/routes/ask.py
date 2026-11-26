from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.domains.documents.search import AskService
from app.schemas.search import AskResponse, SearchQuery, SearchResult

router = APIRouter(prefix="/ask", tags=["ask"])


@router.post("", response_model=AskResponse)
async def ask(data: SearchQuery, session: AsyncSession = Depends(get_db_session)) -> AskResponse:
    """Answer a question using relevant documents and return the answer with sources."""
    service = AskService(session)
    answer, chunks = await service.ask(data.question)
    sources = [
        SearchResult(
            content=chunk.content,
            title=chunk.document.title,
            source=chunk.document.source,
            document_id=chunk.document_id,
        )
        for chunk in chunks
    ]
    return AskResponse(
        answer=answer,
        sources=sources,
    )
