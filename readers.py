from docx import Document
import PyPDF2

def read_docx(file_path):
    """Read text content from a .docx file."""
    doc = Document(file_path)
    return "\n".join([paragraph.text for paragraph in doc.paragraphs])


def read_pdf(file_path):
    """Read text content from a .pdf file."""
    text = []
    with open(file_path, 'rb') as f:
        pdf_reader = PyPDF2.PdfReader(f)
        for page in pdf_reader.pages:
            text.append(page.extract_text())
    return "\n".join(text)


def read_text_file(file_path):
    """Read content from a text file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()
