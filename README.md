# O-Reader 📄🤖

**Machine Learning & AI-driven document reader, classifier, and organizer.**

O-Reader ingests a folder of PDFs, extracts text with **ML-based parsing**, and applies **AI classification** (OpenAI GPT + future local models).
It automatically renames, organizes, and produces a structured CSV for downstream workflows and automation.

> ⚙️ Part of *The O Project* — a collection of vertical AI + ML agents for real-world automation.

---

## 🧠 What it does

* ✅ Reads and parses `.pdf` files using `PyMuPDF`
* ✅ Classifies documents with an **AI/ML backend** (GPT today, extendable to custom models)
* ✅ Automatically renames and organizes into category folders
* ✅ Generates a `summary.csv` with classification metadata
* ✅ Designed to scale into **field extraction** and **multi-document ML pipelines**

---

## 🗂️ Project Structure

```
O-Reader/
├── sample_pdfs/            ← Input PDFs for testing
├── output/
│   ├── classified/         ← Renamed & organized PDFs
│   └── summary.csv         ← Classification results
├── o_reader/
│   ├── agents/             ← AI/ML classifier agent
│   └── tools/              ← File I/O and utilities
├── .env                    ← API keys and config
├── main.py                 ← Entry point
└── requirements.txt
```

---

## 🛠️ Setup

```bash
# 1. Clone
git clone https://github.com/oaibuilds/O-Reader.git
cd O-Reader

# 2. Install deps
pip install -r requirements.txt

# 3. Add your API key
echo "OPENAI_API_KEY=sk-xxxx" > .env

# 4. Run
python main.py
```

Inputs default to `sample_pdfs/`, outputs to `output/`.
Override via env vars: `INPUT_FOLDER`, `OUTPUT_FOLDER`, `SUMMARY_PATH`.

---

## 🤖 AI & ML Integration

O-Reader integrates:

* **LLM-based semantic classification** (default: `gpt-4o-mini`)
* Planned: **lightweight ML models** for local/offline classification
* Roadmap: hybrid pipelines → GPT for reasoning, ML for field extraction

Fallback mode: no key = `"unknown"` labels, everything stays local.

---

## 📦 Requirements

* Python 3.10+
* PyMuPDF (`fitz`)
* pandas
* python-dotenv
* openai (`>=1.x`)

---

## 🧪 Example Run

```bash
$ python main.py
✅ invoice_2024_05.pdf → invoice__invoice_2024_05.pdf [invoice]
✅ contract_acme_signed.pdf → contract__contract_acme_signed.pdf [contract]
✅ resume_john_doe.pdf → cv__resume_john_doe.pdf [cv]
🎯 Done. PDFs classified, renamed, and summary generated.
```

---

## 🧭 Roadmap

* [ ] Extend support: `.docx`, `.txt`, `.eml`
* [ ] ML-powered invoice & CV field extraction
* [ ] Unified CLI (`o reader classify`)
* [ ] Lightweight **web demo** (`/try` on [oaibuilds.com](https://oaibuilds.com))

---

## 📩 Contact

Built by **Oriol Martínez** — *The O Project*
📧 [oriol@oaibuilds.com](mailto:oriol@oaibuilds.com)
🔗 [LinkedIn](https://www.linkedin.com/in/oriolmartz)
🌐 [oaibuilds.com](https://oaibuilds.com)

---

## 🔐 Privacy & Security

* With an API key: text is sent to OpenAI for classification.
* Without a key: everything stays local, labels fall back to `"unknown"`.
* Future ML modes: **offline classification** with no external calls.

---

## 🗓️ Changelog

* **v0.3.0** — ML/AI positioning
