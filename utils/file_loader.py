from pathlib import Path
from PyPDF2 import PdfReader
from docx import Document

# Supported File Types
SUPPORTED_EXTENSIONS = [".txt", ".pdf", ".docx"]


# TXT Loader
def load_text_file(path):

    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    except UnicodeDecodeError:

        try:
            with open(path, "r", encoding="latin-1") as f:
                return f.read()

        except Exception as e:
            print(f"Encoding Error: {e}")
            return ""

    except Exception as e:
        print(f"TXT Error: {e}")
        return ""


# PDF Loader
def load_pdf(path):

    text = ""

    try:
        reader = PdfReader(path)

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

    except Exception as e:
        print(f"PDF Error: {e}")

    return text


# DOCX Loader
def load_docx(path):

    text = ""

    try:
        doc = Document(path)

        for para in doc.paragraphs:

            if para.text.strip():
                text += para.text + "\n"

    except Exception as e:
        print(f"DOCX Error: {e}")

    return text

# Main Document Loader
def load_document(path):

    path = Path(path)

    # File existence check
    if not path.exists():
        print("File does not exist.")
        return None

    # Supported extension check
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        print("Unsupported file type.")
        return None

    # TXT
    if path.suffix.lower() == ".txt":
        return load_text_file(path)

    # PDF
    elif path.suffix.lower() == ".pdf":
        return load_pdf(path)

    # DOCX
    elif path.suffix.lower() == ".docx":
        return load_docx(path)

    return None