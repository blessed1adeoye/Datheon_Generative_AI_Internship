
"""
BGIE™ HIM Knowledge Assistant
Central Application Content Configuration

Website copy, navigation, developer profile, professional
experience, organisational affiliations, specialisations,
project information, technology stack and footer content
are managed centrally in this file.
"""

# ============================================================
# SITE CONFIGURATION
# ============================================================

SITE_CONFIG = {
    "name": "BGIE™ HIM Knowledge Assistant",
    "brand": "BGIE™",
    "tagline": (
        "Healthcare Knowledge. Intelligent Retrieval. "
        "Meaningful Information."
    ),
    "description": (
        "An AI-powered Healthcare Knowledge Assistant built "
        "with Python, Streamlit, Google Gemini, LangChain "
        "and ChromaDB."
    ),
    "developer": "Omobuwa Blessed Adeoye",
    "organisation": (
        "Blessedera GlowTechies Innovative Enterprises™"
    ),
    "year": 2026,
}


# ============================================================
# ORGANISATIONAL AFFILIATIONS
# ============================================================

ORGANISATIONS = [
    {
        "name": "Blessedera GlowTechies Innovative Enterprises™",
        "short_name": "BGIE™",
        "category": "Technology and Innovation",
        "role": "Developer and Technology Innovator",
        "description": (
            "A technology initiative through which I explore "
            "and develop software applications, data-driven "
            "solutions, healthcare technology and artificial "
            "intelligence-powered systems."
        ),
    },
    {
        "name": "University College Hospital (UCH)",
        "short_name": "UCH",
        "category": "Healthcare",
        "location": "Ibadan, Oyo State, Nigeria",
        "role": "Senior Health Information Management Officer",
        "start_date": "October 2, 2013",
        "description": (
            "My healthcare professional workplace, where my "
            "career in Health Information Management began on "
            "October 2, 2013. My professional responsibilities "
            "span healthcare information management, clinical "
            "documentation, clinical data management, information "
            "quality and Health Informatics."
        ),
    },
]


# ============================================================
# NAVIGATION
# ============================================================

NAVIGATION = [
    {"label": "Home", "icon": "house"},
    {"label": "Document Q&A", "icon": "chat-dots"},
    {"label": "Knowledge Base", "icon": "database"},
    {"label": "About Me", "icon": "person"},
    {"label": "About the Project", "icon": "info-circle"},
]


# ============================================================
# DEVELOPER PROFILE
# ============================================================

