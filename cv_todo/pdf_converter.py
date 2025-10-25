# cv_todo/pdf_converter.py
from typing import Tuple
from pathlib import Path
import fitz  # PyMuPDF

def convert_pdf_to_text(pdf_path: str) -> Tuple[str, str]:
    p = Path(pdf_path)
    if not p.exists():
        return "", "not_found"
    if p.stat().st_size == 0:
        return "", "empty"

    try:
        texts = []
        with fitz.open(pdf_path) as doc:
            for page in doc:
                t = page.get_text("text")
                if t and t.strip():
                    texts.append(t)
        return ("\n".join(texts).strip(), "pymupdf")
    except Exception as e:
        # dosya hasarlıysa veya PDF değilse kibarca dön
        return "", f"error:{type(e).__name__}"

