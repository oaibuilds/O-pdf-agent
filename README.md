# PDF-Agent 🔍🤖

**AI-powered file classifier for intelligent document organization.**

This lightweight agent scans a folder of PDF documents, extracts their text, and classifies them into categories like **invoice**, **contract**, or **CV**, using a modular GPT-based backend.

> 🚧 Project under active development — designed as a hands-on exploration of vertical AI agents for real-world automation.

---

## 🧠 What it does

- ✅ Reads and parses all `.pdf` files in a specified folder
- ✅ Uses `PyMuPDF` to extract textual content
- ✅ Classifies each document (via GPT or fallback rules)
- ✅ Automatically renames and organizes files into subfolders
- ✅ Generates a summary CSV with classifications and new filenames

---

## 🗂️ Folder Structure

```
pdf-agent/
├── sample_pdfs/              ← Place your test PDFs here
├── output/
│   ├── classified/           ← Classified and renamed PDFs
│   └── summary.csv           ← Classification log
├── pdf_agent/
│   ├── __init__.py
│   ├── main.py               ← Orchestration logic
│   ├── utils.py              ← PDF parsing, I/O helpers
│   └── classifier.py         ← GPT-based classification logic
├── .env                      ← Your OpenAI API key here
├── README.md
└── requirements.txt
```

---

## 🛠️ Setup

1. **Clone repo**
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your OpenAI key:

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
```

4. Run the agent:

```bash
python -m pdf_agent.main
```

---

## 🤖 GPT Integration

This project uses `gpt-3.5-turbo` for document classification. If the API key is missing or quota is exceeded, it gracefully falls back to a keyword-based rule engine.

> Future versions will explore **fine-tuning**, **vector search**, and **agentic workflows**.

---

## 📦 Requirements

- Python 3.10+
- PyMuPDF (`fitz`)
- pandas
- python-dotenv
- openai (v1.x)

---

## 🚀 Why this project

This is part of a larger exploration into **vertical AI agents** — domain-specific systems that automate tasks with real business impact.

---

## 📩 Contact

Built by [Oriol Martínez](mailto:oriol@oaibuilds.com)  
Let’s connect or collaborate → [LinkedIn](https://www.linkedin.com/in/oriolmartz)

---

## 🧭 Next steps

- [ ] Add GPT function calling or RAG capabilities
- [ ] Integrate a simple UI or CLI
- [ ] Expand to other file types (.docx, .txt, etc.)
- [ ] Deploy as a microservice or desktop agent

---

*Built with purpose. Every iteration brings it closer to impact.*