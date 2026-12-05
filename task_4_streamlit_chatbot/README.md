
# BGIE™ Healthcare AI Chatbot

**A full-stack healthcare conversational AI application built with Python, Streamlit, FastAPI, Google Gemini and Neon PostgreSQL.**

Developed by **Omobuwa Blessed Adeoye**
Organisation: **Blessedera GlowTechies Innovative Enterprises™**

---

## Project Overview

BGIE™ Healthcare AI Chatbot is the fourth project in the Datheon Python + Generative AI & LangChain Internship.

The project provides an AI-powered conversational interface for healthcare information, Health Information Management (HIM), health informatics, healthcare data quality, information governance and related topics.

Unlike a standalone chatbot, Task 4 uses a decoupled architecture consisting of a Streamlit frontend and a FastAPI backend.

The backend communicates directly with Google's Gemini API, persists conversation records in Neon PostgreSQL and provides a web dashboard for API testing, conversation monitoring, filtering and Excel export.

## Key Features

### 1. Healthcare AI Chatbot

* Healthcare Information Management and health informatics assistance.
* Healthcare data quality explanations.
* Information governance and confidentiality concepts.
* Clinical coding and healthcare documentation information.
* Healthcare knowledge and educational support.
* Conversational responses powered by Google Gemini.

### 2. Streamlit Chat Interface

* Interactive conversational interface.
* Session-specific conversation history.
* Suggested questions for quick interaction.
* Clear Conversation functionality.
* Backend integration through HTTP requests.
* Persistent backend conversation records independent of the visible chat history.

### 3. FastAPI Backend

* REST API for AI conversation requests.
* Direct integration with the Google Gemini SDK.
* Session identification.
* Request validation and error handling.
* Health monitoring endpoint.
* Centralised conversation persistence.

### 4. Healthcare AI Dashboard

* Bootstrap-based dashboard interface.
* Backend health monitoring.
* API testing console.
* API endpoint overview.
* Conversation archive.
* Date-range filtering.
* Source filtering.
* Conversation pagination.
* Excel archive export.

### 5. Persistent Conversation Archive

All successful and failed conversation requests submitted through the FastAPI dashboard and Streamlit chatbot are recorded in Neon PostgreSQL.

Each record contains:

* Record ID.
* Session ID.
* Conversation source.
* User question.
* AI response.
* Gemini model.
* Request status.
* Error information, where applicable.
* Creation timestamp.

The dashboard supports filtering by date range and conversation source.

Clearing a Streamlit conversation or the dashboard's browser console does not delete records from Neon PostgreSQL.

### 6. Excel Export

The FastAPI backend generates downloadable Excel workbooks from archived PostgreSQL records.

The exported workbook includes:

* Record ID.
* Timestamp (Africa/Lagos).
* Source.
* Session ID.
* Question.
* AI response.
* Model.
* Status.
* Error message.

Excel files are generated in memory rather than stored on the deployment filesystem.

---

## Technology Stack

| Component                 | Technology                             |
| ------------------------- | -------------------------------------- |
| Programming language      | Python                                 |
| Frontend                  | Streamlit                              |
| Backend                   | FastAPI                                |
| AI integration            | Google Gemini SDK                      |
| AI model                  | gemini-3.1-flash-lite                  |
| Database                  | Neon PostgreSQL                        |
| Database driver           | Psycopg                                |
| Dashboard                 | HTML, Bootstrap 5.3.3, CSS, JavaScript |
| Templates                 | Jinja2                                 |
| HTTP communication        | Requests                               |
| Excel generation          | OpenPyXL                               |
| Environment configuration | python-dotenv                          |
| API server                | Uvicorn                                |

---

## Project Architecture

