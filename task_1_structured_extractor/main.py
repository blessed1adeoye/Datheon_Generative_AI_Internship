# task_1_structured_extractor/main.py


import json
from pathlib import Path

from app.extractor import extract_document


def main():
    print("=" * 60)
    print("DATHEON - STRUCTURED DOCUMENT EXTRACTOR")
    print("=" * 60)

    print("\nChoose document type:")
    print("1. Invoice")
    print("2. Resume")

    choice = input("\nEnter choice (1 or 2): ").strip()

    document_types = {
        "1": "invoice",
        "2": "resume",
    }

    document_type = document_types.get(choice)

    if not document_type:
        print("Invalid choice.")
        return

    file_path = input(
        "\nEnter document text file path: "
    ).strip().strip('"')

    document_path = Path(file_path)

    if not document_path.is_file():
        print("Error: Document file not found.")
        return

    document_text = document_path.read_text(
        encoding="utf-8"
    )

    try:
        print("\nSending document to Gemini...")

        result = extract_document(
            document_text=document_text,
            document_type=document_type,
        )

        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / (
            f"{document_type}_extraction.json"
        )

        output_file.write_text(
            result.model_dump_json(indent=4),
            encoding="utf-8",
        )

        print("\nExtraction successful!")
        print("\nValidated JSON:")
        print(result.model_dump_json(indent=4))

        print(f"\nSaved to: {output_file}")

    except Exception as error:
        print(f"\nExtraction failed: {error}")


if __name__ == "__main__":
    main()