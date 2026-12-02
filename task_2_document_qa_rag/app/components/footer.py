
"""
BGIE HIM Knowledge Assistant
Reusable Application Footer
"""

import streamlit as st


def render_footer():
    """Display the shared application footer."""

    st.markdown(
        """
        <style>
        .app-footer {
            margin-top: 55px;
            padding: 22px 10px;
            border-top: 1px solid #dce4ec;
            text-align: center;
            color: #627d98;
            font-size: 13px;
            line-height: 1.8;
        }

        .app-footer strong {
            color: #243b53;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="app-footer">
            <strong>BGIE™ HIM Knowledge Assistant</strong><br>
            Developed by Omobuwa Blessed Adeoye<br>
            Blessedera GlowTechies Innovative Enterprises™<br>
            <span>
                AI-powered document question answering and healthcare knowledge support.
            </span>
            <br>
            <small>
                Educational and informational use only. Not a substitute for
                professional medical judgement.
            </small>
        </div>
        """,
        unsafe_allow_html=True,
    )
