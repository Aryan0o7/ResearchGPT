from langchain_core.messages import AIMessage

from app.graph.state import AgentState
from app.llm.groq_client import llm


def chatbot(state: AgentState):

    response = llm.invoke(state["messages"])

    return {
        "messages": [
            AIMessage(content=response.content)
        ]
    }