PROFILE = {
    "name": "Omobuwa Blessed Adeoye",

    "professional_title": (
        "Senior Health Information Management Officer "
        "| Clinical Data Analyst "
        "| Data Engineer "
        "| AI/LLM Engineer"
    ),

    "short_bio": (
        "A Senior Health Information Management Officer and "
        "Clinical Data Analyst combining healthcare knowledge, "
        "Health Informatics, clinical data management, "
        "clinical data quality, Data Engineering, Python "
        "Development and Artificial Intelligence to build "
        "practical, data-driven and intelligent solutions."
    ),

    "profile_image": "images/about-me.jpg",

    "location": "Ibadan, Oyo State, Nigeria",

    # Primary technology organisation
    "organisation": (
        "Blessedera GlowTechies Innovative Enterprises™"
    ),

    # Additional organisational affiliations
    "organisations": ORGANISATIONS,

    # Healthcare employer
    "employer": "University College Hospital (UCH), Ibadan",

    "role": "Developer and Technology Innovator",

    "linkedin": "https://www.linkedin.com/in/adeoyeomobuwa/",

    "github": "https://github.com/blessed1adeoye",

    "professional_summary": (
        "I am a Senior Health Information Management Officer "
        "and Clinical Data Analyst with professional experience "
        "dating back to October 2, 2013, at the University "
        "College Hospital (UCH), Ibadan, Nigeria. I currently "
        "serve in this capacity as a Senior Health Information "
        "Management Officer, effective January 1, 2025.\n\n"

        "My professional foundation is in Health Information "
        "Management, encompassing the management, organisation, "
        "coding and maintenance of healthcare information for "
        "effective healthcare delivery. My practice also "
        "incorporates Health Informatics through the application "
        "of information technology, healthcare information "
        "systems, clinical documentation, clinical data "
        "management, information quality assurance and effective "
        "health information flow to support healthcare services "
        "and informed decision-making.\n\n"

        "As a Clinical Data Analyst, my interests and technical "
        "focus include clinical data extraction, cleaning, "
        "validation, processing, analysis, reporting and "
        "visualisation. I am interested in transforming "
        "healthcare data into meaningful information that "
        "can support clinical services, healthcare operations "
        "and evidence-informed decisions.\n\n"

        "Beyond healthcare information management and clinical "
        "data analytics, I am developing and applying technical "
        "expertise across Data Engineering, Python Development, "
        "Machine Learning, Artificial Intelligence and LLM "
        "Engineering. My interests include building data "
        "pipelines, developing data-driven applications, "
        "and exploring Large Language Models, Retrieval-Augmented "
        "Generation (RAG), structured information extraction "
        "and AI agents.\n\n"

        "Through Blessedera GlowTechies Innovative Enterprises™ "
        "(BGIE™), my technology initiative, I explore and "
        "develop practical software applications, healthcare "
        "technology solutions, data-driven platforms and "
        "AI-powered systems.\n\n"

        "My broader professional goal is to bring healthcare "
        "knowledge, clinical data analytics, data technologies "
        "and artificial intelligence together to develop "
        "reliable, practical and impactful solutions for "
        "healthcare and other information-intensive environments."
    ),
}


# ============================================================
# PROFESSIONAL EXPERIENCE
# ============================================================

EXPERIENCE = [
    {
        "position": "Senior Health Information Management Officer",
        "organisation": "University College Hospital (UCH)",
        "location": "Ibadan, Oyo State, Nigeria",
        "start_date": "January 1, 2025",
        "description": (
            "Serving as a Senior Health Information Management "
            "Officer with responsibilities spanning Health "
            "Information Management and Health Informatics. "
            "This includes managing, organising, coding and "
            "maintaining healthcare information for effective "
            "healthcare delivery; clinical documentation and "
            "clinical data management; health information "
            "quality assurance; healthcare information systems; "
            "and the effective flow of health information to "
            "support clinical services and informed "
            "decision-making.\n\n"

            "My professional and technical interests also "
            "extend to Clinical Data Analytics, Data Engineering "
            "and LLM Engineering, including healthcare data "
            "processing, transformation, analytical reporting, "
            "intelligent automation and AI-enabled information "
            "systems."
        ),
    },
    {
        "position": "Health Information Management Professional",
        "organisation": "University College Hospital (UCH)",
        "location": "Ibadan, Oyo State, Nigeria",
        "start_date": "October 2, 2013",
        "end_date": "December 31, 2024",
        "description": (
            "Professional experience in managing, organising, "
            "coding and maintaining healthcare information "
            "for effective healthcare delivery. This experience "
            "includes health records administration, clinical "
            "coding, clinical documentation, pre- and "
            "post-clinical activities, healthcare data management, "
            "information quality and supporting the effective "
            "flow and use of healthcare information."
        ),
    },
]


# ============================================================
# PROFESSIONAL SPECIALISATIONS
# ============================================================

