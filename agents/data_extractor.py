import os
import pdfplumber
from docx import Document

def extract_data(source: str) -> str:
    if source.lower().endswith(".pdf"):
        text = ""
        with pdfplumber.open(source) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text

    if source.lower().endswith((".docx", ".doc")):
        doc = Document(source)
        return "\n".join(para.text for para in doc.paragraphs)

    # fall back to your existing URL/file logic…

