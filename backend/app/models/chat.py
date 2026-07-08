from pydantic import BaseModel


class Source(BaseModel):
    source: str
    page: int


class ChatRequest(BaseModel):
    thread_id: str
    question: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]