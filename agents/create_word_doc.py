from docx import Document

def format_as_docx(title, summary_md):
    doc = Document()
    doc.add_heading(title, level=1)
    for line in summary_md.split("\n"):
        doc.add_paragraph(line)
    path = "outputs/generated_page.docx"
    doc.save(path)
    return path
