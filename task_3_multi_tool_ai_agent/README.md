
# BGIE™ Healthcare Multi-Tool AI Agent

**An AI-powered healthcare knowledge assistant and mathematical problem-solving agent built with Python, LangChain, Google Gemini and Flask.**

Developed by **Omobuwa Blessed Adeoye**
Organisation: **Blessedera GlowTechies Innovative Enterprises™**

---

## Project Overview

The BGIE™ Healthcare Multi-Tool AI Agent is a Python-based Generative AI application developed as part of the Datheon Python + Generative AI & LangChain Internship.

The application combines conversational AI, mathematical computation and healthcare knowledge retrieval through a LangChain-powered multi-tool agent.

Powered by Google Gemini, the agent interprets user questions, determines when to use available tools, retrieves relevant information from a local healthcare knowledge base and generates natural-language responses.

The project provides three main web pages and two interaction modes:

* **Home:** Introduces the application and its capabilities.
* **About Me:** Presents the developer's professional profile, education, experience, specialisations and technical skills.
* **AI Assistant:** Provides an interactive chatbot for healthcare knowledge, calculations and general conversation.
* **Flask Web Application:** Provides the browser-based interface and API.
* **Command-Line Interface:** Provides terminal-based interaction with the AI agent.

The project demonstrates practical applications of Generative AI, intelligent tool integration and healthcare information support.

## Key Features

* **Conversational AI:** Generates natural-language responses using Google Gemini.
* **Mathematical Calculations:** Performs arithmetic operations through a dedicated calculator tool.
* **Healthcare Knowledge Search:** Retrieves relevant information from a locally maintained healthcare knowledge base.
* **Autonomous Tool Selection:** Uses LangChain to determine which registered tool is appropriate for a request.
* **Flask Web Application:** Provides a browser-based chatbot and landing page.
* **Developer Profile:** Includes a dedicated About Me page with centrally managed professional information.
* **Interactive Chat Interface:** Supports suggested questions, conversation clearing and responsive message handling.
* **Markdown Response Rendering:** Formats headings, bold text, lists, code blocks and other Markdown elements.
* **Safe Arithmetic Evaluation:** Uses Python AST-based evaluation rather than unrestricted expression execution.
* **Responsive User Interface:** Uses Bootstrap 5 and custom CSS.
* **Responsible AI Safeguards:** Designed for educational and informational support, not clinical diagnosis or treatment.

## Technology Stack

| Technology             | Purpose                                     |
| ---------------------- | ------------------------------------------- |
| Python 3.12            | Core application development                |
| LangChain              | AI agent orchestration and tool integration |
| Google Gemini          | Large language model                        |
| langchain-google-genai | Gemini integration                          |
| Flask                  | Web application and API backend             |
| Bootstrap 5            | Responsive user interface                   |
| Bootstrap Icons        | Interface icons                             |
| HTML5                  | Web page structure                          |
| CSS3                   | Custom application styling                  |
| JavaScript             | Interactive chat functionality              |
| Jinja2                 | Server-side HTML templating                 |
| python-dotenv          | Environment variable management             |
| Gunicorn               | Production WSGI server                      |

## Project Architecture

The application uses a tool-using AI agent architecture.

### How It Works

1. A user submits a question through the Flask chatbot or command-line interface.
2. LangChain passes the request to the Google Gemini model.
3. The agent determines whether a registered tool is needed.
4. The calculator or healthcare knowledge search tool executes the appropriate operation.
5. The tool result is returned to the agent.
6. Gemini generates a natural-language response.
7. The response is displayed through the web interface or command-line interface.

### Available Tools

| Tool                                         | Purpose                                                                    |
| -------------------------------------------- | -------------------------------------------------------------------------- |
| `<span>calculator</span>`                  | Performs mathematical calculations using a safe arithmetic evaluator.      |
| `<span>healthcare_knowledge_search</span>` | Searches the local healthcare knowledge base for relevant HIM information. |

## Project Structure

```
task_3_multi_tool_ai_agent/
│
├── api/
│   ├── __init__.py
│   └── flask_app.py
│
├── app/
│   ├── __init__.py
│   ├── agent.py
│   ├── prompts.py
│   └── site_content.py
│
├── knowledge_base/
│   └── healthcare_knowledge.txt
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── chat.js
│   └── images/
│       └── about-me.jpg
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── chat.html
│   └── about.html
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
├── requirements.txt
└── structure.txt
```

### Centralised Application Content

The application uses `<span>app/site_content.py</span>` to manage website content and developer information centrally.

This includes:

* Site configuration and branding.
* Developer profile and biography.
* Education and professional registration.
* Professional experience.
* Technical skills and specialisations.
* Professional interests and vision.
* About page content.

This approach separates application content from presentation templates and makes future content updates easier.

## Healthcare Knowledge Base

The local knowledge base contains educational information covering:

* Health Information Management fundamentals.
* Healthcare data quality dimensions.
* Clinical coding.
* Information governance.
* Electronic Health Records (EHR).
* Healthcare information confidentiality.
* HIM professional responsibilities.

The knowledge base is stored in:

`<span>knowledge_base/healthcare_knowledge.txt</span>`

Additional educational reference materials can be incorporated as the project evolves.

## Installation and Setup

### Prerequisites

* Python 3.12 or compatible Python version.
* Google Gemini API key.
* Git (for cloning the repository).
* Internet connection for Gemini API access.

### 1. Clone the Repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

Navigate to the Task 3 directory:

```
cd Datheon_Generative_AI_Internship\task_3_multi_tool_ai_agent
```

