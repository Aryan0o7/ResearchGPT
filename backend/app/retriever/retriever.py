from app.vectorstore.vectorstore import VectorStore


class Retriever:

    def __init__(self):

        self.vectorstore = VectorStore()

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
            # print("="*80)
            # print(context)
            # print("="*80)
           

            sources = []

            for doc in documents:

                sources.append(
                    {
                        "source": doc.metadata.get("source", "Unknown"),
                        "page": doc.metadata.get("page", 0),
                    }
                )

        return context, sources