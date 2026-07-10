from app.retriever.retriever import Retriever
from app.llm.qwen import QwenLLM


llm = QwenLLM()


def retrieve_node(state):
    retriever = Retriever()

    context, sources = retriever.retrieve(
        state["question"]
    )
    return {

        "context": context,

        "sources": sources
        
    }


def generate_node(state):

    answer = llm.generate(

        question=state["question"],

        context=state["context"],

        history=state["history"]

    )

    return {

        "answer": answer,

        "sources": state["sources"]

    }
