# BGIE™ Healthcare AI Chatbot

**A conversational healthcare AI application built with Python, Streamlit, LangChain and Google Gemini.**

Developed by **Omobuwa Blessed Adeoye**
Organisation: **Blessedera GlowTechies Innovative Enterprises™**

## Project Overview

BGIE™ Healthcare AI Chatbot is the fourth project in the Datheon Python + Generative AI & LangChain Internship.

It provides a conversational interface to the healthcare-focused multi-tool AI agent developed in Task 3.

The application combines generative AI, healthcare knowledge retrieval and mathematical calculations in one interactive chatbot.

## Features

* **Healthcare Information Management:** Answers questions about HIM and health informatics.
* **Healthcare Data Quality:** Explains data quality dimensions and healthcare data management.
* **Information Governance:** Provides information about confidentiality, privacy and information governance.
* **Clinical Coding:** Explains clinical coding concepts and healthcare documentation.
* **Mathematical Calculations:** Uses the integrated calculator tool.
* **Conversational Interface:** Maintains chat history during the session.
* **Quick Questions:** Provides suggested questions to help users get started.

## Technology Stack

* Python
* Streamlit
* LangChain
* Google Gemini
* python-dotenv

## Project Architecture

```
task_4_streamlit_chatbot/
│
├── .streamlit/
│
├── interface/
│   ├── __init__.py
│   └── chatbot.py
│
├── streamlit_app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── structure.txt
```

The `<span>interface/chatbot.py</span>` module connects the Streamlit application to the Task 3 healthcare multi-tool AI agent.

The existing agent provides access to the calculator and healthcare knowledge search tools.

## Installation

### 1. Clone the repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

### 2. Navigate to the Task 4 directory

```
cd Datheon_Generative_AI_Internship/task_4_streamlit_chatbot
```

### 3. Create and activate a virtual environment

```
python -m venv venv
```

Windows CMD:

```
venv\Scripts\activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `<span>.env</span>` file using `<span>.env.example</span>` as a template.

Add your Google Gemini API key:

```
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

 **Never commit your actual ** `<strong><span>.env</span></strong>`** file or API key to GitHub.**

### 6. Run the application

From the Task 4 directory:

```
streamlit run streamlit_app.py
```

Open the local URL displayed in your terminal.

## Important Integration Note

This project reuses the healthcare AI agent from:

`<span>task_3_multi_tool_ai_agent</span>`

Therefore, the complete internship repository must be available locally, including the Task 3 directory and its configured `<span>.env</span>` file.

For hosted deployment, configure the Gemini API key securely using the hosting provider's secrets or environment-variable settings.

## Example Questions

* What is Health Information Management?
* What are the six dimensions of healthcare data quality?
* Explain information governance in healthcare.
* What is the importance of clinical coding?
* Calculate 15% of 240000.

## Responsible AI

This application is intended for educational and informational purposes.

It does not replace professional medical advice, clinical judgement or authorised healthcare decision-making.

Do not submit identifiable patient information or confidential medical records.

## Internship

**Programme:** Python + Generative AI & LangChain Internship
**Organisation:** Datheon
**Batch:** 01
**Project:** Task 4 – Streamlit Chatbot Interface

## Developer

**Omobuwa Blessed Adeoye**
Blessedera GlowTechies Innovative Enterprises™

GitHub: [https://github.com/blessed1adeoye](https://github.com/blessed1adeoye)

LinkedIn: [https://www.linkedin.com/in/adeoyeomobuwa/](https://www.linkedin.com/in/adeoyeomobuwa/)
