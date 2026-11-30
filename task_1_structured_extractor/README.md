# Datheon – Structured Document Extractor

A Python-based Generative AI application that extracts structured information from invoices and resumes using Google's Gemini API and validates the results with Pydantic.

This project is developed as **Task 1: Structured LLM Prompt Pipeline & JSON Extractor** for the Datheon Python + Generative AI & LangChain Internship.

## Features

- Extract structured information from invoices.
- Extract personal, educational and professional information from resumes.
- Use Google Gemini for LLM-powered information extraction.
- Generate structured JSON responses.
- Validate extracted data using Pydantic models.
- Handle missing fields without intentionally inventing information.
- Retry temporary Gemini server errors using exponential backoff.
- Save extracted results as JSON files.
- Support environment-based API configuration.

## Technology Stack

- Python 3.12
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- python-dotenv
- JSON

## Project Structure

```text
task_1_structured_extractor/
│
├── app/
│   ├── __init__.py
│   ├── schemas.py
│   └── extractor.py
│
├── sample_documents/
│   ├── sample_invoice.txt
│   └── sample_resume.txt
│
├── output/
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```cmd
https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship
```

### 2. Enter the project directory

```cmd
cd task_1_structured_extractor
```

### 3. Create a virtual environment

```cmd
python -m venv venv
```

### 4. Activate the virtual environment

Windows CMD:

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```cmd
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project directory.

Add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder with your own Gemini API key.

Never publish your `.env` file or expose your API key.

## Usage

Run the application:

```cmd
python main.py
```

Choose the document type:

```text
1. Invoice
2. Resume
```

Provide the path to the document text file.

Example invoice:

```text
sample_documents/sample_invoice.txt
```

Example resume:

```text
sample_documents/sample_resume.txt
```

The application sends the document to Gemini, validates the structured response and saves the result in the output directory.

## Example Output

Invoice extraction:

```json
{
    "document_type": "invoice",
    "invoice_number": "INV-2026-0045",
    "vendor_name": "BrightTech Solutions Ltd.",
    "currency": "NGN",
    "subtotal": 550000.0,
    "tax": 41250.0,
    "total": 591250.0
}
```

The actual output also includes invoice dates, customer information, line items, notes and missing fields.

Generated files:

```text
output/
├── invoice_extraction.json
└── resume_extraction.json
```

## Architecture

```text
User
 |
 v
main.py
 |
 v
Read Document
 |
 v
Build Extraction Prompt
 |
 v
Google Gemini API
 |
 v
Structured JSON Response
 |
 v
Pydantic Validation
 |
 v
Save JSON Output
```

## Data Validation

Pydantic models define the expected output structure for invoices and resumes.

The application validates the JSON response before saving it.

Supported document schemas:

- InvoiceData
- ResumeData
- LineItem
- WorkExperience
- Education

## Error Handling

The application includes:

- Empty document validation.
- Unsupported document type validation.
- Gemini API response validation.
- Retry handling for temporary server errors.
- JSON validation using Pydantic.

## Testing

The application has been tested with:

- Invoice extraction.
- Resume extraction.
- Structured JSON generation.
- Pydantic validation.
- JSON file saving.

## Security and Privacy

- API credentials are stored in environment variables.
- `.env` is excluded from Git.
- Sample documents should contain synthetic or public information.
- Generated personal information should not be committed to a public repository.

## Future Improvements

- PDF and DOCX document support.
- Streamlit web interface.
- Batch document processing.
- More document types.
- Improved extraction accuracy evaluation.
- Automated testing.

## Internship

**Programme:** Datheon Python + Generative AI & LangChain Internship

**Task:** Task 1 – Structured LLM Prompt Pipeline & JSON Extractor

**Developer:** Omobuwa Blessed Adeoye

---

Built with Python, Gemini and Pydantic.