SPECIALISATIONS = [
    {
        "title": "Health Information Management",
        "icon": "hospital",
        "description": (
            "Managing, organising, coding and maintaining "
            "healthcare information for effective healthcare "
            "delivery, including health records administration, "
            "clinical coding, clinical documentation, "
            "clinical data management and information quality."
        ),
    },
    {
        "title": "Health Informatics",
        "icon": "activity",
        "description": (
            "Applying information technology, healthcare "
            "information systems and informatics principles "
            "to improve healthcare information management, "
            "clinical documentation, information flow and "
            "healthcare decision-making."
        ),
    },
    {
        "title": "Clinical Data Analytics",
        "icon": "bar-chart",
        "description": (
            "Clinical data extraction, cleaning, validation, "
            "processing, analysis, reporting and visualisation "
            "to generate meaningful insights, support clinical "
            "services and improve healthcare decision-making."
        ),
    },
    {
        "title": "Clinical Data Management",
        "icon": "clipboard-data",
        "description": (
            "Managing clinical data throughout its lifecycle, "
            "including data collection, organisation, validation, "
            "documentation, processing, integrity and quality "
            "assurance."
        ),
    },
    {
        "title": "Data Engineering",
        "icon": "database",
        "description": (
            "Designing and developing data pipelines, "
            "ETL and ELT workflows, data transformation, "
            "data integration, orchestration and data "
            "warehousing solutions."
        ),
    },
    {
        "title": "Python Development",
        "icon": "code-slash",
        "description": (
            "Building applications, APIs, automation tools, "
            "web platforms, dashboards and data-driven "
            "software solutions using Python and its ecosystem."
        ),
    },
    {
        "title": "Machine Learning and AI Engineering",
        "icon": "cpu",
        "description": (
            "Developing practical intelligent applications "
            "and exploring machine learning, generative AI, "
            "AI-powered workflows and intelligent automation."
        ),
    },
    {
        "title": "LLM Engineering",
        "icon": "robot",
        "description": (
            "Building applications powered by Large Language "
            "Models, including prompt engineering, structured "
            "information extraction, Retrieval-Augmented "
            "Generation (RAG), vector search, AI agents "
            "and LLM-based application development."
        ),
    },
]


# ============================================================
# PROFESSIONAL INTERESTS
# ============================================================

INTERESTS = [
    "Health Information Management",
    "Health Informatics",
    "Clinical Data Analytics",
    "Clinical Data Management",
    "Clinical Data Quality",
    "Data Engineering",
    "Python Development",
    "Machine Learning",
    "Artificial Intelligence",
    "Large Language Models",
    "Retrieval-Augmented Generation (RAG)",
    "Healthcare Information Systems",
    "Healthcare Technology",
    "Intelligent Automation",
    "AI-Enabled Healthcare Solutions",
]


# ============================================================
# ABOUT ME PAGE CONTENT
# ============================================================

ABOUT_PAGE = {
    "eyebrow": "THE PERSON BEHIND BGIE™",

    "heading": "About Me",

    "subheading": (
        "Healthcare knowledge, clinical data analytics, "
        "information management and intelligent technology "
        "working together."
    ),

    "profile": PROFILE,

    "section_headings": {
        "profile": "Professional Profile",
        "experience": "Professional Experience",
        "specialisations": "Professional Specialisations",
        "interests": "Professional Interests",
        "organisations": "Organisations and Affiliations",
    },

    "section_eyebrows": {
        "profile": "WHO I AM",
        "experience": "CAREER JOURNEY",
        "specialisations": "AREAS OF EXPERTISE",
        "interests": "CONTINUOUS LEARNING",
        "vision": "LOOKING AHEAD",
        "organisation": "MY ORGANISATIONS",
    },

    "section_descriptions": {
        "specialisations": (
            "The professional and technical areas that shape "
            "my work across healthcare information, clinical "
            "data, data technologies and artificial intelligence."
        ),
        "organisations": (
            "My professional healthcare workplace and "
            "technology initiative."
        ),
    },

    "experience": EXPERIENCE,

    "specialisations": SPECIALISATIONS,

    "interests": INTERESTS,

    "organisations": ORGANISATIONS,

    "vision_heading": "My Vision",

    "vision": (
        "To contribute to the development of reliable, "
        "intelligent and impactful technology solutions "
        "by bringing together Health Information Management, "
        "Health Informatics, Clinical Data Analytics, "
        "Clinical Data Management, Data Engineering, "
        "Python Development and Artificial Intelligence.\n\n"

        "I aim to apply these complementary areas of knowledge "
        "to improve how healthcare information and clinical "
        "data are managed, processed, analysed and transformed "
        "into meaningful insights and practical solutions."
    ),

    "organisation_heading": "My Organisations and Affiliations",

    "organisation_description": (
        "My professional journey and technology interests "
        "are represented through two distinct organisations.\n\n"

        "University College Hospital (UCH), Ibadan, is my "
        "healthcare workplace, where I began my professional "
        "career in Health Information Management on October "
        "2, 2013. My current designation is Senior Health "
        "Information Management Officer, effective January "
        "1, 2025.\n\n"

        "Blessedera GlowTechies Innovative Enterprises™ "
        "(BGIE™) is my technology initiative through which "
        "I explore and develop software applications, "
        "healthcare technology, data-driven solutions, "
        "Data Engineering applications and artificial "
        "intelligence-powered systems.\n\n"

        "Together, these professional and technology "
        "experiences reflect my interest in connecting "
        "healthcare knowledge, data technologies and "
        "intelligent software development."
    ),
}


