
"""
BGIE™ HIM Knowledge Assistant
Home Page
"""

import streamlit as st

from app.components.header import render_header


def render_home():

    render_header(
        title="Welcome to BGIE HIM Knowledge Assistant",
        subtitle=(
            "An AI-powered document question-answering system "
            "built around Health Information Management knowledge."
        ),
        icon="🧠",
    )

    # ========================================================
    # INTRODUCTION
    # ========================================================

    st.markdown("### Your Healthcare Knowledge Companion")

    st.markdown(
        """
        The **BGIE™ HIM Knowledge Assistant** is a Retrieval-Augmented
        Generation (RAG) application that allows users to ask questions
        about healthcare and Health Information Management documents.

        Rather than relying only on general AI knowledge, the application
        retrieves relevant information from its prepared knowledge base
        and uses that context to generate answers.
        """
    )

    st.markdown("---")

    # ========================================================
    # CORE CAPABILITIES
    # ========================================================

    st.markdown("### What You Can Do")

    col1, col2, col3 = st.columns(3)

    capabilities = [
        (
            col1,
            "📄 Document Understanding",
            "Work with supported PDF and text documents loaded into the knowledge base.",
        ),
        (
            col2,
            "💬 Intelligent Q&A",
            "Ask natural-language questions and receive context-grounded answers.",
        ),
        (
            col3,
            "🔎 Source References",
            "Review the source documents and retrieved knowledge chunks supporting an answer.",
        ),
    ]

    for column, title, description in capabilities:
        with column:
            with st.container(border=True):
                st.markdown(f"#### {title}")
                st.write(description)

    st.markdown("---")

    # ========================================================
    # KNOWLEDGE DOMAINS
    # ========================================================

    st.markdown("### Knowledge Areas")

    domain_col1, domain_col2 = st.columns(2)

    with domain_col1:
        with st.container(border=True):
            st.markdown("#### 🏥 Health Information Management")

            st.markdown(
                """
                - Health records administration
                - Clinical documentation
                - Healthcare information management
                - Health information quality
                """
            )

    with domain_col2:
        with st.container(border=True):
            st.markdown("#### 📊 Healthcare Data and Information")

            st.markdown(
                """
                - Healthcare data quality
                - Information organisation
                - Healthcare knowledge retrieval
                - Evidence-based information support
                """
            )

    st.markdown("---")

    # ========================================================
    # APPLICATION WORKFLOW
    # ========================================================

    st.markdown("### How the Assistant Works")

    steps = [
        (
            "01",
            "📄 Document Loading",
            "Supported documents are loaded.",
        ),
        (
            "02",
            "✂️ Text Processing",
            "Documents are split into smaller text chunks.",
        ),
        (
            "03",
            "🧠 Embedding Generation",
            "Text chunks are converted into embeddings.",
        ),
        (
            "04",
            "🔎 Knowledge Retrieval",
            "Relevant chunks are retrieved for each question.",
        ),
        (
            "05",
            "🤖 AI Response",
            "Gemini generates an answer using retrieved context.",
        ),
    ]

    for number, title, description in steps:

        with st.container(border=True):

            left, right = st.columns([1, 9])

            with left:
                st.markdown(f"### {number}")

            with right:
                st.markdown(f"**{title}**")
                st.caption(description)

    st.markdown("---")

    # ========================================================
    # CALL TO ACTION
    # ========================================================

    with st.container(border=True):

        st.markdown("### 🚀 Ready to Explore the Knowledge Base?")

        st.write(
            "Open the Document Q&A workspace to ask questions "
            "and explore the information available to the assistant."
        )

        if st.button(
            "💬 Open Document Q&A",
            type="primary",
            use_container_width=True,
        ):
            st.session_state["top_navigation"] = "Document Q&A"
            st.rerun()

    st.caption(
        "Developed as part of the Datheon Python + "
        "Generative AI & LangChain Internship."
    )
