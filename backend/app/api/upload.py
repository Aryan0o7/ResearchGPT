from fastapi import APIRouter, UploadFile, File, HTTPException

from app.config.settings import settings
from app.parser.pdf_parser import PDFParser
from app.chunker.chunker import DocumentChunker
from app.vectorstore.vectorstore import VectorStore

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    file_path = settings.UPLOAD_DIR / file.filename

    with open(file_path, "wb") as pdf:
        pdf.write(await file.read())

    # Parse PDF
    parser = PDFParser()
    documents = parser.parse(str(file_path))

    # Validate documents
    if not documents:
        raise HTTPException(
            status_code=400,
            detail="PDF contains no readable text."
        )

    # Chunk Documents
    chunker = DocumentChunker()
    chunks = chunker.split(documents)

    # Store in FAISS
    vectorstore = VectorStore()
    vectorstore.add_documents(chunks)

    return {
        "filename": file.filename,
        "pages": len(documents),
        "chunks": len(chunks),
        "message": "Document indexed successfully"
    }