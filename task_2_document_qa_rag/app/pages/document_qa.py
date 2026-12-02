
"""
BGIE HIM Knowledge Assistant
Document Question and Answer Page
"""

import streamlit as st

from app.qa_chain import answer_question
from app.components.header import render_header


SUGGESTED_QUESTIONS = [
    "What is Health Information Management?",
    "Why is healthcare data quality important?",
    "What are the responsibilities of a Health Information Management professional?",
    "What are common healthcare data quality challenges?",
]


def render_source_references(sources):
    """Display the source documents used to generate an answer."""

    if not sources:
        st.caption("No source references were returned.")
        return

    with st.expander(f"📚 View source references ({len(sources)})"):
        for index, source in enumerate(sources, start=1):
            st.markdown(f"**Source {index}:** `{source.get('source', 'Unknown')}`")
            st.caption(
                f"Chunk ID: {source.get('chunk_id', 'Not available')}"
            )


def render_document_qa():

    render_header(
        title="Document Q&A",
        subtitle=(
            "Ask questions about the healthcare documents "
            "available in the BGIE knowledge base."
        ),
        icon="💬",
    )

    st.markdown(
        """
        Ask a question in natural language. The assistant retrieves relevant
        document content and uses it to generate a context-grounded answer.
        """
    )

    # Suggested questions
    st.markdown("### Suggested Questions")

    columns = st.columns(2)

    selected_question = None

    for index, question in enumerate(SUGGESTED_QUESTIONS):
        with columns[index % 2]:
            if st.button(
                question,
                key=f"suggested_question_{index}",
                use_container_width=True,
            ):
                selected_question = question

    st.markdown("---")

    # Conversation controls
    control_col1, control_col2 = st.columns([5, 1])

    with control_col1:
        st.markdown("### Conversation")

    with control_col2:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state["qa_messages"] = []
            st.rerun()

    if "qa_messages" not in st.session_state:
        st.session_state["qa_messages"] = []

    # Display conversation history
    for message in st.session_state["qa_messages"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                render_source_references(message["sources"])

    # Question input
    typed_question = st.chat_input(
        "Ask a question about Health Information Management..."
    )

    question = selected_question or typed_question

    if question:

        st.session_state["qa_messages"].append(
            {
                "role": "user",
                "content": question,
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching the knowledge base and generating an answer..."):

                try:
                    result = answer_question(question)

                    answer = result.get(
                        "answer",
                        "The assistant did not return an answer.",
                    )

                    sources = result.get("sources", [])

                    st.markdown(answer)

                    if sources:
                        render_source_references(sources)

                    st.session_state["qa_messages"].append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "sources": sources,
                        }
                    )

                except Exception as error:

                    st.error(
                        "We could not process your question. "
                        "Please check that the knowledge base is built "
                        "and your Gemini API configuration is correct."
                    )

                    print(f"Document Q&A error: {error}")

    st.markdown("---")

    st.caption(
        "Responses are generated from retrieved knowledge-base content. "
        "Always verify important healthcare information against "
        "authoritative sources."
    )
