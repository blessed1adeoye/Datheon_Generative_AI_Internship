
# Datheon – Structured Document Extractor

A Python-based Generative AI application that extracts structured information from invoices and resumes using Google's Gemini API and validates the results with Pydantic.

This project was developed as **Task 1: Structured LLM Prompt Pipeline & JSON Extractor** for the Datheon Python + Generative AI & LangChain Internship.

## Features

* Extract structured information from invoices.
* Extract personal, educational and professional information from resumes.
* Use Google Gemini for LLM-powered information extraction.
* Generate structured JSON responses.
* Validate extracted data using Pydantic models.
* Handle missing fields without intentionally inventing information.
* Retry temporary Gemini server errors using exponential backoff.
* Save extracted results as JSON files.
* Support environment-based API configuration.

## Technology Stack

* Python 3.12
* Google Gemini API
* Google Gen AI SDK
* Pydantic
* python-dotenv
* JSON

## Project Structure

```
Datheon_Generative_AI_Internship/
│
└── task_1_structured_extractor/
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
    ├── .env
    ├── .env.example
    ├── .gitignore
    └── README.md
```

## Installation

### 1. Clone the repository

```
git clone https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship.git
```

### 2. Navigate to the project directory

```
cd Datheon_Generative_AI_Internship
cd task_1_structured_extractor
```

### 3. Create a virtual environment

```
python -m venv venv
```

### 4. Activate the virtual environment

For Windows CMD:

```
venv\Scripts\activate
```

### 5. Install dependencies

```
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `<span>.env</span>` file inside the `<span>task_1_structured_extractor</span>` directory.

Copy the configuration from `<span>.env.example</span>`:

```
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder with your actual Gemini API key.

You can obtain an API key through [Google AI Studio](https://aistudio.google.com/).

**Security:** Never publish your actual `<span>.env</span>` file or expose your API key. The `<span>.env</span>` file is excluded from Git through `<span>.gitignore</span>`.

## Usage

Run the application from the `<span>task_1_structured_extractor</span>` directory:

```
python main.py
```

Choose the document type:

```
============================================================
DATHEON - STRUCTURED DOCUMENT EXTRACTOR
============================================================

Choose document type:
1. Invoice
2. Resume
```

Enter `<span>1</span>` for invoice extraction or `<span>2</span>` for resume extraction.

Provide the path to the document text file.

### Example invoice

```
sample_documents/sample_invoice.txt
```

### Example resume

```
sample_documents/sample_resume.txt
```

The application reads the document, builds an extraction prompt, sends the request to Gemini, validates the structured response using Pydantic and saves the result as a JSON file.

## Example Output

### Invoice Extraction

Example of the structured invoice response:

```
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

The complete invoice response also includes:

* Issue date
* Due date
* Customer information
* Line items
* Quantity and unit prices
* Payment notes
* Missing fields

### Resume Extraction

The resume extractor supports:

* Full name
* Email address
* Phone number
* Location
* Professional summary
* Skills
* Work experience
* Education
* Certifications
* Missing fields

### Generated JSON Files

Successful extractions are saved in the `<span>output/</span>` directory.

```
output/
├── invoice_extraction.json
└── resume_extraction.json
```

Each new extraction of the same document type overwrites the previous output file.

## Application Architecture

The application follows a structured LLM extraction pipeline:

```
             User
               |
               v
            main.py
               |
               v
        Read Document File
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
               |
               v
             User
```

## Data Validation

Pydantic models define the expected structure of the extracted information.

The application supports the following models:

| Model          | Purpose                            |
| -------------- | ---------------------------------- |
| InvoiceData    | Defines invoice information        |
| LineItem       | Defines individual invoice items   |
| ResumeData     | Defines resume information         |
| WorkExperience | Defines employment history         |
| Education      | Defines educational qualifications |

The Gemini response is validated against the selected Pydantic model before the application returns and saves the extracted data.

## Error Handling

The application includes:

* Empty document validation.
* Unsupported document type validation.
* Missing API key detection.
* Empty Gemini response detection.
* JSON response validation.
* Retry handling for temporary Gemini server errors.
* Exponential backoff between retry attempts.

## Testing

The application has been successfully tested with both supported document types.

| Test                       | Result |
| -------------------------- | ------ |
| Invoice extraction         | Passed |
| Resume extraction          | Passed |
| Gemini API integration     | Passed |
| Structured JSON generation | Passed |
| Pydantic validation        | Passed |
| JSON file generation       | Passed |

Testing was performed using sample invoice and resume text documents.

## Security and Privacy

* API credentials are stored in environment variables.
* `<span>.env</span>` is excluded from Git.
* `<span>.env.example</span>` provides a safe configuration template.
* Sample documents should contain synthetic or public information.
* Generated files containing personal information should not be committed to a public repository.
* Extracted information should be checked against its original document before being used for important decisions.

## Future Improvements

Potential enhancements include:

* PDF document extraction.
* DOCX document extraction.
* Streamlit web interface.
* Batch document processing.
* Additional document types.
* Improved extraction accuracy evaluation.
* Automated unit and integration testing.
* More advanced document processing and LLM workflows.

## Internship Information

**Programme:** Datheon Python + Generative AI & LangChain Internship

**Task:** Task 1 – Structured LLM Prompt Pipeline & JSON Extractor

**Developer:** Omobuwa Blessed Adeoye

**GitHub Repository:**[Datheon Generative AI Internship](https://github.com/blessed1adeoye/Datheon_Generative_AI_Internship)

---

Built with Python, Google Gemini and Pydantic.
