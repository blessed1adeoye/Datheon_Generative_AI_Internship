
"""
Healthcare Knowledge Search Tool
Searches local HIM and healthcare knowledge documents.
"""

from pathlib import Path


KNOWLEDGE_FILE = (
    Path(__file__).resolve().parent.parent
    / "knowledge_base"
    / "healthcare_knowledge.txt"
)


def search_healthcare_knowledge(query: str) -> str:
    """
    Search the local healthcare knowledge base
    and return relevant matching sections.
    """

    if not query or not query.strip():
        return "Please provide a search question."

    if not KNOWLEDGE_FILE.exists():
        return "Knowledge base file was not found."

    content = KNOWLEDGE_FILE.read_text(encoding="utf-8")

    # Split the knowledge base into sections.
    sections = [
        section.strip()
        for section in content.split("\n## ")
        if section.strip()
    ]

    # Extract meaningful search terms.
    stop_words = {
        "what", "is", "are", "the", "a", "an", "of",
        "in", "on", "for", "to", "and", "how", "does",
        "do", "can", "with", "about", "explain", "me"
    }

    query_terms = {
        word.lower().strip(".,?!:")
        for word in query.split()
        if word.lower().strip(".,?!:") not in stop_words
    }

    scored_sections = []

    for section in sections:
        section_text = section.lower()

        score = sum(
            section_text.count(term)
            for term in query_terms
        )

        if score > 0:
            scored_sections.append((score, section))

    if not scored_sections:
        return (
            "No directly matching section was found "
            "in the local healthcare knowledge base."
        )

    # Return the most relevant sections first.
    scored_sections.sort(key=lambda item: item[0], reverse=True)

    results = [
        section for _, section in scored_sections[:3]
    ]

    return "\n\n---\n\n".join(results)
