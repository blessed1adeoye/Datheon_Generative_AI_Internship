
from pathlib import Path

from pypdf import PdfReader


DOCUMENTS_DIR = Path(__file__).resolve().parent.parent / "documents"


def load_documents():
    """Load text and PDF files from the documents directory."""

    documents = []

    for file_path in DOCUMENTS_DIR.iterdir():

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() == ".txt":
            text = file_path.read_text(encoding="utf-8")

        elif file_path.suffix.lower() == ".pdf":
            reader = PdfReader(str(file_path))
            text = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        else:
            continue

        if text.strip():
            documents.append({
                "content": text,
                "source": file_path.name,
            })

    if not documents:
        raise ValueError(
            f"No readable documents found in {DOCUMENTS_DIR}"
        )

    return documents
