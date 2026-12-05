
from flask import Flask, render_template, abort

app = Flask(__name__)

# ============================================================
# BGIE™ AI INNOVATION HUB
# CENTRAL APPLICATION CONFIGURATION
# ============================================================

SITE_CONFIG = {
    "name": "BGIE™ AI Innovation Hub",
    "organisation": "Blessedera GlowTechies Innovative Enterprises™",
    "developer": "Omobuwa Blessed Adeoye",
    "tagline": (
        "Building intelligent solutions with Python, "
        "Generative AI and Healthcare Informatics."
    ),
    "description": (
        "An interactive showcase of four independent Python "
        "and Generative AI applications developed during the "
        "Datheon Generative AI Internship."
    ),
    "year": 2026,
    "github": (
        "https://github.com/"
        "blessed1adeoye/Datheon_Generative_AI_Internship"
    ),
    "github_username": "blessed1adeoye",
    "internship": "Datheon Generative AI Internship",
    "total_projects": 4,
}


# ============================================================
# DEVELOPER PROFILE
# ============================================================

PROFILE = {
    "name": "Omobuwa Blessed Adeoye",
    "title": (
        "Senior Health Information Management Officer | "
        "Clinical Data Analyst | Data & AI Engineer"
    ),
    "location": "Ibadan, Oyo State, Nigeria",
    "github": "https://github.com/blessed1adeoye",
    "linkedin": "https://www.linkedin.com/in/adeoyeomobuwa/",
    "specialisations": [
        "Health Information Management",
        "Health Informatics",
        "Clinical Data Analytics",
        "Data Engineering",
        "Machine Learning and AI Engineering",
        "Large Language Model Engineering",
    ],
}


# ============================================================
# PROJECT CONFIGURATION
# ============================================================
# Project descriptions, technologies, features and deployment
# links are managed centrally from this configuration.
#
# Individual applications remain independent deployments.
# The showcase portal only provides navigation to them.
# ============================================================

