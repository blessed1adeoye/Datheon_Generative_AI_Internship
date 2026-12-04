
# BGIE™ Healthcare Multi-Tool AI Agent

**Healthcare Knowledge. Intelligent Assistance. Practical AI Solutions.**

An intelligent healthcare multi-tool AI agent developed as part of the  **Datheon Generative AI Internship – Task 3** . The application combines conversational artificial intelligence, healthcare knowledge retrieval, and mathematical computation through a LangChain-powered agent integrated with Google Gemini.

The project demonstrates how multiple specialised tools can be integrated into a single AI application to support healthcare knowledge access, information retrieval, and general-purpose assistance.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Key Features](#key-features)
3. [Technology Stack](#technology-stack)
4. [Application Architecture](#application-architecture)
5. [Available AI Tools](#available-ai-tools)
6. [Project Structure](#project-structure)
7. [Centralised Website Content](#centralised-website-content)
8. [Healthcare Knowledge Base](#healthcare-knowledge-base)
9. [Installation and Setup](#installation-and-setup)
10. [Environment Configuration](#environment-configuration)
11. [Running the Application](#running-the-application)
12. [Application Routes and API Endpoints](#application-routes-and-api-endpoints)
13. [Example Interactions](#example-interactions)
14. [Testing and Validation](#testing-and-validation)
15. [Deployment on Render](#deployment-on-render)
16. [Responsible AI and Limitations](#responsible-ai-and-limitations)
17. [Future Improvements](#future-improvements)
18. [Author](#author)

---

## Project Overview

The **BGIE™ Healthcare Multi-Tool AI Agent** is a web-based artificial intelligence application that enables users to interact with an AI assistant capable of using multiple specialised tools.

Instead of relying exclusively on the language model's generated responses, the application provides an agent that can select and use available tools to handle different categories of requests.

The application currently integrates:

* A calculator tool for mathematical computations.
* A healthcare knowledge search tool for retrieving information from a local knowledge base.
* A conversational AI interface powered by Google Gemini.
* LangChain for agent orchestration and tool integration.
* Flask for the web application and HTTP API.
* A centralised content configuration for website identity and developer profile information.

The project demonstrates the practical integration of Large Language Models (LLMs), tool calling, retrieval-based information access, and web application development.

## Key Features

### 1. Multi-Tool AI Agent

An intelligent agent that can determine when to use available tools to respond to user requests.

### 2. Healthcare Knowledge Search

Retrieves relevant information from a locally maintained healthcare knowledge base.

### 3. Mathematical Computation

Provides a calculator tool for performing supported mathematical operations.

### 4. Conversational AI

Uses Google Gemini through LangChain to interpret user requests and generate responses.

### 5. Web-Based Chat Interface

Provides an interactive interface for submitting questions and receiving AI-generated responses.

### 6. Developer Profile and About Me Page

Includes a dedicated About Me page presenting the developer's professional profile, education, experience, specialisations, technical skills, organisations, and professional vision.

### 7. Centralised Website Configuration

Website identity, profile information, professional experience, specialisations, navigation-related content, and footer information are managed centrally through `<span>app/site_content.py</span>`.

### 8. REST-Style Application Endpoints

Provides HTTP routes for the web interface, chat interaction, and application health monitoring.

### 9. Cross-Platform Deployment Support

Uses Waitress for local Windows testing and Gunicorn as the production WSGI server on Render.

---

## Technology Stack

| Technology      | Purpose                                     |
| --------------- | ------------------------------------------- |
| Python 3.12     | Core programming language                   |
| LangChain       | AI agent orchestration and tool integration |
| Google Gemini   | Large Language Model                        |
| Flask           | Web application and HTTP API                |
| Waitress        | Windows-compatible local WSGI server        |
| Gunicorn        | Production WSGI server                      |
| Python-dotenv   | Environment variable management             |
| HTML5           | Web page structure                          |
| CSS3            | Application styling                         |
| JavaScript      | Chat interface interactions                 |
| Bootstrap       | Responsive interface components             |
| Bootstrap Icons | Interface icons                             |
| Git and GitHub  | Version control and source code management  |
| Render          | Cloud application deployment                |

---

## Application Architecture

The application follows a modular Python project structure that separates the web interface, AI agent, tools, configuration, and static assets.

### Architecture Overview

```
                    USER
                      |
                      v
              FLASK WEB INTERFACE
                      |
                      v
               CHAT API ROUTE
                      |
                      v
              LANGCHAIN AI AGENT
                      |
                      v
              GOOGLE GEMINI LLM
                      |
           +----------+----------+
           |          |          |
           v          v          v
       CALCULATOR  HEALTHCARE  CONVERSATIONAL
         TOOL       SEARCH        RESPONSE
                      |
                      v
              LOCAL KNOWLEDGE BASE
                      |
                      v
              RESPONSE TO USER
```

### Main Application Components

**Flask Application**

Handles HTTP requests, serves templates and static assets, and exposes the application's routes.

**AI Agent**

Coordinates the language model and available tools to process user requests.

**Prompt Configuration**

Contains instructions that guide the agent's behaviour and response generation.

**Specialised Tools**

Provide mathematical computation and healthcare knowledge retrieval capabilities.

**Centralised Content Configuration**

Stores website identity, developer profile, professional experience, technical skills, and About Me page content.

---

## Available AI Tools

The application integrates the following specialised tools.

### 1. Calculator Tool

**File:**`<span>tools/calculator.py</span>`

Provides mathematical computation capabilities for supported arithmetic expressions.

The AI agent can use this tool when a request requires a calculation rather than relying entirely on generated text.

### 2. Healthcare Knowledge Search Tool

**File:**`<span>tools/knowledge_search.py</span>`

Searches the local healthcare knowledge base for relevant information.

The tool supports healthcare-related information retrieval by identifying relevant content from the available knowledge source.

**Knowledge source:**`<span>knowledge_base/healthcare_knowledge.txt</span>`

### 3. Conversational AI

The Google Gemini language model provides natural-language understanding and response generation.

The agent uses the language model to interpret user requests, determine when a tool is appropriate, and formulate responses.

---

## Project Structure

```
task_3_multi_tool_ai_agent/
│
├── .env
├── .env.example
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
├── structure.txt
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
│   │
│   ├── js/
│   │   └── chat.js
│   │
│   └── images/
│       └── about-me.jpg
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── chat.html
│   └── about.html
│
└── tools/
    ├── __init__.py
    ├── calculator.py
    └── knowledge_search.py
```

### Directory Responsibilities

| Directory/File                    | Responsibility                                 |
| --------------------------------- | ---------------------------------------------- |
| `<span>api/</span>`             | Flask application and HTTP routes              |
| `<span>app/</span>`             | AI agent, prompts, and centralised content     |
| `<span>knowledge_base/</span>`  | Local healthcare knowledge source              |
| `<span>static/css/</span>`      | Application stylesheets                        |
| `<span>static/js/</span>`       | Client-side chat interactions                  |
| `<span>static/images/</span>`   | Application images and developer profile image |
| `<span>templates/</span>`       | Flask HTML templates                           |
| `<span>tools/</span>`           | Specialised AI tools                           |
| `<span>main.py</span>`          | Application entry point                        |
| `<span>requirements.txt</span>` | Python dependencies                            |
| `<span>.env.example</span>`     | Environment variable template                  |
| `<span>structure.txt</span>`    | Project structure documentation                |

---

## Centralised Website Content

The application uses:

`<span>app/site_content.py</span>`

This module serves as the central configuration for the website's identity and developer profile.

It contains:

* `<span>SITE_CONFIG</span>` – application name, brand, tagline, description, developer, organisation, and year.
* `<span>PROFILE</span>` – developer identity, professional title, summary, biography, education, and professional registration.
* `<span>ORGANISATIONS</span>` – professional workplace and technology organisation information.
* `<span>EXPERIENCE</span>` – professional employment history.
* `<span>SPECIALISATIONS</span>` – professional areas and descriptions.
* `<span>TECHNICAL_SKILLS</span>` – technical skills and technologies.
* `<span>PROFESSIONAL_INTERESTS</span>` – areas of professional and technology interest.
* `<span>PROFESSIONAL_VISION</span>` – long-term professional vision.
* `<span>ABOUT_PAGE</span>` – About Me page content and section configuration.
* `<span>FOOTER</span>` – footer information and copyright configuration.

This approach separates website content from presentation templates, making profile updates and content maintenance easier.

### Developer Professional Positioning

The About Me page presents the developer's professional background across:

* Senior Health Information Management Officer
* Clinical Data Analyst
* Data Engineer
* ML/AI Engineer
* LLM Engineer

It also highlights the relationship between Health Information Management and Health Informatics, healthcare information services, clinical data analytics, and the development of AI-powered applications.

---

## Healthcare Knowledge Base

**File:**`<span>knowledge_base/healthcare_knowledge.txt</span>`

The knowledge base provides the healthcare information source used by the healthcare knowledge search tool.

The application searches this local resource when the agent determines that a healthcare knowledge retrieval request is appropriate.

The knowledge base can be extended with additional healthcare information resources as the project evolves.

---

## Installation and Setup

### Prerequisites

Ensure that the following are installed:

* Python 3.12 or a compatible Python version.
* pip.
* Git.
* A Google Gemini API key.

### 1. Clone the Repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

### 2. Navigate to the Task 3 Directory

```
cd Datheon_Generative_AI_Internship\task_3_multi_tool_ai_agent
```

### 3. Create a Virtual Environment

```
python -m venv venv
```

### 4. Activate the Virtual Environment

```
venv\Scripts\activate
```

### 5. Upgrade pip

```
python -m pip install --upgrade pip
```

### 6. Install Dependencies

```
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `<span>.env</span>` file in the Task 3 project root.

Use `<span>.env.example</span>` as the configuration template.

Example:

```
GEMINI_API_KEY=your_google_gemini_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder API key with your own valid Google Gemini API key.

**Security note:** Never commit your actual `<span>.env</span>` file or expose your API key in source code, screenshots, logs, or public repositories.

The `<span>.gitignore</span>` file should exclude `<span>.env</span>` and other sensitive or generated files.

---

## Running the Application

### Local Development on Windows

The application uses Waitress as its Windows-compatible WSGI server.

From the Task 3 project directory, with the virtual environment activated, run:

```
waitress-serve --host=127.0.0.1 --port=8765 api.flask_app:app
```

Open the application in your browser:

[**http://127.0.0.1:8765/**](http://127.0.0.1:8765/)

### Available Local Pages

| Page         | URL                                           |
| ------------ | --------------------------------------------- |
| Home         | `<span>http://127.0.0.1:8765/</span>`       |
| About Me     | `<span>http://127.0.0.1:8765/about</span>`  |
| AI Assistant | `<span>http://127.0.0.1:8765/chat</span>`   |
| Health Check | `<span>http://127.0.0.1:8765/health</span>` |

---

## Application Routes and API Endpoints

The Flask application exposes the following routes.

| Method | Endpoint                 | Description                                      |
| ------ | ------------------------ | ------------------------------------------------ |
| GET    | `<span>/</span>`       | Displays the home page                           |
| GET    | `<span>/about</span>`  | Displays the developer's About Me page           |
| GET    | `<span>/chat</span>`   | Displays the AI assistant interface              |
| POST   | `<span>/chat</span>`   | Processes chat requests and returns AI responses |
| GET    | `<span>/health</span>` | Provides an application health-check response    |

### Health Check

The health endpoint can be used to confirm that the Flask application is responding.

Local request:

```
http://127.0.0.1:8765/health
```

Deployed request:

```
https://datheon-task-3-multi-tool-ai-agent.onrender.com/health
```

---

## Example Interactions

The following examples illustrate the intended capabilities of the application.

### Example 1: Mathematical Computation

**User:**

```
What is 250 multiplied by 48?
```

**Expected capability:**

The agent can use the calculator tool to perform the computation and return the result.

### Example 2: Healthcare Knowledge Retrieval

**User:**

```
What is Health Information Management?
```

**Expected capability:**

The agent can use the healthcare knowledge search tool to retrieve relevant information from the local healthcare knowledge base.

### Example 3: General Conversational Assistance

**User:**

```
Explain how artificial intelligence can support healthcare information management.
```

**Expected capability:**

The Gemini-powered agent generates a conversational response based on the user's request and its available instructions.

*Actual responses depend on the configured language model, available knowledge-base content, and tool execution.*

---

## Testing and Validation

The application can be validated through Python compilation checks and Flask's test client.

### 1. Compile Python Modules

From the project root:

```
python -m compileall api app tools main.py
```

### 2. Test Application Routes

Run:

```
python -c "from api.flask_app import app; c=app.test_client(); routes=['/','/about','/chat','/health']; [print(f'{route}: {c.get(route).status_code}') for route in routes]"
```

Expected result:

```
/: 200
/about: 200
/chat: 200
/health: 200
```

### 3. Test the About Me Page

Run:

```
python -c "from api.flask_app import app; c=app.test_client(); r=c.get('/about'); print('ABOUT STATUS:', r.status_code); print('BOOTSTRAP ICONS:', b'bi-hospital' in r.data); print('EDUCATION:', b'Houdegbe North American University' in r.data); print('REGISTRATION:', b'HRORBN' in r.data)"
```

Expected checks:

```
ABOUT STATUS: 200
BOOTSTRAP ICONS: True
EDUCATION: True
REGISTRATION: True
```

### 4. Test the Live Application

Visit the deployed application and verify:

* The home page loads successfully.
* The About Me page displays the developer profile.
* The AI Assistant page loads.
* Chat requests are processed.
* The health endpoint responds successfully.
* Static assets, including CSS, JavaScript, and the profile image, load correctly.

---

## Deployment on Render

The application is deployed using Render as a Python web service.

### Live Application

[**https://datheon-task-3-multi-tool-ai-agent.onrender.com**](https://datheon-task-3-multi-tool-ai-agent.onrender.com)

### Deployment Configuration

| Setting        | Configuration                                                    |
| -------------- | ---------------------------------------------------------------- |
| Service Name   | `<span>datheon-task-3-multi-tool-ai-agent</span>`              |
| Repository     | `<span>blessed1adeoye/Datheon_Generative_AI_Internship</span>` |
| Branch         | `<span>main</span>`                                            |
| Runtime        | Python 3                                                         |
| Root Directory | `<span>task_3_multi_tool_ai_agent/</span>`                     |
| Build Command  | `<span>pip install -r requirements.txt</span>`                 |
| Start Command  | `<span>gunicorn api.flask_app:app</span>`                      |

### Environment Variables

Configure the following environment variables in the Render dashboard:

| Variable                        | Value                                  |
| ------------------------------- | -------------------------------------- |
| `<span>GEMINI_API_KEY</span>` | Your Google Gemini API key             |
| `<span>GEMINI_MODEL</span>`   | `<span>gemini-3.1-flash-lite</span>` |

Do not place secret API keys directly in the repository.

### Production Server

The application uses Gunicorn as its production WSGI server.

```
gunicorn api.flask_app:app
```

Waitress is used for local Windows testing, while Gunicorn is used for deployment on Render.

---

## Responsible AI and Limitations

This project is an educational and technical demonstration of AI agent development and healthcare knowledge retrieval.

Important considerations:

* AI-generated responses may contain inaccuracies.
* Retrieved knowledge depends on the quality and completeness of the local knowledge base.
* Mathematical results depend on the calculator tool's supported operations and input validation.
* The application is not a substitute for qualified healthcare professionals or clinical judgement.
* Users should not rely on the application as the sole source for diagnosis, treatment, or other clinical decisions.
* Sensitive patient information should not be entered into the application unless an appropriately secured and authorised environment has been established.

---

## Future Improvements

Potential areas for further development include:

* Expanding the healthcare knowledge base.
* Integrating document-based retrieval and more advanced RAG capabilities.
* Adding additional specialised AI tools.
* Improving tool selection and agent evaluation.
* Introducing conversation history and session management.
* Adding structured response formats.
* Implementing authentication and role-based access control.
* Improving monitoring, logging, and error handling.
* Integrating healthcare information systems through secure APIs.
* Developing evaluation datasets for measuring response quality and retrieval accuracy.

---

## Author

**Omobuwa Blessed Adeoye**

Senior Health Information Management Officer | Clinical Data Analyst | Data Engineer | ML/AI Engineer | LLM Engineer

**Organisation:** Blessedera GlowTechies Innovative Enterprises™

**Professional Background:** Health Information Management, Health Informatics, Clinical Data Analytics, Data Engineering, and Artificial Intelligence.

* **GitHub:**[https://github.com/blessed1adeoye](https://github.com/blessed1adeoye)
* **LinkedIn:**[https://www.linkedin.com/in/adeoyeomobuwa/](https://www.linkedin.com/in/adeoyeomobuwa/)

### Project Information

| Item        | Details                               |
| ----------- | ------------------------------------- |
| Internship  | Datheon Generative AI Internship      |
| Batch       | Batch 01                              |
| Task        | Task 3 – Multi-Tool AI Agent         |
| Project     | BGIE™ Healthcare Multi-Tool AI Agent |
| Application | Flask, LangChain and Google Gemini    |
| Deployment  | Render                                |

---

**Developed by BGIE™ – Blessedera GlowTechies Innovative Enterprises**

*Healthcare Knowledge. Intelligent Assistance. Practical AI Solutions.*

© 2026 BGIE™. All rights reserved.