# ============================================================
# HOME PAGE CONTENT
# ============================================================

HOME_PAGE = {
    "eyebrow": "PYTHON + GENERATIVE AI + LANGCHAIN",

    "heading": (
        "Healthcare Knowledge, "
        "Made Accessible Through AI."
    ),

    "subheading": (
        "An intelligent document question-answering assistant "
        "powered by Retrieval-Augmented Generation."
    ),

    "introduction": (
        "Explore healthcare and Health Information Management "
        "knowledge through natural-language questions. The "
        "assistant retrieves relevant information from its "
        "knowledge base and uses Google Gemini to generate "
        "context-grounded responses."
    ),

    "capabilities": [
        {
            "title": "Document Understanding",
            "description": (
                "Load and process supported PDF and text "
                "documents into a searchable knowledge base."
            ),
            "icon": "file-earmark-text",
        },
        {
            "title": "Intelligent Question Answering",
            "description": (
                "Ask natural-language questions and receive "
                "answers informed by retrieved document content."
            ),
            "icon": "chat-dots",
        },
        {
            "title": "Source References",
            "description": (
                "Inspect the source documents and retrieved "
                "chunks associated with generated answers."
            ),
            "icon": "search",
        },
    ],

    "workflow": [
        "Load healthcare documents",
        "Split documents into text chunks",
        "Generate embeddings",
        "Store embeddings in ChromaDB",
        "Retrieve relevant information",
        "Generate context-grounded answers with Gemini",
    ],
}


# ============================================================
# DOCUMENT Q&A PAGE CONTENT
# ============================================================

DOCUMENT_QA_PAGE = {
    "eyebrow": "RETRIEVAL-AUGMENTED GENERATION",

    "heading": "Document Q&A",

    "description": (
        "Ask questions about the healthcare documents "
        "available in the BGIE knowledge base."
    ),

    "input_placeholder": (
        "Ask a question about Health Information Management..."
    ),

    "suggested_questions": [
        "What is Health Information Management?",
        "Why is clinical data quality important?",
        "What are the responsibilities of a Health Information Management professional?",
        "What are common healthcare data quality challenges?",
    ],

    "sources_heading": "Source References",
}


# ============================================================
# KNOWLEDGE BASE PAGE CONTENT
# ============================================================

