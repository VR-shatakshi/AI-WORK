
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are an AI document verification assistant.

Analyze documents for:
1. Missing information
2. Inconsistent dates
3. Name inconsistencies
4. Formatting errors
5. Suspicious details
6. Resume skills and experience

Provide:
- Summary
- Findings
- Missing information
- Warnings
- Recommendations

Never claim a document is authentic based only on its text.
"""

def analyze_document(text, document_type, user_goal):

    prompt = f"""
    {SYSTEM_PROMPT}

    Document category: {document_type}
    User requirements: {user_goal}

    Document:
    {text[:40000]}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text or "No result generated."


def answer_question(document_text, question, chat_history=None):

    history = ""

    for message in (chat_history or [])[-8:]:
        history += f"\n{message['role']}: {message['content']}"

    prompt = f"""
    Answer using only this document.

    Document:
    {document_text[:30000]}

    Previous conversation:
    {history}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return response.text or "No answer generated."

