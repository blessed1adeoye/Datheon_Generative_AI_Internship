
from app.vector_store import load_vector_store


def retrieve_documents(question, k=4):
    """Retrieve the most relevant knowledge chunks."""

    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        question,
        k=k,
    )

    retrieved_documents = []

    for document in results:
        retrieved_documents.append({
            "content": document.page_content,
            "source": document.metadata.get("source", "Unknown"),
            "chunk_id": document.metadata.get("chunk_id", -1),
        })

    return retrieved_documents
