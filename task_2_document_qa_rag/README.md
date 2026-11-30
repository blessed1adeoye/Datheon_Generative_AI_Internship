
# BGIE™ HIM Knowledge Assistant

### Document Question Answering with Retrieval-Augmented Generation (RAG)

**Developed by:** Omobuwa Blessed Adeoye
**Organisation:** Blessedera GlowTechies Innovative Enterprises™
**Programme:** Datheon Python + Generative AI & LangChain Internship — Task 2

---

## Project Overview

The **BGIE™ HIM Knowledge Assistant** is an AI-powered document question-answering application built using  **Retrieval-Augmented Generation (RAG)** .

It enables users to ask questions about Health Information Management (HIM), healthcare information governance, and healthcare data quality using a collection of reference documents.

Instead of relying exclusively on a language model's general knowledge, the application first retrieves relevant information from a locally maintained vector knowledge base. The retrieved information is then supplied to Google Gemini to generate context-grounded responses.

The application integrates **Python, LangChain, Google Gemini, ChromaDB, and Streamlit** to demonstrate a practical end-to-end RAG workflow.

## Key Features

* **Document Loading:** Load reference documents in TXT and PDF formats.
* **Text Splitting:** Divide documents into smaller, overlapping text chunks.
* **Semantic Embeddings:** Generate vector embeddings using Google Gemini.
* **Vector Storage:** Store document embeddings and metadata in ChromaDB.
* **Semantic Retrieval:** Retrieve relevant document sections based on user questions.
* **Context-Grounded Generation:** Generate answers using retrieved reference information.
* **Source Attribution:** Display the source documents supporting generated answers.
* **Interactive Chatbot:** Ask questions through a Streamlit conversational interface.
* **Suggested Questions:** Explore the knowledge base through predefined questions.
* **Conversation History:** Maintain chat messages throughout the active application session.
* **Persistent Knowledge Base:** Reuse the locally stored ChromaDB vector database between application sessions.

## RAG Architecture

The application follows a Retrieval-Augmented Generation pipeline consisting of two main processes: knowledge-base preparation and question answering.

### 1. Knowledge-Base Preparation

1. **Document Loading:** Reads TXT and PDF files from the `<span>documents/</span>` directory.
2. **Text Splitting:** Divides document contents into smaller overlapping chunks using LangChain's recursive text splitter.
3. **Embedding Generation:** Converts text chunks into numerical vector representations using Google's Gemini embedding model.
4. **Vector Storage:** Stores embeddings, document content, and source metadata in ChromaDB.

### 2. Question-Answering Process

1. **User Question:** A user submits a question through the Streamlit interface.
2. **Semantic Retrieval:** The retriever searches ChromaDB for relevant document chunks.
3. **Context Preparation:** Retrieved content and source information are assembled into a context for the language model.
4. **Answer Generation:** Google Gemini generates a response using the retrieved context and the user's question.
5. **Source Display:** The application presents the generated response alongside the retrieved source references.

### Architecture Diagram

```
             KNOWLEDGE-BASE PREPARATION

        TXT / PDF Reference Documents
                     |
                     v
              Document Loader
                     |
                     v
               Text Splitter
                     |
                     v
             Gemini Embeddings
                     |
                     v
                ChromaDB
              Vector Store
                     |
                     |
                     v
              QUESTION ANSWERING

                User Question
                     |
                     v
             Semantic Retriever
                     |
                     v
             Relevant Text Chunks
                     |
                     v
              Context Preparation
                     |
                     v
             Google Gemini LLM
                     |
                     v
              Generated Answer
                     |
                     v
             Answer + Source Files
                     |
                     v
             Streamlit Chat Interface
```

## Technology Stack

| Technology        | Purpose                                                 |
| ----------------- | ------------------------------------------------------- |
| Python            | Core programming language                               |
| LangChain         | RAG workflow orchestration and document processing      |
| Google Gemini     | Language model for answer generation                    |
| Gemini Embeddings | Semantic vector representation of documents and queries |
| ChromaDB          | Persistent vector database                              |
| Streamlit         | Interactive chatbot interface                           |
| PyPDF             | PDF document extraction                                 |
| python-dotenv     | Environment variable management                         |

## Project Structure

