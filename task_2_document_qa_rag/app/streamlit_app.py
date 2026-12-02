
# import sys
# from pathlib import Path

# # ---------------------------------------------------------
# # PROJECT CONFIGURATION
# # ---------------------------------------------------------

# PROJECT_ROOT = Path(__file__).resolve().parent.parent

# if str(PROJECT_ROOT) not in sys.path:
#     sys.path.insert(0, str(PROJECT_ROOT))

# import streamlit as st

# from app.qa_chain import answer_question


# # ---------------------------------------------------------
# # BGIE BRAND IDENTITY
# # ---------------------------------------------------------

# PRODUCT_NAME = "BGIE™ HIM Knowledge Assistant"

# DEVELOPER_NAME = "Omobuwa Blessed Adeoye"

# ORGANISATION_NAME = (
#     "Blessedera GlowTechies Innovative Enterprises™"
# )


# # ---------------------------------------------------------
# # PAGE CONFIGURATION
# # ---------------------------------------------------------

# st.set_page_config(
#     page_title=PRODUCT_NAME,
#     page_icon="🏥",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )


# # ---------------------------------------------------------
# # CUSTOM CSS
# # ---------------------------------------------------------

# st.markdown(
#     """
#     <style>
#         .block-container {
#             max-width: 1150px;
#             padding-top: 2rem;
#             padding-bottom: 2rem;
#         }

#         .brand-header {
#             padding: 1.5rem;
#             border-radius: 14px;
#             background: linear-gradient(
#                 120deg,
#                 #123c69,
#                 #176b87
#             );
#             color: white;
#             margin-bottom: 1.5rem;
#         }

#         .brand-header h1 {
#             color: white;
#             margin-bottom: 0.5rem;
#         }

#         .brand-header p {
#             color: #e6f4fa;
#             margin-bottom: 0;
#         }

#         .footer {
#             text-align: center;
#             padding: 1.5rem 0;
#             margin-top: 2rem;
#             border-top: 1px solid #d9e2ec;
#             color: #64748b;
#             font-size: 0.85rem;
#         }

#         .footer strong {
#             color: #176b87;
#         }
#     </style>
#     """,
#     unsafe_allow_html=True
# )


# # ---------------------------------------------------------
# # SESSION STATE
# # ---------------------------------------------------------

# if "messages" not in st.session_state:
#     st.session_state.messages = []

# if "pending_question" not in st.session_state:
#     st.session_state.pending_question = None


# # ---------------------------------------------------------
# # SUGGESTED QUESTION CALLBACK
# # ---------------------------------------------------------

# def queue_question(question):
#     """
#     Queue a suggested question for automatic processing
#     during the next Streamlit rerun.
#     """
#     st.session_state.pending_question = question


# # ---------------------------------------------------------
# # SIDEBAR
# # ---------------------------------------------------------

# with st.sidebar:

#     st.title("🏥 BGIE™ HIM Assistant")

#     st.caption(
#         "Health Information Management & Health Informatics"
#     )

#     st.divider()

#     # ABOUT THE ASSISTANT
#     st.markdown("### About this assistant")

#     st.write(
#         "An AI-powered knowledge assistant designed to support "
#         "learning and professional knowledge in Health Information "
#         "Management, Health Informatics and healthcare data quality."
#     )

#     st.divider()

#     # KNOWLEDGE BASE
#     st.markdown("### Knowledge Base")

#     col1, col2 = st.columns(2)

#     with col1:
#         st.metric("Documents", 2)

#     with col2:
#         st.metric("Chunks", 14)

#     st.caption(
#         "Knowledge base: Health Information Management and "
#         "Healthcare Data Quality."
#     )

#     st.divider()

#     # KNOWLEDGE AREAS
#     st.markdown("### Knowledge Areas")

#     knowledge_areas = [
#         "Health Information Management",
#         "Health Informatics",
#         "Health Records Administration",
#         "Clinical Documentation",
#         "Clinical Coding",
#         "Healthcare Data Quality",
#         "Information Governance",
#         "Electronic Health Records"
#     ]

#     for area in knowledge_areas:
#         st.markdown(f"- {area}")

#     st.divider()

#     # SUGGESTED QUESTIONS
#     st.markdown("### Suggested Questions")

#     suggested_questions = [
#         "What is Health Information Management?",
#         "What are the six dimensions of healthcare data quality?",
#         "Why are audit trails important?",
#         "What are the responsibilities of HIM professionals?"
#     ]

