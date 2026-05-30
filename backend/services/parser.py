"""
Resume file parser — extracts raw text from PDF and DOCX files.
No external APIs. Pure local parsing.
"""

import io
from pathlib import Path
from pypdf import PdfReader
from docx import Document


def parse_pdf(file_bytes: bytes) -> str:
    """Extract text from a PDF file."""
    reader = PdfReader(io.BytesIO(file_bytes))
    text_parts = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)
    return '\n'.join(text_parts)


def parse_docx(file_bytes: bytes) -> str:
    """Extract text from a DOCX file."""
    doc = Document(io.BytesIO(file_bytes))
    text_parts = []
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            text_parts.append(paragraph.text)
    # Also extract from tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    text_parts.append(cell.text)
    return '\n'.join(text_parts)


def parse_resume_file(file_bytes: bytes, filename: str) -> str:
    """
    Parse a resume file and return raw text.
    Supports PDF and DOCX formats.
    """
    ext = Path(filename).suffix.lower()
    
    if ext == '.pdf':
        return parse_pdf(file_bytes)
    elif ext in ('.docx', '.doc'):
        return parse_docx(file_bytes)
    else:
        raise ValueError(f"Unsupported file format: {ext}. Use PDF or DOCX.")
