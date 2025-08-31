# O-Reader 📄🤖

**AI-powered document reader and classifier for intelligent file organization.**

O-Reader processes a folder of PDF documents, extracts their content, and classifies them into categories like **invoice**, **contract**, or **CV**, using a GPT-based backend.
It automatically renames, organizes, and generates a structured summary for further integration.

> ⚙️ Part of *The O Project*, a collection of vertical AI agents for real-world automation.

---

## 🧠 What it does

* ✅ Reads and parses all `.pdf` files in a target folder
* ✅ Uses `PyMuPDF` to extract textual content
* ✅ Classifies each document with GPT
* ✅ Automatically renames and organizes files into category folders
* ✅ Generates a `summary.csv` with classification results

---

## 🗂️ Project Structure

```
O-Reader/
├── sample_pdfs/            ← Input PDFs for testing
├── output/
│   ├── classified/         ← Renamed & organized PDFs
│   └── summary.csv         ← Classification results
├── o_reader/
│   ├── agents/             ← Classifier agent (GPT backend)
│   └── tools/              ← File I/O and utilities
├── .env                    ← Your OpenAI API key here
├── main.py                 ← Entry point
├── README.md
└── requirements.txt
```

---

## 🛠️ Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/oaibuilds/O-Reader.git
   cd O-Reader
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Create a `.env` file with your OpenAI key**

   ```
   OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
   ```

4. **Run O-Reader**

   ```bash
   python main.py
   ```

> By default, inputs are read from `sample_pdfs/` and outputs are written to `output/`. You can override paths with env vars: `INPUT_FOLDER`, `OUTPUT_FOLDER`, `SUMMARY_PATH`.

---

## 🤖 GPT Integration

O-Reader uses OpenAI models (defaults to `gpt-4o-mini`) for semantic classification.
If no key is provided or an error occurs, it returns the fallback label `"unknown"` and continues processing.

> Next steps: **field extraction** (invoices, CVs), **multi-document flows**, and a **/try** web demo.

---

## 📦 Requirements

* Python 3.10+
* PyMuPDF (`fitz`)
* pandas
* python-dotenv
* openai (`>=1.x`)

---

## 🧪 Demo usage (terminal)

```bash
$ python main.py
✅ invoice_2024_05.pdf → invoice__invoice_2024_05.pdf [invoice] (312 ms)
✅ contract_acme_signed.pdf → contract__contract_acme_signed.pdf [contract] (441 ms)
✅ resume_john_doe.pdf → cv__resume_john_doe.pdf [cv] (265 ms)
🎯 Done. PDFs classified, renamed, and summary generated.

$ tree output
output
├── classified
│   ├── contract
│   │   └── contract__contract_acme_signed.pdf
│   ├── cv
│   │   └── cv__resume_john_doe.pdf
│   └── invoice
│       └── invoice__invoice_2024_05.pdf
└── summary.csv
```

---

## 🧭 Roadmap

* [ ] Extend to `.docx`, `.txt`, `.eml`
* [ ] Add invoice & CV field extraction
* [ ] Integrate a unified CLI (`o reader classify`)
* [ ] Lightweight web demo (`/try` on [https://oaibuilds.com](https://oaibuilds.com))

---

## 📩 Contact

Built by **Oriol Martínez** — *The O Project*
Email → [oriol@oaibuilds.com](mailto:oriol@oaibuilds.com)
LinkedIn → [https://www.linkedin.com/in/oriolmartz](https://www.linkedin.com/in/oriolmartz)
More → [https://oaibuilds.com](https://oaibuilds.com)

---

### .gitignore (recommended)

```gitignore
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# Virtual environments
.venv/
env/
venv/

# Environment variables
.env

# Outputs (classified PDFs + summary CSV)
output/

# Logs and temp files
*.log
*.tmp
*.swp

# Jupyter
.ipynb_checkpoints/

# System files
.DS_Store
Thumbs.db
```

---

## ⚡ Quickstart (30 seconds)

```bash
# 1) Install deps
pip install -r requirements.txt

# 2) Put a couple of PDFs into sample_pdfs/

# 3) Provide your API key
printf "OPENAI_API_KEY=sk-your-key
" > .env

# 4) Run
python main.py
```

---

## ⚙️ Configuration

Set via `.env` or environment variables:

| Variable         | Default              | Description                            |
| ---------------- | -------------------- | -------------------------------------- |
| `INPUT_FOLDER`   | `sample_pdfs`        | Folder scanned for PDFs                |
| `OUTPUT_FOLDER`  | `output/classified`  | Destination root for organized PDFs    |
| `SUMMARY_PATH`   | `output/summary.csv` | CSV with classification results        |
| `OPENAI_API_KEY` | —                    | Your OpenAI API key                    |
| `OPENAI_MODEL`   | `gpt-4o-mini`        | Model for classification (overridable) |

> No key? It still runs; labels fall back to `"unknown"` and **no document text leaves your machine**.

---

## 📄 Output schema (`summary.csv`)

Columns produced today:

* `original_name` — filename found in `INPUT_FOLDER`
* `new_name` — final name after routing/rename
* `type` — predicted label: `invoice | contract | cv | unknown`
* `used_gpt` — `true/false` (heuristic today; will evolve to metadata)

> Future columns (backward compatible): `confidence`, `model`, `prompt_version`, `duration_ms`.

---

## 🧷 Try O‑Project

This repo is part of **The O Project**.

* **In‑browser demo** (coming soon): `/try` on oaibuilds.com
* **CLI sandbox** (devs): will be available as `o reader classify` from the unified CLI.

---

## 🔐 Privacy & Security

* With an API key set, **document text excerpts are sent to OpenAI** for classification.
* Without a key, **no data leaves your machine** (labels become `unknown`).
* Keep sensitive docs in a separate profile/folder; consider redacting before testing.

---

## 🗓️ Changelog

* **v0.3.0** — Rename to **O‑Reader**, streamlined structure, env‑based paths, improved README.
