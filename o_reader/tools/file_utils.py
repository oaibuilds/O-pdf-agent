import fitz  # PyMuPDF
import pandas as pd
import os
import shutil
import re

def extract_text_from_pdf(filepath: str) -> str:
    """
    Extracts and returns all text from a PDF file.
    """
    text_parts = []
    try:
        with fitz.open(filepath) as doc:
            for page in doc:
                # "text" = plain text (más estable que autodetectar)
                text_parts.append(page.get_text("text"))
    except Exception as e:
        print(f"[Error extracting text] {filepath}: {e}")
        return ""
    return "".join(text_parts)

_slug_re = re.compile(r"[^a-zA-Z0-9._-]+")

def _slugify(name: str) -> str:
    # Evita espacios y caracteres problemáticos en nombres de archivos
    name = name.strip().replace(" ", "_")
    return _slug_re.sub("", name) or "unknown"

def _unique_path(path: str) -> str:
    """Si path existe, añade sufijo -1, -2, ... hasta que sea único."""
    if not os.path.exists(path):
        return path
    base, ext = os.path.splitext(path)
    i = 1
    while True:
        candidate = f"{base}-{i}{ext}"
        if not os.path.exists(candidate):
            return candidate
        i += 1

def move_and_rename(filepath: str, doc_type: str, output_folder: str, used_gpt: bool) -> str:
    """
    Mueve y renombra el archivo PDF según su tipo y si se usó GPT.
    Devuelve el nuevo nombre de archivo (no la ruta completa).
    """
    os.makedirs(output_folder, exist_ok=True)

    safe_type = _slugify(doc_type or "unknown")
    subfolder_path = os.path.join(output_folder, safe_type)
    os.makedirs(subfolder_path, exist_ok=True)

    filename = os.path.basename(filepath)
    suffix = "__ai__" if used_gpt else ""
    new_name = f"{safe_type}{suffix}__{filename}"
    new_path = os.path.join(subfolder_path, new_name)
    new_path = _unique_path(new_path)

    shutil.move(filepath, new_path)
    return os.path.basename(new_path)

def save_summary_csv(data: list, summary_path: str):
    """
    Saves a summary CSV with original and new filenames + classified type.
    """
    dirpath = os.path.dirname(summary_path)
    if dirpath and not os.path.exists(dirpath):
        os.makedirs(dirpath, exist_ok=True)

    try:
        df = pd.DataFrame(data)
        df.to_csv(summary_path, index=False, encoding="utf-8")
    except Exception as e:
        print(f"[Error saving summary] {e}")