### 2. Create a Virtual Environment

```
python -m venv venv
```

Activate it on Windows:

```
venv\Scripts\activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `<span>.env</span>` file in the Task 3 project directory.

Add the following:

```
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder with your own Google Gemini API key.

**Security Notice:** Never upload your actual `<span>.env</span>` file or API key to GitHub. The project's `<span>.gitignore</span>` excludes environment secrets.

### 5. Run the Flask Web Application

From the Task 3 project directory:

```
python -m api.flask_app
```

Open the application in your browser:

| Page              | Local URL                                                 |
| ----------------- | --------------------------------------------------------- |
| Home              | [http://127.0.0.1:8765/](http://127.0.0.1:8765/)             |
| About Me          | [http://127.0.0.1:8765/about](http://127.0.0.1:8765/about)   |
| AI Chat Interface | [http://127.0.0.1:8765/chat](http://127.0.0.1:8765/chat)     |
| Health Check      | [http://127.0.0.1:8765/health](http://127.0.0.1:8765/health) |

The Flask development server uses port `<span>8765</span>` in the current configuration.

### 6. Run the Command-Line Interface

The original command-line interface is also available:

```
python main.py
```

This provides an alternative way to interact with the same AI agent.

## API Endpoints

The Flask application exposes the following endpoints:

| Endpoint                 | Method | Description                                                |
| ------------------------ | ------ | ---------------------------------------------------------- |
| `<span>/</span>`       | GET    | Displays the application landing page.                     |
| `<span>/about</span>`  | GET    | Displays the developer's professional profile.             |
| `<span>/chat</span>`   | GET    | Displays the AI chat interface.                            |
| `<span>/chat</span>`   | POST   | Sends a question to the AI agent and returns its response. |
| `<span>/health</span>` | GET    | Returns the application health status.                     |

### Example Chat API Request

```
{
    "question": "What is Health Information Management?"
}
```

### Example Successful Response

```
{
    "status": "success",
    "question": "What is Health Information Management?",
    "answer": "Health Information Management is the practice of managing, organising, coding, and maintaining healthcare information.",
    "product": "BGIE™ Healthcare Multi-Tool AI Agent"
}
```

The actual answer is generated dynamically by the AI agent.

## Example Interactions

### 1. Healthcare Knowledge

**User:**

What are the six dimensions of healthcare data quality?

**Expected concepts:**

1. Accuracy
2. Completeness
3. Consistency
4. Timeliness
5. Validity
6. Uniqueness

### 2. Mathematical Calculation

**User:**

Calculate 15% of 240000.

**Expected result:**

```
15% of 240,000 is 36,000.
```

### 3. Health Information Management

**User:**

What is Health Information Management?

**Expected response:**

An explanation of HIM, including health records administration, clinical documentation, clinical coding, healthcare data quality, information governance and confidentiality.

### 4. General Conversation

**User:**

Who are you?

**Expected response:**

The BGIE™ Healthcare Multi-Tool AI Agent identifies itself and its developer, Omobuwa Blessed Adeoye, and its organisation, Blessedera GlowTechies Innovative Enterprises™.

## Testing and Validation

The application has been tested locally.

### Flask Endpoint Tests

The Flask test client can verify all four application routes:

```
python -c "from api.flask_app import app; c=app.test_client(); routes=['/','/about','/chat','/health']; [print(f'{r}: {c.get(r).status_code}') for r in routes]"
```

Validated output:

```
/: 200
/about: 200
/chat: 200
/health: 200
```

### Dependency Validation

```
pip check
```

Expected output:

```
No broken requirements found.
```

### Environment Security Check

```
git check-ignore .env
```

Expected output:

```
.env
```

## Deployment on Render

The application can be deployed as a Python web service on Render.

### Build Command

```
pip install -r requirements.txt
```

### Start Command

```
gunicorn api.flask_app:app
```

### Environment Variables

Configure the following environment variables in the Render service settings:

| Variable                        | Value                                  |
| ------------------------------- | -------------------------------------- |
| `<span>GEMINI_API_KEY</span>` | Your Google Gemini API key             |
| `<span>GEMINI_MODEL</span>`   | `<span>gemini-3.1-flash-lite</span>` |

Do not commit API keys or other secrets to the repository.

## Responsible AI and Limitations

* This application is an educational and informational assistant.
* It is not a substitute for qualified healthcare professionals.
* It does not provide medical diagnoses or treatment instructions.
* It should not be used to process identifiable patient information.
* Healthcare answers are limited by the quality and coverage of the local knowledge base and the underlying language model.
* AI-generated responses may contain inaccuracies and should be verified against authoritative references.
* Mathematical and knowledge-search tools should be validated before use in critical applications.

## Future Improvements

* Document-based Retrieval-Augmented Generation (RAG) integration.
* Expanded healthcare knowledge base.
* Additional healthcare data analysis tools.
* Improved source attribution and answer traceability.
* Automated evaluation and testing.
* Conversation history and session management.
* Further production monitoring and deployment improvements.

## Author

**Omobuwa Blessed Adeoye**

**Organisation:** Blessedera GlowTechies Innovative Enterprises™

**GitHub:**[https://github.com/blessed1adeoye](https://github.com/blessed1adeoye)

**LinkedIn:**[https://www.linkedin.com/in/adeoyeomobuwa/](https://www.linkedin.com/in/adeoyeomobuwa/)

**Internship:** Datheon Python + Generative AI & LangChain Internship — Batch 01.

---

*Built to demonstrate practical applications of Generative AI, LangChain agents, Python tool integration and healthcare information technology.*
