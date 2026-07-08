from typing import TypedDict


class GraphState(TypedDict):

    question: str

    history: list

    context: str

    answer: str

    sources: list