```
                    USER
                     |
          +----------+----------+
          |                     |
          v                     v
   STREAMLIT CHATBOT      FASTAPI DASHBOARD
          |                     |
          | HTTP Request        | HTTP Request
          +----------+----------+
                     |
                     v
              FASTAPI BACKEND
                     |
          +----------+----------+
          |                     |
          v                     v
     GEMINI SERVICE       NEON POSTGRESQL
          |                     |
          v                     |
     GOOGLE GEMINI              |
          |                     |
          v                     |
     AI RESPONSE                |
          |                     |
          +----------+----------+
                     |
                     v
              CLIENT RESPONSE

              FASTAPI DASHBOARD
                     |
                     v
             CONVERSATION ARCHIVE
                     |
              +------+------+
              |             |
              v             v
         DATE/SOURCE     EXCEL EXPORT
           FILTERS
```

### Architecture Principles

* Streamlit and FastAPI operate as separate applications.
* Streamlit communicates with FastAPI through HTTP requests.
* FastAPI handles AI generation and database persistence.
* Google Gemini is accessed directly through the official Google GenAI SDK.
* Neon PostgreSQL provides centralised persistent conversation storage.
* The dashboard retrieves archived records through FastAPI endpoints.
* Excel exports are generated from database records in memory.
* The backend does not depend on Streamlit session history for persistent storage.

---

## Project Structure

```
task_4_streamlit_chatbot/
│
├── .streamlit/
│
├── backend/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── gemini_service.py
│   ├── main.py
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   │
│   └── templates/
│       └── index.html
│
├── interface/
│   ├── __init__.py
│   └── chatbot.py
│
├── streamlit_app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
└── structure.txt
```

---

## Installation and Setup

### 1. Clone the Repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

### 2. Navigate to Task 4

```
cd Datheon_Generative_AI_Internship\task_4_streamlit_chatbot
```

### 3. Create and Activate a Virtual Environment

```
python -m venv venv
```

Activate using Windows CMD:

```
venv\Scripts\activate
```

### 4. Install Dependencies

```
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `<span>.env</span>` file in the Task 4 project root using `<span>.env.example</span>` as a template.

Configure the following variables:

```
# Google Gemini API
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-3.1-flash-lite

# Neon PostgreSQL
DATABASE_URL=your_neon_postgresql_connection_string

# FastAPI backend
API_HOST=127.0.0.1
API_PORT=8000

# Backend URL
API_BASE_URL=http://127.0.0.1:8000
```

**Security:** Never commit your actual `<span>.env</span>` file, Gemini API key or database connection string to GitHub.

The `<span>.env.example</span>` file contains placeholders only.

---

## Running the Application Locally

Task 4 consists of two independently running applications.

Both must be running for the complete local experience.

### 1. Start the FastAPI Backend

Open the first Windows CMD terminal.

Navigate to the Task 4 directory, activate the virtual environment and run:

```
uvicorn backend.main:app --reload
```

The backend will be available at:

```
http://127.0.0.1:8000
```

### 2. Access the FastAPI Dashboard

Open:

```
http://127.0.0.1:8000/
```

### 3. Access API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

### 4. Start the Streamlit Chatbot

Open a second Windows CMD terminal.

Navigate to the same Task 4 directory, activate the virtual environment and run:

```
streamlit run streamlit_app.py
```

Streamlit will display its local application URL in the terminal.

---

## API Endpoints

| Method | Endpoint                                  | Description                            |
| ------ | ----------------------------------------- | -------------------------------------- |
| GET    | `<span>/</span>`                        | Healthcare AI dashboard                |
| GET    | `<span>/health</span>`                  | Backend health status                  |
| POST   | `<span>/chat</span>`                    | Submit an AI conversation request      |
| GET    | `<span>/api/interactions</span>`        | Retrieve archived conversations        |
| GET    | `<span>/api/interactions/export</span>` | Export archived conversations to Excel |
| GET    | `<span>/docs</span>`                    | Swagger API documentation              |
| GET    | `<span>/redoc</span>`                   | ReDoc API documentation                |

### Conversation Request

The `<span>/chat</span>` endpoint accepts a request containing:

```
{
  "message": "What is Health Information Management?",
  "history": [],
  "session_id": "your-session-id",
  "source": "Streamlit"
}
```

Supported conversation sources:

* `<span>FastAPI Dashboard</span>`
* `<span>Streamlit</span>`

The response includes the AI answer, session identifier and persisted interaction record identifier.

---

## Conversation Persistence

The application uses Neon PostgreSQL to maintain a central conversation archive.

The `<span>chat_interactions</span>` table stores the conversation records submitted through both interfaces.

### Archive Capabilities

* Retrieve conversation records.
* Filter by start date.
* Filter by end date.
* Filter by conversation source.
* Navigate through paginated results.
* Export filtered or complete records to Excel.

### Important Retention Behaviour

Streamlit chat history is maintained within the user's application session.

Clearing the visible Streamlit conversation resets the displayed chat but does not delete previously persisted database records.

Similarly, clearing the dashboard console affects its browser display only.

The central conversation archive remains available through the FastAPI dashboard.

**Privacy consideration:** Do not submit identifiable patient information or confidential medical records.

---

## Database Configuration

Task 4 uses Neon PostgreSQL for persistent storage.

The database connection is configured through:

```
DATABASE_URL=your_neon_postgresql_connection_string
```

The application uses Psycopg to communicate with PostgreSQL.

The database connection string must be configured securely in local environment variables and the production hosting environment.

---

## Excel Archive Export

The dashboard provides an Excel export function.

The export endpoint is:

```
GET /api/interactions/export
```

It supports the same date-range and source filters as the conversation archive.

The workbook is generated using OpenPyXL and returned as a downloadable Excel file.

The export is generated in memory, so it does not depend on persistent local file storage on the hosting platform.

---

## Deployment

The project supports separate deployment of the FastAPI backend and Streamlit frontend.

### FastAPI Backend — Render

Deploy the Task 4 repository directory as a Python web service.

Example start command:

```
uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

