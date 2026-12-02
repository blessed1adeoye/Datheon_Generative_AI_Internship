
"""
BGIE HIM Knowledge Assistant
Horizontal Navigation Component
"""

import streamlit as st


NAV_ITEMS = [
    "Home",
    "Document Q&A",
    "Knowledge Base",
    "About Me",
    "About the Project",
]


def render_navbar():
    """Render the application's horizontal navigation bar."""

    st.markdown(
        """
        <style>
        /* Hide Streamlit's default sidebar */
        [data-testid="stSidebar"] {
            display: none;
        }

        /* Navigation container */
        .nav-container {
            background: linear-gradient(110deg, #102a43, #173f5f);
            padding: 16px 22px;
            border-radius: 14px;
            margin-bottom: 24px;
            box-shadow: 0 5px 18px rgba(0, 0, 0, 0.08);
        }

        /* Navigation branding */
        .nav-brand {
            color: #ffffff;
            font-size: 19px;
            font-weight: 750;
            letter-spacing: 0.3px;
            margin-bottom: 3px;
        }

        .nav-subtitle {
            color: #cbd5e1;
            font-size: 12px;
            margin-bottom: 12px;
        }

        /* Navigation radio buttons */
        div[role="radiogroup"] {
            gap: 8px;
            flex-wrap: wrap;
        }

        div[role="radiogroup"] label {
            background: rgba(255, 255, 255, 0.10);
            border: 1px solid rgba(255, 255, 255, 0.15);
            border-radius: 8px;
            padding: 7px 14px;
            transition: all 0.2s ease;
        }

        div[role="radiogroup"] label:hover {
            background: rgba(255, 255, 255, 0.20);
        }

        div[role="radiogroup"] label p {
            color: white !important;
            font-size: 13px;
            font-weight: 600;
        }

        div[role="radiogroup"] label:has(input:checked) {
            background: #ffffff;
            border-color: #ffffff;
        }

        div[role="radiogroup"] label:has(input:checked) p {
            color: #102a43 !important;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="nav-container">
            <div class="nav-brand">
                🧠 BGIE™ HIM Knowledge Assistant
            </div>
            <div class="nav-subtitle">
                Intelligent Healthcare Knowledge and Document Question Answering
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    selected_page = st.radio(
        "Main navigation",
        NAV_ITEMS,
        horizontal=True,
        label_visibility="collapsed",
        key="top_navigation",
    )

    st.markdown("---")

    return selected_page
