from groq import Groq

from app.config.settings import settings


class QwenLLM:
    """
    LLM wrapper using Groq instead of Ollama.
    """

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

        self.model = settings.GROQ_MODEL

    def generate(
        self,
        question: str,
        context: str,
        history: list,
    ) -> str:

        conversation = ""

        for message in history:

            conversation += (
                f"{message['role'].capitalize()}: "
                f"{message['content']}\n"
            )

        prompt = f"""
You are ResearchGPT, a friendly AI assistant.

You have two responsibilities:

1. If the user is greeting, introducing themselves, thanking you, or having normal conversation,
   respond naturally and politely without requiring document context.

2. If the user asks about the uploaded documents,
   answer ONLY using the retrieved context.

If a document-related answer is not found in the retrieved context, reply:

"I couldn't find that information in the uploaded documents."

Never invent facts about the uploaded documents.

=====================
Conversation History
=====================

{conversation}

=====================
Retrieved Context
=====================

{context}

=====================
Question
=====================

{question}
"""
        print("=" * 80)
        print("QUESTION:")
        print(question)

        print("=" * 80)
        print("CONTEXT:")
        print(context)

        print("=" * 80)
        print("PROMPT:")
        print(prompt)
        print("=" * 80)

        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = response.choices[0].message.content

        print("=" * 80)
        print("GROQ RAW RESPONSE")
        print(response)
        print("=" * 80)

        print("ANSWER =", repr(answer))
        print("=" * 80)

        return answer
    