KNOWLEDGE_BASE_PAGE = {
    "eyebrow": "DOCUMENTS + EMBEDDINGS + VECTOR SEARCH",

    "heading": "Knowledge Base",

    "description": (
        "Explore the source documents and vector storage "
        "infrastructure powering the BGIE HIM Knowledge Assistant."
    ),

    "supported_formats": [
        "PDF",
        "TXT",
    ],

    "processing_steps": [
        {
            "number": "01",
            "title": "Document Loading",
            "description": "Read supported PDF and TXT files.",
        },
        {
            "number": "02",
            "title": "Text Splitting",
            "description": "Divide document content into smaller chunks.",
        },
        {
            "number": "03",
            "title": "Embedding Generation",
            "description": "Convert text chunks into vector embeddings.",
        },
        {
            "number": "04",
            "title": "Vector Storage",
            "description": "Persist embeddings in ChromaDB.",
        },
        {
            "number": "05",
            "title": "Semantic Retrieval",
            "description": "Find relevant chunks when a question is asked.",
        },
    ],

    "build_command": "python main.py",
}


# ============================================================
# ABOUT THE PROJECT PAGE CONTENT
# ============================================================

ABOUT_PROJECT_PAGE = {
    "eyebrow": "DATHEON INTERNSHIP — TASK 2",

    "heading": "About the Project",

    "subheading": (
        "BGIE™ HIM Knowledge Assistant: "
        "Document Q&A with Retrieval-Augmented Generation."
    ),

    "overview": (
        "This project demonstrates the development of a "
        "Retrieval-Augmented Generation application for "
        "healthcare and Health Information Management knowledge. "
        "It combines document processing, text splitting, "
        "embedding generation, vector storage, semantic retrieval "
        "and Large Language Model response generation."
    ),

    "objectives": [
        "Build a document-based question-answering system.",
        "Process and split source documents into manageable chunks.",
        "Generate embeddings for semantic search.",
        "Store and retrieve document vectors using ChromaDB.",
        "Integrate Google Gemini for context-grounded answers.",
        "Present retrieved source references alongside responses.",
    ],

    "architecture": [
        {
            "component": "Document Loader",
            "technology": "Python",
            "purpose": "Loads supported PDF and TXT documents.",
        },
        {
            "component": "Text Splitter",
            "technology": "LangChain",
            "purpose": "Splits documents into overlapping text chunks.",
        },
        {
            "component": "Embeddings",
            "technology": "Google Gemini",
            "purpose": "Creates vector representations of text.",
        },
        {
            "component": "Vector Database",
            "technology": "ChromaDB",
            "purpose": "Stores and retrieves document embeddings.",
        },
        {
            "component": "Retrieval and QA",
            "technology": "LangChain + Gemini",
            "purpose": "Retrieves context and generates answers.",
        },
        {
            "component": "User Interface",
            "technology": "Streamlit",
            "purpose": "Provides the interactive application.",
        },
    ],

    "limitations": [
        "Answers depend on the content available in the knowledge base.",
        "The application does not replace professional healthcare judgement.",
        "The quality of retrieval depends on document quality and relevance.",
        "The current document loader supports PDF and TXT files.",
    ],

    "internship": (
        "Datheon Python + Generative AI & LangChain Internship"
    ),

    "task": "Task 2: Document Q&A with RAG",
}


# ============================================================
# TECHNOLOGY STACK
# ============================================================

TECHNOLOGIES = [
    "Python",
    "Streamlit",
    "LangChain",
    "Google Gemini",
    "Google Generative AI Embeddings",
    "ChromaDB",
    "LangChain Chroma",
    "LangChain Text Splitters",
    "PyPDF",
    "Python-dotenv",
]


# ============================================================
# FOOTER CONTENT
# ============================================================

FOOTER = {
    "description": (
        "Healthcare knowledge. Intelligent retrieval. "
        "Meaningful information."
    ),

    "internship": (
        "Datheon Python + Generative AI & LangChain Internship"
    ),

    "task": "Task 2: Document Q&A with RAG",

    "developer": "Omobuwa Blessed Adeoye",

    "organisation": (
        "Blessedera GlowTechies Innovative Enterprises™"
    ),

    "organisations": ORGANISATIONS,

    "copyright": "All rights reserved.",

    "disclaimer": (
        "Educational and informational use only. "
        "Not a substitute for professional medical judgement."
    ),
}
