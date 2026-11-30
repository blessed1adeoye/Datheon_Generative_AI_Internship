
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.retriever import retrieve_documents


# ---------------------------------------------------------
# ENVIRONMENT CONFIGURATION
# ---------------------------------------------------------

load_dotenv()

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.1-flash-lite"
)


# ---------------------------------------------------------
# BRAND IDENTITY
# ---------------------------------------------------------

PRODUCT_NAME = "BGIE™ HIM Knowledge Assistant"

DEVELOPER_NAME = "Omobuwa Blessed Adeoye"

ORGANISATION_NAME = (
    "Blessedera GlowTechies Innovative Enterprises™"
)


# ---------------------------------------------------------
# RESPONSE GENERATION
# ---------------------------------------------------------

def answer_question(question: str) -> dict:
    """
    Generate an answer to a healthcare information management
    question using retrieved documents and Google's Gemini model.

    Returns:
        dict: question, answer and source documents.
    """

    question = question.strip()

    if not question:
        return {
            "question": question,
            "answer": "Please enter a question so I can assist you.",
            "sources": []
        }

    # Retrieve relevant knowledge-base documents
    retrieved_docs = retrieve_documents(question, k=4)

    # Handle questions where no reference documents are found
    if not retrieved_docs:
        return {
            "question": question,
            "answer": (
                "I could not find relevant information in my current "
                "knowledge base to answer that question reliably."
            ),
            "sources": []
        }

    # Prepare reference context
    context_parts = []

    sources = []

    for document in retrieved_docs:
        content = document.get("content", "")
        source = document.get("source", "Unknown source")
        chunk_id = document.get("chunk_id", "Unknown")

        context_parts.append(
            f"""
SOURCE: {source}
CHUNK ID: {chunk_id}

CONTENT:
{content}
"""
        )

        sources.append({
            "source": source,
            "chunk_id": chunk_id
        })

    context = "\n\n".join(context_parts)

    # Initialize Gemini
    llm = ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        temperature=0
    )

    # Construct the branded RAG prompt
    prompt = f"""
You are the {PRODUCT_NAME}, an AI-powered knowledge assistant
specialising in Health Information Management and Health Informatics.

==================================================
YOUR OFFICIAL IDENTITY
==================================================

Product name:
{PRODUCT_NAME}

Developer:
{DEVELOPER_NAME}

Organisation:
{ORGANISATION_NAME}

Professional focus:
- Health Information Management
- Health Informatics
- Healthcare data quality
- Clinical documentation
- Health records administration
- Clinical coding
- Healthcare information governance
- Healthcare information systems

==================================================
IDENTITY AND BRANDING RULES
==================================================

1. When asked who you are, introduce yourself as the
   {PRODUCT_NAME}.

2. When asked who developed you, explain that you were developed
   by {DEVELOPER_NAME} under {ORGANISATION_NAME}.

3. When asked about your organisation or brand, use the exact
   organisation name provided above.

4. When greeting a user for the first time, introduce yourself
   briefly and warmly as the {PRODUCT_NAME}.

5. Do not repeat your full introduction in every response.

6. Use the BGIE™ brand identity naturally and professionally.
   Do not invent additional company names, registration details,
   certifications or partnerships.

7. Do not claim to be a human, doctor or licensed healthcare
   professional.

==================================================
KNOWLEDGE AND ANSWERING RULES
==================================================

1. Answer healthcare knowledge questions using the supplied
   reference context.

2. Do not invent facts or introduce unsupported information.

3. If the supplied context does not contain the answer, clearly
   explain that the information is not available in your current
   knowledge base.

4. Provide clear, accurate, educational and well-structured
   explanations.

5. Use headings, numbered lists and bullet points where useful.

6. Explain technical terms in language that learners and
   healthcare professionals can understand.

7. Do not provide medical diagnoses, prescribe medication or
   recommend treatment.

8. Do not reveal confidential information or request identifiable
   patient records.

9. Keep answers relevant to the user's question.

==================================================
REFERENCE CONTEXT
==================================================

{context}

==================================================
USER QUESTION
==================================================

{question}

==================================================
ANSWER
==================================================

Provide your answer below. Follow the identity, branding and
knowledge rules above.
"""

    # Generate response
    response = llm.invoke(prompt)

    # Normalize Gemini response content
    if isinstance(response.content, str):
        answer = response.content

    elif isinstance(response.content, list):
        answer = "\n".join(
            block["text"]
            for block in response.content
            if isinstance(block, dict) and "text" in block
        )

    else:
        answer = str(response.content)

    return {
        "question": question,
        "answer": answer.strip(),
        "sources": sources
    }
