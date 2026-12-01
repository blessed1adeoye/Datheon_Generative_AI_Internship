# task_4_streamlit_chatbot/streamlit_app.py

import streamlit as st

from interface.chatbot import get_ai_response


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="BGIE™ Healthcare AI Chatbot",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# CUSTOM STYLING
# =========================================================

st.markdown(
    """
    <style>
        .stApp {
            background: #f4f7fb;
        }

        .main-header {
            padding: 1.5rem;
            border-radius: 16px;
            background: linear-gradient(120deg, #102a43, #087e8b);
            color: white;
            margin-bottom: 1.5rem;
        }

        .main-header h1 {
            color: white;
            margin-bottom: 0.4rem;
        }

        .main-header p {
            color: #d9f3f4;
            font-size: 1rem;
            margin-bottom: 0;
        }

        .footer {
            text-align: center;
            color: #64748b;
            font-size: 0.85rem;
            padding: 1.5rem 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! Welcome to **BGIE™ Healthcare AI Chatbot**.\n\n"
                "I can assist with Health Information Management, "
                "healthcare data quality, information governance, "
                "clinical coding concepts and calculations.\n\n"
                "How can I help you today?"
            ),
        }
    ]


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🏥 BGIE™")
    st.caption("Healthcare AI Solutions")
    st.divider()

    st.markdown("### AI Capabilities")

    st.markdown(
        """
        - 🧮 Mathematical calculations
        - 📚 HIM knowledge search
        - 🏥 Healthcare information management
        - 📊 Healthcare data quality
        - 🔐 Information governance
        - 💬 General AI conversations
        """
    )

    st.divider()

    st.markdown("### About this Assistant")

    st.write(
        "An AI-powered healthcare assistant built with "
        "Python, Streamlit, LangChain and Google Gemini."
    )

    st.divider()

    st.markdown("### Developer")
    st.write("**Omobuwa Blessed Adeoye**")
    st.caption("Blessedera GlowTechies Innovative Enterprises™")

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Conversation cleared. How can I help you?",
            }
        ]
        st.rerun()


# =========================================================
# MAIN HEADER
# =========================================================

st.markdown(
    """
    <div class="main-header">
        <h1>BGIE™ Healthcare AI Chatbot</h1>
        <p>
            Intelligent assistance for Health Information Management,
            healthcare knowledge and everyday calculations.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# QUICK QUESTIONS
# =========================================================

st.markdown("### Explore what I can do")

suggestions = [
    "What is Health Information Management?",
    "What are the six dimensions of healthcare data quality?",
    "Explain information governance in healthcare.",
    "Calculate 15% of 240000.",
]

columns = st.columns(4)

for index, question in enumerate(suggestions):

    with columns[index]:

        if st.button(
            question,
            key=f"suggestion_{index}",
            use_container_width=True,
        ):
            st.session_state.pending_question = question
            st.rerun()


# =========================================================
# CHAT HISTORY
# =========================================================

st.divider()

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# =========================================================
# CHAT INPUT
# =========================================================

pending_question = st.session_state.pop("pending_question", None)

user_question = st.chat_input(
    "Ask a healthcare or general question..."
)

question = pending_question or user_question


# =========================================================
# AI RESPONSE
# =========================================================

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("BGIE AI is thinking..."):

            try:
                answer = get_ai_response(question)

            except Exception:
                st.error(
                    "The AI assistant could not process your request. "
                    "Please check the API configuration and try again."
                )
                answer = None

        if answer:

            st.markdown(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                }
            )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        <strong>BGIE™ Healthcare AI Chatbot</strong><br>
        Developed by Omobuwa Blessed Adeoye<br>
        Blessedera GlowTechies Innovative Enterprises™<br>
        Built with Python • Streamlit • LangChain • Google Gemini
    </div>
    """,
    unsafe_allow_html=True,
)