TASKS = [

    # ========================================================
    # TASK 1 — STRUCTURED AI EXTRACTION
    # ========================================================

    {
        "number": "01",
        "slug": "structured-llm-extractor",

        "title": "Structured AI Extraction Studio",

        "category": "Structured AI Extraction",

        "description": (
            "An AI-powered document extraction application "
            "that transforms unstructured invoice and résumé "
            "content into validated structured JSON."
        ),

        "problem": (
            "Manually extracting information from documents "
            "is time-consuming and can produce inconsistent "
            "or poorly structured data."
        ),

        "solution": (
            "A Google Gemini-powered extraction pipeline "
            "combined with Pydantic schema validation and "
            "a Flask web interface."
        ),

        "technologies": [
            "Python",
            "Flask",
            "Google Gemini",
            "Google GenAI SDK",
            "Pydantic",
        ],

        "features": [
            "Invoice information extraction",
            "Résumé information extraction",
            "Structured JSON generation",
            "Pydantic schema validation",
            "Downloadable extraction results",
        ],

        "folder": "task_1_structured_extractor",

        "repository_folder": (
            "https://github.com/blessed1adeoye/"
            "Datheon_Generative_AI_Internship/tree/main/"
            "task_1_structured_extractor"
        ),

        "demo_url": (
            "https://datheon-task-1-extractor.onrender.com"
        ),

        "status": "Completed",
        "framework": "Flask",
        "deployment": "Render",
        "icon": "bi-file-earmark-code",
        "color": "primary",
    },


    # ========================================================
    # TASK 2 — HIM KNOWLEDGE ASSISTANT
    # ========================================================

    {
        "number": "02",
        "slug": "document-qa-rag",

        "title": "BGIE™ HIM Knowledge Assistant",

        "category": "Retrieval-Augmented Generation",

        "description": (
            "A healthcare document intelligence application "
            "that enables users to retrieve relevant information "
            "and ask questions using Retrieval-Augmented Generation."
        ),

        "problem": (
            "Finding relevant information in lengthy healthcare "
            "documents and knowledge resources can be difficult "
            "and inefficient."
        ),

        "solution": (
            "A document-based RAG pipeline that processes "
            "knowledge sources, creates embeddings, retrieves "
            "relevant context and generates context-aware "
            "responses using Google Gemini."
        ),

        "technologies": [
            "Python",
            "Streamlit",
            "LangChain",
            "Google Gemini",
            "ChromaDB",
            "Vector Embeddings",
        ],

        "features": [
            "Healthcare document processing",
            "Text chunking and embeddings",
            "Vector-based similarity search",
            "Context-aware question answering",
            "Gemini-powered responses",
            "Healthcare and HIM knowledge assistance",
        ],

        "folder": "task_2_document_qa_rag",

        "repository_folder": (
            "https://github.com/blessed1adeoye/"
            "Datheon_Generative_AI_Internship/tree/main/"
            "task_2_document_qa_rag"
        ),

        "demo_url": (
            "https://bgie-him-knowledge-assistant.streamlit.app/"
        ),

        "status": "Completed",
        "framework": "Streamlit",
        "deployment": "Streamlit Community Cloud",
        "icon": "bi-journal-medical",
        "color": "success",
    },


    # ========================================================
    # TASK 3 — HEALTHCARE MULTI-TOOL AI AGENT
    # ========================================================

    {
        "number": "03",
        "slug": "multi-tool-ai-agent",

        "title": "BGIE™ Healthcare Multi-Tool AI Agent",

        "category": "AI Agents and Tool Calling",

        "description": (
            "A healthcare-focused multi-tool AI agent capable "
            "of performing mathematical calculations, searching "
            "healthcare knowledge and handling conversational "
            "requests."
        ),

        "problem": (
            "A general conversational model may not have direct "
            "access to specialised tools for calculations and "
            "domain-specific healthcare knowledge retrieval."
        ),

        "solution": (
            "A LangChain-powered agent integrated with "
            "Google Gemini and specialised tools, exposed "
            "through a Flask web application."
        ),

        "technologies": [
            "Python",
            "Flask",
            "LangChain",
            "Google Gemini",
            "AI Agents",
            "Tool Calling",
        ],

        "features": [
            "Mathematical calculation tool",
            "Healthcare and HIM knowledge search",
            "AI-driven tool selection",
            "Conversational AI responses",
            "Flask API endpoints",
        ],

        "folder": "task_3_multi_tool_ai_agent",

        "repository_folder": (
            "https://github.com/blessed1adeoye/"
            "Datheon_Generative_AI_Internship/tree/main/"
            "task_3_multi_tool_ai_agent"
        ),

        "demo_url": (
            "https://datheon-task-3-multi-tool-ai-agent.onrender.com"
        ),

        "status": "Completed",
        "framework": "Flask",
        "deployment": "Render",
        "icon": "bi-robot",
        "color": "warning",
    },


    # ========================================================
    # TASK 4 — HEALTHCARE AI CHATBOT
    # ========================================================

    {
        "number": "04",
        "slug": "generative-ai-chatbot",

        "title": "BGIE™ Healthcare AI Chatbot",

        "category": "Healthcare Conversational AI",

        "description": (
            "An interactive healthcare AI chatbot providing "
            "assistance with Health Information Management, "
            "healthcare knowledge, data quality, information "
            "governance and mathematical calculations."
        ),

        "problem": (
            "Users need an accessible conversational interface "
            "for interacting with a healthcare-focused AI "
            "assistant, while maintaining a persistent record "
            "of submitted questions and AI responses."
        ),

        "solution": (
            "A Streamlit chatbot integrated with an independent "
            "FastAPI backend, Google Gemini and Neon PostgreSQL "
            "for centralised conversation persistence."
        ),

        "technologies": [
            "Python",
            "Streamlit",
            "FastAPI",
            "Google Gemini",
            "Neon PostgreSQL",
            "REST API",
            "SQL",
        ],

        "features": [
            "Interactive healthcare AI chatbot",
            "Healthcare and HIM knowledge assistance",
            "Clinical data quality discussions",
            "Information governance assistance",
            "Mathematical calculations",
            "Independent FastAPI backend",
            "Persistent Neon PostgreSQL archive",
            "Conversation source and date filtering",
            "Excel conversation archive export",
        ],

        "folder": "task_4_streamlit_chatbot",

        "repository_folder": (
            "https://github.com/blessed1adeoye/"
            "Datheon_Generative_AI_Internship/tree/main/"
            "task_4_streamlit_chatbot"
        ),

        "demo_url": (
            "https://obadatheongenerativeaiinternship.streamlit.app/"
        ),

        "backend_url": (
            "https://datheon-task-4-healthcare-ai-backend.onrender.com"
        ),

        "status": "Completed",
        "framework": "Streamlit + FastAPI",
        "deployment": "Streamlit Community Cloud + Render",
        "icon": "bi-chat-square-text",
        "color": "info",
    },

]


# ============================================================
# GLOBAL TEMPLATE CONTEXT
# ============================================================

@app.context_processor
def inject_global_context():

    return {
        "site": SITE_CONFIG,
        "profile": PROFILE,
        "tasks": TASKS,
    }


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def index():

    return render_template(
        "index.html",
        tasks=TASKS,
    )


# ============================================================
# ALL PROJECTS
# ============================================================

@app.route("/tasks/")
def tasks_page():

    return render_template(
        "tasks.html",
        tasks=TASKS,
    )


# ============================================================
# INDIVIDUAL PROJECT DETAILS
# ============================================================

@app.route("/tasks/<slug>/")
def task_detail(slug):

    task = next(
        (
            item
            for item in TASKS
            if item["slug"] == slug
        ),
        None,
    )

    if task is None:
        abort(404)

    return render_template(
        "task_detail.html",
        task=task,
    )


# ============================================================
# ABOUT THE DEVELOPER
# ============================================================

@app.route("/about/")
def about():

    return render_template(
        "about.html",
    )


# ============================================================
# APPLICATION HEALTH CHECK
# ============================================================

@app.route("/health/")
def health():

    return {
        "service": SITE_CONFIG["name"],
        "organisation": SITE_CONFIG["organisation"],
        "status": "healthy",
        "tasks": len(TASKS),
        "year": SITE_CONFIG["year"],
    }


# ============================================================
# CUSTOM 404 PAGE
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "404.html"
    ), 404


# ============================================================
# LOCAL DEVELOPMENT
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=0,
        debug=False,
    )
