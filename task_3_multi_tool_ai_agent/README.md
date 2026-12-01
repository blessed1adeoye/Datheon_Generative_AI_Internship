# BGIE™ Healthcare Multi-Tool AI Agent

**A Generative AI agent for Health Information Management (HIM), healthcare knowledge retrieval, and mathematical calculations.**

Developed by **Omobuwa Blessed Adeoye**
Organisation: **Blessedera GlowTechies Innovative Enterprises™**

---

## Project Overview

The BGIE™ Healthcare Multi-Tool AI Agent is a Python-based Generative AI application built with LangChain and Google Gemini.

It demonstrates how an AI agent can understand a user's request, select an appropriate tool, retrieve information from a local healthcare knowledge base, perform mathematical calculations, and provide conversational responses.

The project focuses on practical applications of Generative AI in Health Information Management and healthcare information support.

## Key Features

* **AI-powered conversations:** Responds to general questions using Google Gemini.
* **Mathematical calculations:** Performs arithmetic operations through a dedicated calculator tool.
* **Healthcare knowledge search:** Retrieves relevant information from a locally maintained healthcare knowledge base.
* **Tool integration:** Connects Python functions to a LangChain agent.
* **HIM-focused knowledge:** Covers healthcare data quality, clinical coding, information governance, electronic health records, and confidentiality.
* **Responsible AI safeguards:** Designed for educational and informational support, not clinical diagnosis or treatment.

## Technology Stack

* Python 3.12
* LangChain
* Google Gemini
* langchain-google-genai
* python-dotenv

## Project Structure

```
task_3_multi_tool_ai_agent/
│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   └── prompts.py
│
├── knowledge_base/
│   └── healthcare_knowledge.txt
│
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   └── knowledge_search.py
│
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Agent Architecture

The application follows a simple tool-using agent architecture:

1. The user submits a question through the command-line interface.
2. LangChain passes the request to the Google Gemini model.
3. The agent determines whether a registered tool is appropriate.
4. The calculator performs mathematical operations, or the healthcare knowledge search retrieves relevant local information.
5. The agent generates a response for the user.

### Available Tools

| Tool                                         | Purpose                                                                    |
| -------------------------------------------- | -------------------------------------------------------------------------- |
| `<span>calculator</span>`                  | Performs mathematical calculations using a safe arithmetic evaluator.      |
| `<span>healthcare_knowledge_search</span>` | Searches the local healthcare knowledge base for relevant HIM information. |

## Healthcare Knowledge Base

The local knowledge base covers:

* Health Information Management fundamentals
* Healthcare data quality dimensions
* Clinical coding
* Information governance
* Electronic Health Records (EHR)
* Healthcare information confidentiality
* HIM professional responsibilities

The knowledge base is stored in `<span>knowledge_base/healthcare_knowledge.txt</span>` and can be expanded with additional educational reference materials.

## Installation and Setup

### 1. Clone the repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

Navigate into the Task 3 directory:

```
cd Datheon_Generative_AI_Internship\task_3_multi_tool_ai_agent
```

### 2. Create and activate a virtual environment

```
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `<span>.env</span>` file in the project directory and add:

```
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder with your own Google Gemini API key.

**Important:** Never upload your actual `<span>.env</span>` file or API key to GitHub.

### 5. Run the application

```
python main.py
```

## Example Interactions

**Healthcare knowledge question**

```
You: What are the six dimensions of healthcare data quality?
```

The agent explains accuracy, completeness, consistency, timeliness, validity, and uniqueness.

**Mathematical calculation**

```
You: Calculate 15% of 240000.
```

Expected result:

```
Agent: 15% of 240,000 is 36,000.
```

**HIM knowledge question**

```
You: What is Health Information Management?
```

The agent provides an explanation of HIM and its professional responsibilities.

## Testing

The application was executed successfully using:

```
python main.py
```

Initial interactive tests covered:

| Test                     | Input                                       | Result              |
| ------------------------ | ------------------------------------------- | ------------------- |
| Healthcare knowledge     | Six dimensions of healthcare data quality   | Successful response |
| Mathematical calculation | 15% of 240,000                              | 36,000              |
| HIM knowledge            | Definition of Health Information Management | Successful response |

## Responsible AI and Limitations

* This application is an educational and informational assistant.
* It is not a substitute for qualified healthcare professionals.
* It does not provide medical diagnoses or treatment instructions.
* It should not be used to process identifiable patient information.
* Healthcare answers are limited by the quality and coverage of the local knowledge base and the underlying language model.
* Mathematical and knowledge-search tools should be validated for critical applications.

## Future Improvements

* Streamlit-based graphical chatbot interface.
* Expanded healthcare knowledge base.
* Document-based retrieval and RAG integration.
* Additional tools for healthcare data analysis.
* Improved source attribution and evaluation.
* More comprehensive automated tests.

## Author

**Omobuwa Blessed Adeoye**

**Organisation:** Blessedera GlowTechies Innovative Enterprises™

**GitHub:**[https://github.com/blessed1adeoye](https://github.com/blessed1adeoye)

**LinkedIn:**[https://www.linkedin.com/in/adeoyeomobuwa/](https://www.linkedin.com/in/adeoyeomobuwa/)

---

*Built as part of the Datheon Python + Generative AI & LangChain Internship — Batch 01.*
