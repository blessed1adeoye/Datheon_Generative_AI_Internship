
from pathlib import Path

from langchain_chroma import Chroma

from app.embeddings import get_embeddings


VECTOR_STORE_DIR = (
    Path(__file__).resolve().parent.parent / "vector_store"
)


def create_vector_store(chunks):
    """Create a persistent ChromaDB vector store."""

    embeddings = get_embeddings()

    texts = [chunk["content"] for chunk in chunks]

    metadatas = [
        {
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
        }
        for chunk in chunks
    ]

    vector_store = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
        collection_name="him_knowledge_base",
        persist_directory=str(VECTOR_STORE_DIR),
    )

    return vector_store


def load_vector_store():
    """Load an existing ChromaDB vector store."""

    if not VECTOR_STORE_DIR.exists():
        raise FileNotFoundError(
            "Vector store not found. Build it first."
        )

    return Chroma(
        collection_name="him_knowledge_base",
        embedding_function=get_embeddings(),
        persist_directory=str(VECTOR_STORE_DIR),
    )
