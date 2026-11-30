
from app.document_loader import load_documents
from app.text_splitter import split_documents
from app.vector_store import create_vector_store


def build_knowledge_base():
    """Load, split, embed and store the knowledge documents."""

    print("Loading documents...")
    documents = load_documents()
    print(f"Loaded {len(documents)} documents.")

    print("\nSplitting documents...")
    chunks = split_documents(documents)
    print(f"Generated {len(chunks)} chunks.")

    print("\nCreating embeddings and storing in ChromaDB...")
    vector_store = create_vector_store(chunks)

    print("\nKnowledge base built successfully!")

    return vector_store
