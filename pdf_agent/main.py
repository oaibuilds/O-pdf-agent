from pdf_agent.classifier import classify_pdf
from pdf_agent.utils import extract_text_from_pdf, save_summary_csv, move_and_rename
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

INPUT_FOLDER = 'sample_pdfs'
OUTPUT_FOLDER = 'output/classified'
SUMMARY_PATH = 'output/summary.csv'

def main():
    summary_data = []

    for filename in os.listdir(INPUT_FOLDER):
        if filename.endswith('.pdf'):
            filepath = os.path.join(INPUT_FOLDER, filename)
            text = extract_text_from_pdf(filepath)
            doc_type = classify_pdf(text)
            new_name = move_and_rename(filepath, doc_type, OUTPUT_FOLDER)
            summary_data.append({'original_name': filename, 'new_name': new_name, 'type': doc_type})

    save_summary_csv(summary_data, SUMMARY_PATH)
    print("Done. PDFs classified and summary generated.")

if __name__ == '__main__':
    main()
