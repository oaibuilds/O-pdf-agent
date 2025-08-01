import os
import openai
from openai.types.chat import ChatCompletion

# Load the API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

def classify_pdf(text: str) -> str:
    """
    Uses GPT to classify a document into: invoice, contract, cv, or unknown.
    """
    prompt = (
        "You are a smart document classifier.\n"
        "Based on the content below, classify the document as one of:\n"
        "- invoice\n"
        "- contract\n"
        "- cv\n"
        "- unknown\n\n"
        f"Text:\n{text[:1500]}\n\n"
        "Reply with one word only."
    )

    try:
        response: ChatCompletion = openai.chat.completions.create(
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
