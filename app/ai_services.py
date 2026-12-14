
import os
import json
import re

from dotenv import load_dotenv
from google import genai


# Load environment variables from the project root
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)


def generate_response(prompt):
    """Send a prompt to Gemini and return its text response."""

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text

    except Exception as error:
        raise RuntimeError(f"Gemini API request failed: {error}")


def answer_question(document_text, question, chat_history=None):
    """Answer questions using uploaded study materials."""

    history = ""

    if chat_history:
        history = "\n".join(
            f"{item['role']}: {item['content']}"
            for item in chat_history[-6:]
        )

    prompt = f"""
You are StudyMate AI, a helpful university study assistant.

Answer the student's question using the study material below.

Instructions:
- Prioritize the uploaded material.
- Explain concepts clearly and simply.
- If the answer is not in the material, say so.
- Do not invent information.
- Distinguish additional general knowledge from document content.

STUDY MATERIAL:
{document_text[:40000]}

PREVIOUS CONVERSATION:
{history}

STUDENT QUESTION:
{question}
"""

    return generate_response(prompt)


def summarize_notes(document_text):
    """Generate a structured study summary."""

    prompt = f"""
Summarize the following university study material.

Include:
1. Main topic
2. Important concepts
3. Key definitions
4. Important examples
5. Final revision points

Use clear headings and bullet points.
Do not invent facts.

STUDY MATERIAL:
{document_text[:40000]}
"""

    return generate_response(prompt)


def extract_json(result):
    """Extract JSON even if the AI wraps it in Markdown fences."""

    cleaned = result.strip()

    cleaned = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        cleaned,
        flags=re.IGNORECASE
    )

    return json.loads(cleaned)


def generate_quiz(document_text, number=5):
    """Generate multiple-choice questions."""

    prompt = f"""
Create exactly {number} multiple-choice questions
based on the study material.

Return ONLY valid JSON in this format:

{{
    "questions": [
        {{
            "question": "Question here",
            "options": [
                "Option A",
                "Option B",
                "Option C",
                "Option D"
            ],
            "answer": "Option A",
            "explanation": "Explanation here"
        }}
    ]
}}

Make sure the correct answer is one of the options.

STUDY MATERIAL:
{document_text[:40000]}
"""

    result = generate_response(prompt)

    try:
        return extract_json(result)

    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid quiz data. Please try again."
        )


def generate_flashcards(document_text, number=5):
    """Generate study flashcards."""

    prompt = f"""
Generate exactly {number} flashcards
based on the study material.

Return ONLY valid JSON in this format:

{{
    "flashcards": [
        {{
            "question": "What is ...?",
            "answer": "It is ..."
        }}
    ]
}}

STUDY MATERIAL:
{document_text[:40000]}
"""

    result = generate_response(prompt)

    try:
        return extract_json(result)

    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid flashcard data. Please try again."
        )
