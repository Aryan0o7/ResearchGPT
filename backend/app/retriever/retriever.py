from app.vectorstore.instance import vectorstore

class Retriever:

    def __init__(self):

        self.vectorstore = vectorstore

    def retrieve(
        self,
        query: str,
        k: int = 8,
    ):

        documents = self.vectorstore.search(
            query=query,
            k=k,
        )

        # Validate context
        if not documents:
            context = "No relevant documents found."
            sources = []
        else:
            context = "\n\n".join(
                doc.page_content
                for doc in documents
            )
           

            sources = []

            for doc in documents:

                sources.append(
                    {
                        "source": doc.metadata.get("source", "Unknown"),
                        "page": doc.metadata.get("page", 0),
                    }
                )

        return context, sources