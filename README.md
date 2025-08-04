# O-Scanner 📄🤖

**AI-powered document scanner and classifier for intelligent file organization.**

O-Scanner processes a folder of PDF documents, extracts their content, and classifies them into categories like **invoice**, **contract**, or **CV**, using a modular GPT-based backend.
Designed to grow into a multi-agent system with full LangChain compatibility.

> ⚙️ Built as part of *The O Project*, a collection of vertical AI agents for real-world automation.

---

## 🧠 What it does

* ✅ Reads and parses all `.pdf` files in a target folder
* ✅ Uses `PyMuPDF` to extract textual content
* ✅ Classifies each document (via GPT or fallback rules)
* ✅ Automatically renames and organizes files into category folders
* ✅ Generates a summary CSV log with classification results

---

## 🗂️ Project Structure

```
O-Scanner/
├── sample_pdfs/              ← Input PDFs for testing
├── output/
│   ├── classified/           ← Renamed & organized PDFs
│   └── summary.csv           ← Classification results
├── o_scanner/
│   ├── agents/               ← Modular agents (GPT classifier, OCR, etc.)
│   ├── chains/               ← Document processing flows
│   ├── core/                 ← Base interfaces and data models
│   └── tools/                ← I/O, logging, and utilities
├── .env                      ← Your OpenAI API key here
├── main.py                   ← Entry point (calls the document flow)
├── README.md
└── requirements.txt
```

---

## 🛠️ Setup

1. **Clone the repository**
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your OpenAI key:

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
```

4. Run the scanner:

```bash
python main.py
```

---

## 🤖 GPT Integration

O-Scanner uses `gpt-3.5-turbo` for semantic classification.
If the API key is missing or quota is exceeded, the system can fall back to a keyword-based rule engine (optional).

> Future releases will explore **function calling**, **RAG**, **vector search**, and **multi-agent orchestration** via LangChain or similar frameworks.

---

## 📦 Requirements

* Python 3.10+
* PyMuPDF (`fitz`)
* pandas
* python-dotenv
* openai (`v1.x`)

---

## 🚀 Why this project

This is part of a larger exploration into **vertical AI agents** — modular, specialized systems that automate tasks with real-world impact.

> Built for learning, testing, and deployment in real use cases.

---

## 📩 Contact

Built by [Oriol Martinez](mailto:oriol@oaibuilds.com)
Connect → [LinkedIn](https://www.linkedin.com/in/oriolmartz)
Explore more → [oaibuilds.com](https://oaibuilds.com)

---

## 🧭 Roadmap

* [ ] Add GPT function calling or RAG capabilities
* [ ] Integrate a CLI or lightweight web UI
* [ ] Extend to `.docx`, `.txt`, `.eml`
* [ ] Deploy as local microservice or multi-agent backend

---

*Built with intention. Every iteration brings it closer to impact.*
