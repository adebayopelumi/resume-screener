import pdfplumber
from docx import Document
from docx.table import Table
import re


def extract_text_from_pdf(file) -> str:
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return clean_text(text)


def _docx_lines(container) -> list[str]:
    """Paragraph and table text in document order, including tables inside tables.

    Many resume templates put skills or the whole layout in tables, which
    doc.paragraphs alone skips.
    """
    lines = []
    for block in container.iter_inner_content():
        if isinstance(block, Table):
            seen = set()  # a merged cell appears once per grid cell it spans
            for row in block.rows:
                for cell in row.cells:
                    if cell._tc not in seen:
                        seen.add(cell._tc)
                        lines.extend(_docx_lines(cell))
        else:
            lines.append(block.text)
    return lines


def extract_text_from_docx(file) -> str:
    doc = Document(file)
    return clean_text("\n".join(_docx_lines(doc)))


def extract_text(file, filename: str) -> str:
    ext = filename.lower().split(".")[-1]
    if ext == "pdf":
        return extract_text_from_pdf(file)
    elif ext in ("docx", "doc"):
        return extract_text_from_docx(file)
    elif ext == "txt":
        return clean_text(file.read().decode("utf-8", errors="ignore"))
    return ""


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\x00-\x7F]+", " ", text)
    return text.strip()
