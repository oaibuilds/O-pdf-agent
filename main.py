from o_reader.agents.classifier_agent import classify_pdf
from o_reader.tools.file_utils import extract_text_from_pdf, save_summary_csv, move_and_rename
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Use env overrides if present; fallback to your current defaults
INPUT_FOLDER = os.getenv("INPUT_FOLDER", "sample_pdfs")
OUTPUT_FOLDER = os.getenv("OUTPUT_FOLDER", "output/classified")
SUMMARY_PATH = os.getenv("SUMMARY_PATH", "output/summary.csv")

def main():
    summary_data = []

    for filename in os.listdir(INPUT_FOLDER):
        if filename.lower().endswith(".pdf"):
            filepath = os.path.join(INPUT_FOLDER, filename)
            text = extract_text_from_pdf(filepath)
            doc_type = classify_pdf(text)
            # Keep your original heuristic for now
            used_gpt = doc_type != "unknown"
            new_name = move_and_rename(filepath, doc_type, OUTPUT_FOLDER, used_gpt)
            summary_data.append({
                "original_name": filename,
                "new_name": new_name,
                "type": doc_type,
                "used_gpt": used_gpt
            })

    save_summary_csv(summary_data, SUMMARY_PATH)
    print("✅ Done. PDFs classified, renamed, and summary generated.")

if __name__ == "__main__":
    main()
