import os
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessage

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def classify_pdf(text: str) -> str:
    """
    Uses GPT to classify a document based on its content.
    Possible categories: invoice, contract, cv, unknown.
    """
    prompt = (
        "You are an intelligent document classifier.\n"
        "Based on the text provided, classify the document into one of the following categories:\n"
        "- invoice\n"
        "- contract\n"
        "- cv\n"
        "- unknown\n\n"
        f"Document text:\n{text[:1500]}\n\n"
        "Reply with one word only: the category."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=10
        )

        label = response.choices[0].message.content.strip().lower()

        if "invoice" in label:
            return "invoice"
        elif "contract" in label:
            return "contract"
        elif "cv" in label or "résumé" in label:
            return "cv"
        else:
            return "unknown"

    except Exception as e:
        print(f"[GPT Error] {e}")
        return "unknown"
