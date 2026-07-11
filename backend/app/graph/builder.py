from langgraph.graph import StateGraph, START, END

from app.graph.agent import chatbot
from app.graph.state import AgentState


builder = StateGraph(AgentState)

builder.add_node("chatbot", chatbot)

builder.add_edge(START, "chatbot")

builder.add_edge("chatbot", END)

graph = builder.compile()