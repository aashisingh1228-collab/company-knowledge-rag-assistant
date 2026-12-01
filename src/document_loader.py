
from pathlib import Path
import pymupdf
from docx import Document


def load_pdf(file_path):
    """Extract text from a PDF file."""
    text = ""

    pdf = pymupdf.open(file_path)

    for page in pdf:
        text += page.get_text() + "\n"

    pdf.close()
    return text


def load_docx(file_path):
    """Extract text from a DOCX file."""
    document = Document(file_path)

    text = "\n".join(
        paragraph.text for paragraph in document.paragraphs
    )

    return text


def load_txt(file_path):
    """Extract text from a TXT file."""
    return Path(file_path).read_text(encoding="utf-8")


def load_document(file_path):
    """Identify the file type and extract its text."""

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        text = load_pdf(file_path)

    elif extension == ".docx":
        text = load_docx(file_path)

    elif extension == ".txt":
        text = load_txt(file_path)

    else:
        raise ValueError(f"Unsupported file type: {extension}")

    if not text.strip():
        raise ValueError(f"No readable text found in {file_path.name}")

    return {
        "file_name": file_path.name,
        "file_type": extension,
        "text": text
    }
