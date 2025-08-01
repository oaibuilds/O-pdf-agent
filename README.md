# PDF Agent

Micro-agent to classify, rename and summarize PDFs based on their content.

## What it does

- Reads all PDFs from `sample_pdfs/`
- Extracts content and detects document type (e.g. factura, contrato...)
- Renames and moves each file to `output/classified/`
- Generates `output/summary.csv` with structured info

## Example

`invoice-january` → `invoice__invoice-january.pdf`

## Stack

- Python
- PyMuPDF (fitz)
- pandas

## Next steps

- Add GPT or classifier for smarter decisions
- Build Streamlit UI or API