```
task_2_document_qa_rag/
│
├── app/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── knowledge_base.py
│   ├── retriever.py
│   ├── qa_chain.py
│   └── streamlit_app.py
│
├── documents/
│   ├── health_information_management.txt
│   └── healthcare_data_quality.txt
│
├── vector_store/             # Generated locally
│
├── .env                      # Local environment variables
├── .env.example              # Environment variable template
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

**Important project directories and files:**

* `<span>document_loader.py</span>` — loads and extracts content from reference documents.
* `<span>text_splitter.py</span>` — creates manageable overlapping text chunks.
* `<span>embeddings.py</span>` — configures the Google Gemini embedding model.
* `<span>vector_store.py</span>` — creates and loads the ChromaDB vector store.
* `<span>knowledge_base.py</span>` — coordinates knowledge-base preparation.
* `<span>retriever.py</span>` — retrieves relevant document chunks.
* `<span>qa_chain.py</span>` — combines retrieved context with Gemini answer generation.
* `<span>streamlit_app.py</span>` — provides the interactive chatbot interface.
* `<span>documents/</span>` — contains the reference knowledge documents.
* `<span>vector_store/</span>` — stores generated ChromaDB data locally.

The `<span>vector_store/</span>` directory is generated when the knowledge base is built. It is excluded from GitHub because the database can be recreated from the reference documents.

## Installation and Setup

### Prerequisites

Before running the application, ensure you have:

* Python 3.10 or later.
* pip package installer.
* A Google Gemini API key.
* Internet access for Gemini API requests.

### 1. Clone the Repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

Navigate to the Task 2 directory:

```
cd Datheon_Generative_AI_Internship\task_2_document_qa_rag
```

### 2. Create and Activate a Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `<span>.env</span>` file in the Task 2 project directory using `<span>.env.example</span>` as a template.

Configure the following variables:

```
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
```

Replace the placeholder with your own Google Gemini API key.

**Security Notice:** Never commit your actual `<span>.env</span>` file or expose your API key publicly. The `<span>.env.example</span>` file should contain placeholders only.

### 5. Build the Knowledge Base

Run the following command from the Task 2 project directory:

```
python -c "from app.knowledge_base import build_knowledge_base; build_knowledge_base()"
```

This process:

1. Loads the available reference documents.
2. Splits the documents into text chunks.
3. Generates Gemini embeddings.
4. Stores the document vectors and metadata in ChromaDB.

The knowledge base must be built before using the chatbot for the first time.

### 6. Launch the Application

Run:

```
python -m streamlit run app\streamlit_app.py
```

Streamlit will display a local application URL in the terminal.

Open the URL in your browser to interact with the BGIE™ HIM Knowledge Assistant.

## Knowledge Base

The initial knowledge base contains two educational reference documents.

### 1. Health Information Management

File: `<span>health_information_management.txt</span>`

Topics include:

* Definition and fundamentals of Health Information Management.
* Health records administration.
* Clinical documentation.
* Clinical coding.
* Health information quality.
* Confidentiality and information security.
* Electronic health records.
* Responsibilities of HIM professionals.

### 2. Healthcare Data Quality

File: `<span>healthcare_data_quality.txt</span>`

Topics include:

* Healthcare data quality and information governance.
* Accuracy.
* Completeness.
* Consistency.
* Timeliness.
* Validity.
* Uniqueness.
* Access control and audit trails.
* Data protection, retention, backup, and recovery.

### Initial Knowledge-Base Processing Results

| Metric                     | Result               |
| -------------------------- | -------------------- |
| Reference documents loaded | 2                    |
| Text chunks generated      | 14                   |
| Chunk size                 | 800 characters       |
| Chunk overlap              | 150 characters       |
| Vector database            | ChromaDB             |
| Embedding model            | gemini-embedding-001 |

These figures represent the initial test dataset. They may change when additional reference documents are introduced.

Additional TXT or PDF reference documents can be placed in the `<span>documents/</span>` directory before rebuilding the knowledge base.

## Example Questions

Try asking the chatbot:

1. What is Health Information Management?
2. What are the responsibilities of a HIM professional?
3. What are the dimensions of healthcare data quality?
4. Why is clinical documentation important?
5. What is the role of access control in healthcare information governance?
6. How can healthcare organisations improve data quality?
7. Why are audit trails important in health information management?

## Responsible Use and Limitations

This application is an educational knowledge assistant designed to provide information from supplied reference materials.

Its responses should be independently verified against authoritative sources and applicable professional guidelines.

The application:

* Is not a clinical decision-support system.
* Must not be used to diagnose medical conditions or prescribe treatment.
* Does not replace professional judgement or institutional policies.
* May generate incomplete or inaccurate responses.
* Depends on the quality and coverage of its reference documents.

**Data Protection:** Do not upload identifiable patient records, confidential healthcare information, or other sensitive personal data. Use public, synthetic, or appropriately authorised educational reference materials only.

## Project Purpose and Learning Outcomes

This project demonstrates practical application of:

* Generative AI application development.
* Retrieval-Augmented Generation (RAG).
* Document ingestion and processing.
* Text chunking and semantic embeddings.
* Vector databases and similarity search.
* LangChain integration.
* Context-grounded LLM response generation.
* Google Gemini API integration.
* Streamlit application development.
* Healthcare information management knowledge representation.

## Future Improvements

Potential extensions include:

* Support for additional document formats.
* Document-level filtering and metadata-based retrieval.
* Improved retrieval evaluation and relevance testing.
* Conversation memory across sessions.
* More advanced citation and source-location tracking.
* Expanded healthcare information management reference collections.
* Automated knowledge-base updates when documents change.

---

## Developer and Organisation

**Omobuwa Blessed Adeoye**
Python Developer | Data Engineer | Health Information Management Professional

**Blessedera GlowTechies Innovative Enterprises™**

GitHub: [https://github.com/blessed1adeoye](https://github.com/blessed1adeoye)

---

**BGIE™ HIM Knowledge Assistant**
*An AI-powered Health Information Management knowledge solution.*

**Datheon Python + Generative AI & LangChain Internship — Task 2**
