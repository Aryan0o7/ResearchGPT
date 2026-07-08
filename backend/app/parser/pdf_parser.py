import fitz

from langchain_core.documents import Document


class PDFParser:
    """
    Parses a PDF into page-level LangChain Documents.
    """

    def parse(
        self,
        pdf_path: str,
    ) -> list[Document]:

        pdf = fitz.open(pdf_path)

        documents = []

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text()

            if not text.strip():
                continue

            documents.append(

                Document(

                    page_content=text,

                    metadata={
                        "source": pdf_path.split("/")[-1],
                        "page": page_number,
                    }

                )

            )

        pdf.close()

        return documents