
"""
BGIE™ Structured AI Extraction Studio
Backend-managed website content.

All website copy, navigation labels, profile details,
page sections, technology information and footer content
are managed centrally in this file.
"""

# ============================================================
# SITE CONFIGURATION
# ============================================================

SITE_CONFIG = {
    "name": "BGIE™ Structured AI Extraction Studio",
    "brand": "BGIE™",
    "tagline": (
        "Intelligent Document Extraction. "
        "Structured Information. Smarter Workflows."
    ),
    "description": (
        "An AI-powered document information extraction "
        "application built with Python, Flask, Google Gemini "
        "and Pydantic. Developed by Blessedera GlowTechies "
        "Innovative Enterprises™."
    ),
    "developer": "Omobuwa Blessed Adeoye",
    "organisation": (
        "Blessedera GlowTechies Innovative Enterprises™"
    ),
    "year": 2026,
}


# ============================================================
# NAVIGATION
# ============================================================

NAVIGATION = [
    {
        "label": "Home",
        "endpoint": "index",
    },
    {
        "label": "About Me",
        "endpoint": "about",
    },
    {
        "label": "Extractor",
        "endpoint": "extractor_page",
    },
]


# ============================================================
# DEVELOPER PROFILE
# ============================================================

PROFILE = {
    "name": "Omobuwa Blessed Adeoye",

    "professional_title": (
        "Health Information Management Professional "
        "| Clinical Data Analyst | Data & AI Engineer"
    ),

    "short_bio": (
        "A Health Information Management professional "
        "combining healthcare knowledge, Health Informatics, "
        "Health Data Analytics, Data Engineering, Python "
        "Development and Artificial Intelligence to build "
        "practical, data-driven and intelligent solutions."
    ),

    "profile_image": "images/about-me.jpg",

    "location": "Ibadan, Oyo State, Nigeria",

    "organisation": (
        "Blessedera GlowTechies Innovative Enterprises™"
    ),

    "role": "Developer and Technology Innovator",

    "professional_summary": (
        "I am a healthcare information management professional "
        "with professional experience dating back to October "
        "2, 2013, at the University College Hospital (UCH), "
        "Ibadan, Nigeria. My professional foundation is in "
        "Health Information Management, encompassing the "
        "management, organisation, coding and maintenance "
        "of healthcare information for effective healthcare "
        "delivery.\n\n"

        "My work also incorporates Health Informatics through "
        "the application of information technology, healthcare "
        "information systems, clinical documentation, clinical "
        "data management, information quality assurance and "
        "effective health information flow to support healthcare "
        "services and informed decision-making.\n\n"

        "Beyond my healthcare information management foundation, "
        "I am developing and applying technical expertise across "
        "Health Data Analytics, Data Engineering, Python "
        "Development, Machine Learning, Artificial Intelligence "
        "and LLM Engineering. My interests include building "
        "data pipelines, transforming healthcare data into "
        "meaningful insights, developing intelligent applications, "
        "and exploring Large Language Models, Retrieval-Augmented "
        "Generation (RAG), structured information extraction "
        "and AI agents.\n\n"

        "My broader professional goal is to bring healthcare "
        "knowledge, data technologies and artificial intelligence "
        "together to develop reliable, practical and impactful "
        "solutions for healthcare and other information-intensive "
        "environments."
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

            "The professional responsibilities and technical "
            "development associated with this work also extend "
            "to Health Data Analytics, Data Engineering and "
            "emerging LLM Engineering approaches. These areas "
            "support interests in healthcare data processing, "
            "data transformation, analytical reporting, "
            "intelligent automation, AI-enabled information "
            "systems and the development of practical "
            "healthcare technology solutions."
        ),
    },
    {
        "position": "Health Information Management Professional",
        "organisation": "University College Hospital (UCH)",
        "location": "Ibadan, Oyo State, Nigeria",
        "start_date": "October 2, 2013",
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
        "description": (
            "Applying information technology, healthcare "
            "information systems and informatics principles "
            "to improve healthcare information management, "
            "clinical documentation, information flow and "
            "healthcare decision-making."
        ),
    },
    {
        "title": "Health Data Analytics",
        "description": (
            "Healthcare data processing, cleaning, analysis, "
            "reporting, visualisation and the generation "
            "of meaningful insights to support data-informed "
            "healthcare decisions."
        ),
    },
    {
        "title": "Data Engineering",
        "description": (
            "Designing and developing data pipelines, "
            "ETL and ELT workflows, data transformation, "
            "data integration, orchestration and data "
            "warehousing solutions."
        ),
    },
    {
        "title": "Python Development",
        "description": (
            "Building applications, APIs, automation tools, "
            "web platforms, dashboards and data-driven "
            "software solutions using Python and its ecosystem."
        ),
    },
    {
        "title": "Machine Learning and AI Engineering",
        "description": (
            "Developing practical intelligent applications "
            "and exploring machine learning, generative AI, "
            "AI-powered workflows and intelligent automation."
        ),
    },
    {
        "title": "LLM Engineering",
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
    "Health Data Analytics",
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
# ABOUT PAGE CONTENT
# ============================================================

ABOUT_PAGE = {
    "eyebrow": "THE PERSON BEHIND BGIE™",

    "heading": "About Me",

    "subheading": (
        "Healthcare knowledge, information management, "
        "data engineering and intelligent technology "
        "working together."
    ),

    "profile": PROFILE,

    "section_headings": {
        "profile": "Professional Profile",
        "experience": "Professional Experience",
        "specialisations": "Professional Specialisations",
        "interests": "Professional Interests",
    },

    "section_eyebrows": {
        "profile": "WHO I AM",
        "experience": "CAREER JOURNEY",
        "specialisations": "AREAS OF EXPERTISE",
        "interests": "CONTINUOUS LEARNING",
        "vision": "LOOKING AHEAD",
        "organisation": "MY TECHNOLOGY INITIATIVE",
    },

    "section_descriptions": {
        "specialisations": (
            "The professional and technical areas that shape "
            "my work across healthcare information, data "
            "technologies and artificial intelligence."
        ),
    },

    "experience": EXPERIENCE,

    "specialisations": SPECIALISATIONS,

    "interests": INTERESTS,

    "vision_heading": "My Vision",

    "vision": (
        "To contribute to the development of reliable, "
        "intelligent and impactful technology solutions "
        "by bringing together Health Information Management, "
        "Health Informatics, Health Data Analytics, "
        "Data Engineering, Python Development and "
        "Artificial Intelligence.\n\n"

        "I aim to apply these complementary areas of knowledge "
        "to improve how information is managed, processed, "
        "analysed and transformed into meaningful insights "
        "and practical solutions."
    ),

    "organisation_heading": "Building with BGIE™",

    "organisation_description": (
        "Through Blessedera GlowTechies Innovative Enterprises™ "
        "(BGIE™), I explore and develop technology solutions "
        "that combine software development, data engineering, "
        "analytics and artificial intelligence.\n\n"

        "My development interests include healthcare technology, "
        "data-driven applications, intelligent automation, "
        "generative AI systems and practical software solutions "
        "designed to address real-world information challenges."
    ),
}


# ============================================================
# HOME PAGE CONTENT
# ============================================================

HOME_PAGE = {
    "eyebrow": "PYTHON + GENERATIVE AI",

    "heading": (
        "Turn Unstructured Documents "
        "into Structured Intelligence."
    ),

    "subheading": (
        "An intelligent document extraction studio powered "
        "by Google Gemini and Pydantic."
    ),

    "introduction": (
        "Extract meaningful information from invoices and "
        "résumés, validate the results against structured "
        "schemas and generate machine-readable JSON."
    ),

    "capabilities": [
        {
            "title": "Invoice Extraction",
            "description": (
                "Identify invoice numbers, dates, vendors, "
                "customers, line items, taxes and totals."
            ),
        },
        {
            "title": "Résumé Extraction",
            "description": (
                "Extract contact information, professional "
                "summaries, skills, education and work experience."
            ),
        },
        {
            "title": "Structured JSON",
            "description": (
                "Generate structured information validated "
                "against Pydantic data models."
            ),
        },
    ],

    "workflow": [
        "Provide document text",
        "Process with Google Gemini",
        "Validate with Pydantic",
        "Generate structured JSON",
    ],
}


# ============================================================
# EXTRACTOR PAGE CONTENT
# ============================================================

EXTRACTOR_PAGE = {
    "eyebrow": "BGIE™ AI EXTRACTION STUDIO",

    "heading": "Document Extractor",

    "description": (
        "Transform unstructured document text into "
        "validated, structured information using Google Gemini."
    ),

    "supported_documents": [
        {
            "value": "invoice",
            "label": "Invoice",
        },
        {
            "value": "resume",
            "label": "Résumé",
        },
    ],

    "input_heading": "Document Input",

    "input_description": (
        "Choose a document type and provide its text."
    ),

    "results_heading": "Extraction Results",

    "results_description": (
        "Validated information will appear here."
    ),

    "privacy_notice": (
        "Only submit documents you are authorised to process. "
        "Avoid submitting sensitive personal or financial "
        "information in public demonstrations."
    ),

    "workflow": [
        {
            "number": "01",
            "title": "Input",
            "description": "Document text",
        },
        {
            "number": "02",
            "title": "Gemini",
            "description": "AI extraction",
        },
        {
            "number": "03",
            "title": "Pydantic",
            "description": "Schema validation",
        },
        {
            "number": "04",
            "title": "JSON",
            "description": "Structured output",
        },
    ],
}


# ============================================================
# TECHNOLOGY STACK
# ============================================================

TECHNOLOGIES = [
    "Python",
    "Flask",
    "Google Gemini",
    "Google GenAI SDK",
    "Pydantic",
    "HTML5",
    "CSS3",
    "Bootstrap 5",
    "JavaScript",
]


# ============================================================
# FOOTER CONTENT
# ============================================================

FOOTER = {
    "description": (
        "Intelligent document extraction. "
        "Structured information. Smarter workflows."
    ),

    "internship": (
        "Datheon Python + Generative AI & LangChain Internship"
    ),

    "task": (
        "Task 1: Structured LLM Prompt Pipeline & JSON Extractor"
    ),

    "copyright": "All rights reserved.",
}
