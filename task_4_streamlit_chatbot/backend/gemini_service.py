
"""
BGIE™ Healthcare AI Chatbot
Gemini Service

Handles direct communication with Google Gemini SDK.
No LangChain dependency.
"""

from functools import lru_cache

from google import genai
from google.genai import types

from backend.config import GEMINI_API_KEY, GEMINI_MODEL


# ============================================================
# SYSTEM INSTRUCTION
# ============================================================

SYSTEM_INSTRUCTION = """
You are BGIE™ Healthcare AI Chatbot, an intelligent healthcare
information assistant developed by Blessedera GlowTechies
Innovative Enterprises™.

Your primary areas of assistance include:

1. Health Information Management (HIM).
2. Health Informatics.
3. Clinical coding and documentation concepts.
4. Healthcare data quality and governance.
5. Electronic Medical Records and health information systems.
6. Healthcare data analytics.
7. Healthcare administration and information management.
8. Mathematical calculations and general knowledge.

RESPONSE GUIDELINES:

- Provide clear, accurate, structured and helpful explanations.
- Use headings, bullet points and examples when appropriate.
- Explain technical healthcare concepts in accessible language.
- Show calculation steps when answering mathematical questions.
- Distinguish general educational information from clinical advice.
- Do not invent medical facts, references or statistics.
- Protect patient privacy and never request unnecessary identifiable
  patient information.
- Do not diagnose patients or prescribe treatments.
- Encourage consultation with qualified healthcare professionals
  for individual clinical decisions.

For questions outside healthcare, remain helpful and answer normally.

Always maintain a professional, respectful and informative tone.
"""


# ============================================================
# GEMINI CLIENT
# ============================================================

@lru_cache(maxsize=1)
def get_gemini_client():
    """
    Create and cache the Gemini API client.
    """

    if not GEMINI_API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY is not configured. "
            "Set it in the Task 4 .env file or deployment environment."
        )

    return genai.Client(api_key=GEMINI_API_KEY)


# ============================================================
# CONVERSATION HISTORY
# ============================================================

def prepare_conversation(history: list) -> list:
    """
    Convert frontend conversation history into Gemini contents.
    """

    conversation = []

    for message in history:

        role = message.get("role")
        content = message.get("content", "")

        if role not in {"user", "assistant"}:
            continue

        if not isinstance(content, str) or not content.strip():
            continue

        gemini_role = "model" if role == "assistant" else "user"

        conversation.append(
            types.Content(
                role=gemini_role,
                parts=[types.Part(text=content.strip())],
            )
        )

    return conversation


# ============================================================
# GENERATE AI RESPONSE
# ============================================================

def generate_response(
    message: str,
    history: list | None = None,
) -> str:
    """
    Generate a Gemini response using the supplied conversation.
    """

    if not isinstance(message, str) or not message.strip():
        raise ValueError("Please provide a valid message.")

    client = get_gemini_client()

    conversation = prepare_conversation(history or [])

    conversation.append(
        types.Content(
            role="user",
            parts=[types.Part(text=message.strip())],
        )
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=conversation,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.4,
            max_output_tokens=2048,
        ),
    )

    answer = response.text

    if not answer:
        raise RuntimeError(
            "Gemini returned an empty response. Please try again."
        )

    return answer.strip()
