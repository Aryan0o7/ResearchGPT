from fastapi import APIRouter

from app.database.memory import memory
from app.graph.graph import graph
from app.models.chat import ChatRequest, ChatResponse

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "/",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):
    try:
        # Load previous conversation
        history = memory.load_history(
            request.thread_id
        )

        # Run LangGraph
        result = graph.invoke(
        {
            "question": request.question,
            "history": history,
            "context": "",
            "answer": "",
            "sources": []
        }
    )

        answer = result["answer"]
        sources = result["sources"]

        memory.save_message(
        request.thread_id,
        "user",
        request.question
    )

        memory.save_message(
        request.thread_id,
        "assistant",
        answer
    )

        return ChatResponse(
        answer=answer,
        sources=sources
    )
    except Exception as e:
        return ChatResponse(
            answer=f"Error processing request: {str(e)}",
            sources=[]
        )


@router.delete("/clear/{thread_id}")
async def clear_chat(thread_id: str):
    
    memory.clear(thread_id)
    
    return {
        "message": "Chat history cleared"
    }