Configure these environment variables in Render:

```
GEMINI_API_KEY
GEMINI_MODEL
DATABASE_URL
```

Use the model:

```
gemini-3.1-flash-lite
```

Render's filesystem should not be used as permanent conversation storage. Neon PostgreSQL provides persistent records.

### Streamlit Frontend — Streamlit Community Cloud

Deploy:

```
task_4_streamlit_chatbot/streamlit_app.py
```

Configure the following Streamlit secret:

```
API_BASE_URL = "https://your-fastapi-backend.onrender.com"
```

The Streamlit application sends requests to the deployed FastAPI backend.

The production API URL must point to the deployed backend rather than the local development address.

---

## Example Questions

* What is Health Information Management?
* What are the six dimensions of healthcare data quality?
* Explain information governance in healthcare.
* What is the importance of clinical coding?
* How does data quality affect healthcare delivery?
* Explain the importance of confidentiality in healthcare information management.

---

## Responsible AI and Data Protection

BGIE™ Healthcare AI Chatbot is intended for educational and informational purposes.

It does not replace:

* Professional medical advice.
* Clinical judgement.
* Authorised healthcare decision-making.
* Institutional information governance policies.

Users should avoid submitting personally identifiable patient information, confidential medical records or sensitive clinical data.

AI-generated responses should be reviewed before being used in professional healthcare contexts.

---

## Internship Information

**Programme:** Python + Generative AI & LangChain Internship
**Organisation:** Datheon
**Batch:** 01
**Project:** Task 4 – Streamlit Chatbot Interface
**Developer:** Omobuwa Blessed Adeoye

---

## Developer

**Omobuwa Blessed Adeoye**

Senior Health Information Management Officer | Clinical Data Analyst | Data Engineer | AI/LLM Engineering

**Organisation:** Blessedera GlowTechies Innovative Enterprises™

* GitHub: [https://github.com/blessed1adeoye](https://github.com/blessed1adeoye)
* LinkedIn: [https://www.linkedin.com/in/adeoyeomobuwa/](https://www.linkedin.com/in/adeoyeomobuwa/)

---

## Project Repository

[https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship](https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship)

**BGIE™ — Building intelligent solutions through data engineering, healthcare informatics and artificial intelligence.**
