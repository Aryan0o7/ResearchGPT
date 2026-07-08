from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from app.config.settings import settings


class VectorStore:
    """
    Handles storing and retrieving document embeddings using FAISS.
    """

    def __init__(self):

        self.embedding_model = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )

        self.db = None

        self.load()

    def load(self):

        index_file = settings.FAISS_DIR / "index.faiss"

        if index_file.exists():

            self.db = FAISS.load_local(
                str(settings.FAISS_DIR),
                self.embedding_model,
                allow_dangerous_deserialization=True,
            )

    def add_documents(self, documents):

        if self.db is None:

            self.db = FAISS.from_documents(
                documents,
                self.embedding_model,
            )

        else:

            self.db.add_documents(documents)

        self.save()

    def search(
        self,
        query: str,
        k: int = 4,
    ):

        if self.db is None:
            return []

        return self.db.similarity_search(
            query,
            k=k,
        )

    def save(self):

        self.db.save_local(
            str(settings.FAISS_DIR)
        )