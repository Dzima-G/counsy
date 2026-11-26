from collections.abc import Sequence

from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.embedder import embed_texts
from app.ai.llm import generate_answer
from app.core.config import SEARCH_TOP_K
from app.db.models import Chunk
from app.domains.documents.repository import ChunkRepository


class SearchService:
    """Semantic search over document chunks."""

    def __init__(self, session: AsyncSession) -> None:
        self._repository = ChunkRepository(session)

    async def search(self, question: str, limit: int = SEARCH_TOP_K) -> Sequence[Chunk]:
        """Return the chunks most relevant to the question."""
        query_vector = (await embed_texts([f"query: {question}"]))[0]
        chunks = await self._repository.search_similar(query_vector, limit)

        return chunks


class AskService:
    """Semantic search over document chunks."""

    def __init__(self, session: AsyncSession) -> None:
        self._search = SearchService(session)

    async def ask(self, question: str) -> tuple[str, Sequence[Chunk]]:
        """Generate an answer to the question from relevant chunks and return it with its sources."""
        chunks = await self._search.search(question)
        context = _build_context(chunks)
        answer = await generate_answer(context, question)

        return answer, chunks


def _build_context(chunks: Sequence[Chunk]) -> str:
    """Join chunk texts into one context string, each labeled with its document source."""
    return "\n\n".join(f"[Source: {chunk.document.title}]\n{chunk.content}" for chunk in chunks)
