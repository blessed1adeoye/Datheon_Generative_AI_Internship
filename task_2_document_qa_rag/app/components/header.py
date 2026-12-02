
"""
BGIE HIM Knowledge Assistant
Reusable Page Header Component
"""

import streamlit as st


def render_header(title: str, subtitle: str, icon: str = "🧠"):
    """Display a consistent header across application pages."""

    st.markdown(
        """
        <style>
        .page-header {
            padding: 25px 28px;
            margin: 8px 0 25px 0;
            background: linear-gradient(110deg, #eaf2f8, #f4f8fb);
            border-left: 5px solid #1d6fa5;
            border-radius: 12px;
        }

        .page-header h1 {
            color: #102a43;
            font-size: 30px;
            font-weight: 750;
            margin: 0 0 8px 0;
        }

        .page-header p {
            color: #486581;
            font-size: 15px;
            margin: 0;
            line-height: 1.6;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="page-header">
            <h1>{icon} {title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