#     for index, question in enumerate(suggested_questions):

#         st.button(
#             question,
#             key=f"suggested_question_{index}",
#             use_container_width=True,
#             on_click=queue_question,
#             args=(question,)
#         )

#     st.divider()

#     # CLEAR CONVERSATION
#     if st.button(
#         "🗑️ Clear Conversation",
#         use_container_width=True
#     ):

#         st.session_state.messages = []
#         st.session_state.pending_question = None

#         st.rerun()

#     st.divider()

#     # DEVELOPER INFORMATION
#     st.markdown("### Developed by")

#     st.write(f"**{DEVELOPER_NAME}**")

#     st.caption(ORGANISATION_NAME)

#     st.caption(
#         "BGIE™ — AI-powered healthcare knowledge solutions"
#     )

#     st.divider()

#     st.caption(
#         "Powered by Gemini · LangChain · ChromaDB"
#     )


# # ---------------------------------------------------------
# # MAIN HEADER
# # ---------------------------------------------------------

# st.markdown(
#     f"""
#     <div class="brand-header">
#         <h1>🏥 {PRODUCT_NAME}</h1>
#         <p>
#             An AI-powered knowledge assistant for Health Information
#             Management, Health Informatics and healthcare data quality.
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# st.markdown(
#     f"""
#     **Developed by:** {DEVELOPER_NAME}

#     **Organisation:** {ORGANISATION_NAME}
#     """
# )

# st.divider()


# # ---------------------------------------------------------
# # WELCOME MESSAGE
# # ---------------------------------------------------------

# if not st.session_state.messages:

#     st.subheader("Welcome!")

#     st.write(
#         f"""
#         Welcome to **{PRODUCT_NAME}**.

#         I can help you explore topics relating to:

#         - Health Information Management
#         - Health Informatics
#         - Healthcare data quality
#         - Clinical documentation
#         - Health records administration
#         - Information governance

#         Ask a question below or select one of the suggested
#         questions in the sidebar to get started.
#         """
#     )

#     st.info(
#         "My answers are generated using the reference documents "
#         "available in my knowledge base."
#     )


# # ---------------------------------------------------------
# # DISPLAY CHAT HISTORY
# # ---------------------------------------------------------

# for message in st.session_state.messages:

#     with st.chat_message(message["role"]):

#         st.markdown(message["content"])

#         if message["role"] == "assistant":

#             sources = message.get("sources", [])

#             if sources:

#                 with st.expander("📚 View source documents"):

#                     for source in sources:

#                         st.markdown(
#                             f"- **{source['source']}** "
#                             f"(Chunk {source['chunk_id']})"
#                         )


# # ---------------------------------------------------------
# # CHAT INPUT
# # ---------------------------------------------------------

# user_question = st.chat_input(
#     "Ask a Health Information Management question..."
# )


# # ---------------------------------------------------------
# # DETERMINE WHICH QUESTION TO PROCESS
# # ---------------------------------------------------------

# # Process a queued suggested question first.

# if st.session_state.pending_question is not None:

#     question = st.session_state.pending_question

#     # Clear the queued question to prevent duplicate processing.
#     st.session_state.pending_question = None

# elif user_question:

#     question = user_question.strip()

# else:

#     question = None


# # ---------------------------------------------------------
# # QUESTION AND ANSWER PROCESSING
# # ---------------------------------------------------------

# if question:

#     # Display and save the user's question.
#     st.session_state.messages.append(
#         {
#             "role": "user",
#             "content": question
#         }
#     )

#     with st.chat_message("user"):
#         st.markdown(question)

#     # Generate the assistant response.
#     with st.chat_message("assistant"):

#         with st.spinner(
#             "BGIE™ HIM Assistant is searching its knowledge base..."
#         ):

#             try:

#                 # Retrieve relevant documents and generate an answer.
#                 result = answer_question(question)

#                 answer = result.get(
#                     "answer",
#                     "I could not generate an answer."
#                 )

#                 sources = result.get("sources", [])

#                 # Display the answer.
#                 st.markdown(answer)

#                 # Display source documents.
#                 if sources:

#                     with st.expander("📚 View source documents"):

#                         for source in sources:

#                             st.markdown(
#                                 f"- **{source['source']}** "
#                                 f"(Chunk {source['chunk_id']})"
#                             )

#                 # Save assistant response.
#                 st.session_state.messages.append(
#                     {
#                         "role": "assistant",
#                         "content": answer,
#                         "sources": sources
#                     }
#                 )

