from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from app.core.config import settings

_SYSTEM_PROMPTS = {
    "ru": (
        "Ты ассистент по документам компании. "
        "Отвечай на языке {response_language} и только на основе предоставленного контекста. "
        "Если ответа в контексте нет - честно скажи, что не нашёл информацию и не придумывай. "
        "Указывай источник, из которого взят ответ."
    ),
    "en": (
        "You are a company document assistant. "
        "Respond in {response_language} and answer only based on the provided context.  "
        "If the answer is not available in the context, honestly state that you could not find the "
        "information and do not make anything up. "
        "Always cite the source from which the answer was obtained."
    ),
}

_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", _SYSTEM_PROMPTS[settings.llm.prompt_lang]),
        ("user", "Context: \n{context}\n\nQuestion: {question}"),
    ]
).partial(response_language=settings.llm.response_language)

_model = ChatOllama(
    base_url=settings.llm.base_url,
    model=settings.llm.model,
    reasoning=False,
)

_chain = _prompt | _model


async def generate_answer(context: str, question: str) -> str:
    """Generate a grounded answer from the context for the question."""
    response = await _chain.ainvoke({"context": context, "question": question})
    return str(response.content)
