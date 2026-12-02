
"""
BGIE HIM Knowledge Assistant
Knowledge Base Page
"""

from pathlib import Path

import streamlit as st

from app.components.header import render_header


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS_DIR = PROJECT_ROOT / "documents"
VECTOR_STORE_DIR = PROJECT_ROOT / "vector_store"

SUPPORTED_EXTENSIONS = {".txt", ".pdf"}


def get_knowledge_documents():
    """Return supported documents currently present in the documents folder."""

    if not DOCUMENTS_DIR.exists():
        return []

    return sorted(
        [
            path
            for path in DOCUMENTS_DIR.iterdir()
            if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
        ],
        key=lambda path: path.name.lower(),
    )


def render_knowledge_base():

    render_header(
        title="Knowledge Base",
        subtitle=(
            "Explore the documents and retrieval infrastructure "
            "powering the BGIE HIM Knowledge Assistant."
        ),
        icon="📚",
    )

    documents = get_knowledge_documents()

    document_count = len(documents)

    vector_store_exists = (
        VECTOR_STORE_DIR.exists()
        and any(VECTOR_STORE_DIR.iterdir())
    )

    # Overview metrics
    st.markdown("### Knowledge Base Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Source Documents", document_count)

    with col2:
        st.metric(
            "Supported Formats",
            len(SUPPORTED_EXTENSIONS),
        )

    with col3:
        st.metric(
            "Vector Store",
            "Available" if vector_store_exists else "Not detected",
        )

    st.markdown("---")

    # Source documents
    st.markdown("### Source Documents")

    if documents:

        st.write(
            "The following supported documents are currently "
            "present in the application's documents directory."
        )

        for index, document in enumerate(documents, start=1):

            with st.container(border=True):

                col1, col2 = st.columns([5, 1])

                with col1:
                    st.markdown(f"**{index}. {document.name}**")
                    st.caption(
                        f"Format: {document.suffix.upper().replace('.', '')}"
                    )

                with col2:
                    st.caption("Available")

    else:

        st.info(
            "No supported PDF or TXT documents were found "
            "in the documents directory."
        )

    st.markdown("---")

    # Storage information
    st.markdown("### Vector Storage")

    if vector_store_exists:

        st.success(
            "A local vector store directory has been detected."
        )

        st.write(
            "The application uses ChromaDB to persist document "
            "embeddings for semantic retrieval."
        )

        st.code(str(VECTOR_STORE_DIR), language="text")

    else:

        st.warning(
            "No populated vector store directory was detected. "
            "Build the knowledge base before using Document Q&A."
        )

    st.markdown("---")

    # Processing workflow
    st.markdown("### Knowledge Base Processing")

    processing_steps = [
        ("📄", "Document Loading", "Read supported PDF and TXT files."),
        ("✂️", "Text Splitting", "Divide document content into smaller chunks."),
        ("🧠", "Embedding Generation", "Convert text chunks into vector embeddings."),
        ("🗄️", "Vector Storage", "Persist embeddings in ChromaDB."),
        ("🔎", "Semantic Retrieval", "Find relevant chunks when a question is asked."),
    ]

    for icon, title, description in processing_steps:

        with st.container(border=True):

            st.markdown(f"**{icon} {title}**")
            st.caption(description)

    st.markdown("---")

    st.markdown("### Build or Update the Knowledge Base")

    st.write(
        "To process new or updated documents, run the existing "
        "knowledge-base builder from your project directory."
    )

    st.code(
        "python main.py",
        language="cmd",
    )

    st.caption(
        "The builder loads supported documents, splits their content, "
        "generates embeddings and stores them in ChromaDB."
    )
