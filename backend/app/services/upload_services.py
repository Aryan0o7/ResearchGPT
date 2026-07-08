from pathlib import Path
from fastapi import UploadFile, HTTPException
from typing import List
import shutil


class UploadService:
    def __init__(self, upload_dir: str = "data/uploads"):
        self.upload_dir = Path(upload_dir)
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    def save_files(self, files: List[UploadFile]):
        uploaded = []

        for file in files:

            if file.content_type != "application/pdf":
                raise HTTPException(
                    status_code=400,
                    detail=f"{file.filename} is not a PDF."
                )

            save_path = self.upload_dir / file.filename

            with save_path.open("wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            uploaded.append({
                "filename": file.filename,
                "size": save_path.stat().st_size,
                "status": "saved"
            })

        return {"uploaded": uploaded}