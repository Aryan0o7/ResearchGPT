from app.retriever.retriever import Retriever
from app.llm.qwen import QwenLLM

retriever = Retriever()

llm = QwenLLM()


def retrieve_node(state):

    context, sources = retriever.retrieve(
        state["question"]
    )
    print("=" * 80)
    print("Retrieved Context")
    print(context)
    print("=" * 80)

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