#             except Exception as error:

#                 error_message = (
#                     "I encountered an error while processing "
#                     "your question. Please check your API "
#                     "configuration and internet connection, "
#                     "then try again."
#                 )

#                 st.error(error_message)

#                 st.session_state.messages.append(
#                     {
#                         "role": "assistant",
#                         "content": error_message,
#                         "sources": []
#                     }
#                 )

#                 # Technical details are printed in the CMD terminal.
#                 print(f"Chatbot error: {error}")


# # ---------------------------------------------------------
# # FOOTER
# # ---------------------------------------------------------

# st.markdown(
#     """
#     <div class="footer">
#     """,
#     unsafe_allow_html=True
# )

# st.markdown(
#     f"**{PRODUCT_NAME}**"
# )

# st.markdown(
#     f"Developed by {DEVELOPER_NAME}"
# )

# st.markdown(
#     f"**{ORGANISATION_NAME}**"
# )

# st.caption(
#     "Powered by Gemini, LangChain and ChromaDB"
# )

# st.caption(
#     "Educational knowledge support only — "
#     "not a medical diagnosis or treatment service."
# )

# st.caption(
#     f"© 2026 {ORGANISATION_NAME}"
# )



"""
BGIE™ HIM Knowledge Assistant
Main Streamlit Application

Central application entry point.

Responsibilities:
- Configure the Streamlit application.
- Load centralised website content.
- Load custom CSS.
- Render horizontal navigation.
- Route users to application pages.
- Display reusable application components.
"""

import sys
from pathlib import Path


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ============================================================
# IMPORTS
# ============================================================

import streamlit as st

from app.site_content import SITE_CONFIG

from app.components.navbar import render_navbar
from app.components.header import render_header
from app.components.footer import render_footer

from app.pages.home import render_home
from app.pages.document_qa import render_document_qa
from app.pages.knowledge_base import render_knowledge_base
from app.pages.about_me import render_about_me
from app.pages.about_project import render_about_project


# ============================================================
# PATH CONFIGURATION
# ============================================================

STATIC_DIR = PROJECT_ROOT / "static"

CSS_FILE = STATIC_DIR / "css" / "style.css"


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title=SITE_CONFIG["name"],
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# CUSTOM CSS LOADER
# ============================================================

def load_custom_css():
    """
    Load the external BGIE stylesheet.
    """

    if CSS_FILE.exists():

        css_content = CSS_FILE.read_text(
            encoding="utf-8"
        )

        st.markdown(
            f"<style>{css_content}</style>",
            unsafe_allow_html=True,
        )

    else:

        st.warning(
            "Custom stylesheet not found. "
            "Please check static/css/style.css."
        )


# ============================================================
# LOAD APPLICATION STYLING
# ============================================================

load_custom_css()


# ============================================================
# SESSION STATE
# ============================================================

if "top_navigation" not in st.session_state:

    st.session_state.top_navigation = "Home"


# ============================================================
# APPLICATION HEADER
# ============================================================

selected_page = render_navbar()


# ============================================================
# PAGE ROUTING
# ============================================================

if selected_page == "Home":

    render_header(
        title="BGIE™ HIM Knowledge Assistant",
        subtitle=(
            "Healthcare knowledge. Intelligent retrieval. "
            "Meaningful information."
        ),
        icon="🏥",
    )

    render_home()


elif selected_page == "Document Q&A":

    render_header(
        title="Document Q&A",
        subtitle=(
            "Explore healthcare knowledge through "
            "Retrieval-Augmented Generation."
        ),
        icon="💬",
    )

    render_document_qa()


elif selected_page == "Knowledge Base":

    render_header(
        title="Knowledge Base",
        subtitle=(
            "Explore the documents and vector database "
            "powering the BGIE™ knowledge assistant."
        ),
        icon="🗄️",
    )

    render_knowledge_base()


elif selected_page == "About Me":

    render_header(
        title="About Me",
        subtitle=(
            "Healthcare information management, clinical "
            "data analytics and intelligent technology."
        ),
        icon="👤",
    )

    render_about_me()


elif selected_page == "About the Project":

    render_header(
        title="About the Project",
        subtitle=(
            "Understanding the architecture, technologies "
            "and objectives behind this RAG application."
        ),
        icon="ℹ️",
    )

    render_about_project()


else:

    st.error(
        "The selected page could not be found."
    )


# ============================================================
# APPLICATION FOOTER
# ============================================================

render_footer()
