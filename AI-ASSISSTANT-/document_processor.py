from io import BytesIO
from pathlib import Path
import docx
import fitz  # PyMuPDF

MAX_FILE_MB = 15
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

def extract_text(uploaded_file):
    suffix = Path(uploaded_file.name).suffix.lower()
    data = uploaded_file.getvalue()
    if len(data) > MAX_FILE_MB * 1024 * 1024:
        raise ValueError(f"File is larger than {MAX_FILE_MB} MB.")
    if suffix not in ALLOWED_EXTENSIONS:
        raise ValueError("Supported formats are PDF, DOCX, and TXT.")
    if suffix == ".pdf":
        doc = fitz.open(stream=data, filetype="pdf")
        text = "\n".join(page.get_text("text") for page in doc)
    elif suffix == ".docx":
        document = docx.Document(BytesIO(data))
        text = "\n".join(p.text for p in document.paragraphs)
        for table in document.tables:
            for row in table.rows:
                text += "\n" + " | ".join(cell.text for cell in row.cells)
    else:
        text = data.decode("utf-8", errors="replace")
    if not text.strip():
        raise ValueError("No readable text was found. If this is a scanned PDF, OCR is needed.")
    return text
