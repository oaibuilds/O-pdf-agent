import fitz  # PyMuPDF
import pandas as pd
import os
import shutil

def extract_text_from_pdf(filepath: str) -> str:
    """
    Extracts and returns all text from a PDF file.
    """
    text = ""
    try:
        with fitz.open(filepath) as doc:
            for page in doc:
                text += page.get_text()
    except Exception as e:
        print(f"[Error extracting text] {filepath}: {e}")
    return text

def move_and_rename(filepath: str, doc_type: str, output_folder: str, used_gpt: bool) -> str:
    """
    Mueve y renombra el archivo PDF según su tipo y si se usó GPT.
    """
    os.makedirs(output_folder, exist_ok=True)
    subfolder_path = os.path.join(output_folder, doc_type)
    os.makedirs(subfolder_path, exist_ok=True)

    filename = os.path.basename(filepath)
    suffix = "__ai__" if used_gpt else ""
    new_name = f"{doc_type}{suffix}__{filename}"
    new_path = os.path.join(subfolder_path, new_name)

    shutil.move(filepath, new_path)
    return new_name

def save_summary_csv(data: list, summary_path: str):
    """
    Saves a summary CSV with original and new filenames + classified type.
    """
    if not os.path.exists(os.path.dirname(summary_path)):
        os.makedirs(os.path.dirname(summary_path))

    try:
        df = pd.DataFrame(data)
        df.to_csv(summary_path, index=False)
    except Exception as e:
        print(f"[Error saving summary] {e}")
