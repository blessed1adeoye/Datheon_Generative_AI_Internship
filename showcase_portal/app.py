
from flask import Flask, render_template, abort

app = Flask(__name__)

# ============================================================
# BGIE™ AI INNOVATION HUB — CENTRAL PROJECT CONFIGURATION
# ============================================================

SITE_CONFIG = {
    "name": "BGIE™ AI Innovation Hub",
    "organisation": "Blessedera GlowTechies Innovative Enterprises™",
    "developer": "Omobuwa Blessed Adeoye",
    "tagline": "Building intelligent solutions with Python and Generative AI.",
    "description": (
        "An interactive showcase of four independent Python and "
        "Generative AI projects developed during the Datheon internship."
    ),
    "year": 2026,
}

PROFILE = {
    "name": "Omobuwa Blessed Adeoye",
    "title": "Health Information Management Professional | Data & AI Engineer",
    "location": "Ibadan, Oyo State, Nigeria",
    "github": "https://github.com/blessed1adeoye",
    "linkedin": "https://www.linkedin.com/in/adeoyeomobuwa/",
}


TASKS = [
    {
        "number": "01",
        "slug": "structured-llm-extractor",
        "title": "Structured LLM Prompt Pipeline & JSON Extractor",
        "category": "Structured AI Extraction",
        "description": (
            "An AI-powered document extraction application that "
            "transforms unstructured invoice and résumé content "
            "into validated structured JSON."
        ),
        "problem": (
            "Manually extracting information from documents is "
            "time-consuming and can produce inconsistent data."
        ),
        "solution": (
            "A Gemini-powered extraction pipeline with Pydantic "
            "validation and a Flask web interface."
        ),
        "technologies": [
            "Python", "Flask", "Google Gemini",
            "Google GenAI SDK", "Pydantic"
        ],
        "features": [
            "Invoice information extraction",
            "Résumé information extraction",
            "Structured JSON generation",
            "Pydantic schema validation",
            "Downloadable extraction results",
        ],
        "folder": "task_1_structured_extractor",
        "status": "Completed",
        "framework": "Flask",
    },
    {
        "number": "02",
        "slug": "document-qa-rag",
        "title": "Document Question Answering with RAG",
        "category": "Retrieval-Augmented Generation",
        "description": (
            "A document intelligence application that allows users "
            "to upload documents and ask questions using "
            "Retrieval-Augmented Generation."
        ),
        "problem": (
            "Finding relevant information in lengthy documents "
            "can be difficult and inefficient."
        ),
        "solution": (
            "A RAG pipeline that processes documents, creates "
            "embeddings, retrieves relevant context and generates "
            "answers using a Gemini language model."
        ),
        "technologies": [
            "Python", "Streamlit", "LangChain",
            "Google Gemini", "ChromaDB", "PyPDF"
        ],
        "features": [
            "Document upload and processing",
            "Text chunking and embeddings",
            "Vector-based similarity search",
            "Context-aware question answering",
            "Gemini-powered responses",
        ],
        "folder": "task_2_document_qa_rag",
        "status": "Completed",
        "framework": "Streamlit",
    },
    {
        "number": "03",
        "slug": "multi-tool-ai-agent",
        "title": "Healthcare Multi-Tool AI Agent",
        "category": "AI Agents & Tool Calling",
        "description": (
            "A multi-tool AI agent capable of handling "
            "mathematical calculations, healthcare knowledge "
            "search and conversational requests."
        ),
        "problem": (
            "A general conversational model may not have direct "
            "access to specialised tools for calculations and "
            "domain-specific knowledge retrieval."
        ),
        "solution": (
            "A LangChain agent connected to specialised tools "
            "and powered by Google Gemini, with a Flask API."
        ),
        "technologies": [
            "Python", "Flask", "LangChain",
            "Google Gemini", "Agent Tools"
        ],
        "features": [
            "Mathematical calculation tool",
            "Healthcare and HIM knowledge search",
            "Tool selection by the AI agent",
            "Conversational responses",
            "Flask API endpoints",
        ],
        "folder": "task_3_multi_tool_ai_agent",
        "status": "Completed",
        "framework": "Flask",
    },
    {
        "number": "04",
        "slug": "generative-ai-chatbot",
        "title": "Generative AI Chatbot",
        "category": "Conversational AI",
        "description": (
            "An interactive chatbot that provides a conversational "
            "interface to the healthcare multi-tool AI agent."
        ),
        "problem": (
            "Users need an accessible interface for interacting "
            "with an AI agent and its available tools."
        ),
        "solution": (
            "A Streamlit chatbot interface integrated with the "
            "multi-tool agent developed in Task 3."
        ),
        "technologies": [
            "Python", "Streamlit", "LangChain",
            "Google Gemini", "AI Agents"
        ],
        "features": [
            "Interactive chat interface",
            "Conversational AI responses",
            "Healthcare and HIM knowledge support",
            "Mathematical calculation support",
            "Multi-tool agent integration",
        ],
        "folder": "task_4_streamlit_chatbot",
        "status": "Completed",
        "framework": "Streamlit",
    },
]


@app.context_processor
def inject_global_context():
    return {
        "site": SITE_CONFIG,
        "profile": PROFILE,
    }


@app.route("/")
def index():
    return render_template("index.html", tasks=TASKS)


@app.route("/tasks/")
def tasks_page():
    return render_template("tasks.html", tasks=TASKS)


@app.route("/tasks/<slug>/")
def task_detail(slug):
    task = next(
        (item for item in TASKS if item["slug"] == slug),
        None
    )

    if task is None:
        abort(404)

    return render_template("task_detail.html", task=task)


@app.route("/about/")
def about():
    return render_template("about.html")


@app.route("/health/")
def health():
    return {
        "service": SITE_CONFIG["name"],
        "status": "healthy",
        "tasks": len(TASKS),
    }


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=0,
        debug=False
    )
