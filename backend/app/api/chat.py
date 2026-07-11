from fastapi import APIRouter
from langchain_core.messages import HumanMessage

from app.graph.builder import graph
from app.schemas.chat import ChatRequest

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/")
def chat(request: ChatRequest):
    
    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=request.message)
            ]
        }
    )

    return {
        "response": result["messages"][-1].content
    }