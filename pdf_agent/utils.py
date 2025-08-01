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

def move_and_rename(filepath: str, doc_type: str, output_folder: str) -> str:
    """
    Moves the file to the output folder and renames it based on its classification.
    Returns the new filename.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = os.path.basename(filepath)
    new_filename = f"{doc_type}__{filename}"
    new_path = os.path.join(output_folder, new_filename)
    try:
        shutil.copy(filepath, new_path)
    except Exception as e:
        print(f"[Error moving file] {filepath}: {e}")
    return new_filename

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
