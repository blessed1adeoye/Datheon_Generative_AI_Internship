
"""
BGIE™ HIM Knowledge Assistant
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

        /* ==================================================
           BRAND HEADER
        ================================================== */

        .nav-container {
            background: linear-gradient(
                115deg,
                #17152F 0%,
                #342477 48%,
                #5942B5 100%
            ) !important;

            padding: 22px 26px;
            border-radius: 18px;
            margin-bottom: 16px;

            border: 1px solid #4935A8;
            box-shadow: 0 8px 25px rgba(52, 36, 119, 0.16);
        }

        .nav-brand {
            color: #FFFFFF !important;
            font-size: 21px;
            font-weight: 850;
            letter-spacing: -0.4px;
            margin-bottom: 5px;
        }

        .nav-subtitle {
            color: #E1DBFF !important;
            font-size: 13px;
            margin-bottom: 0;
        }

        /* ==================================================
           NAVIGATION BAR
        ================================================== */

        div[role="radiogroup"] {
            display: flex !important;
            flex-wrap: wrap !important;
            gap: 8px !important;

            background: #FFFFFF !important;
            padding: 9px !important;

            border: 1px solid #E5E1F0 !important;
            border-radius: 13px !important;
        }

        /* All navigation items */
        div[role="radiogroup"] label {
            background: #F3F4F6 !important;
            color: #25233A !important;

            border: 1px solid #E5E7EB !important;
            border-radius: 9px !important;

            padding: 9px 16px !important;
            margin: 0 !important;

            transition: all 0.2s ease;
        }

        /* Navigation text */
        div[role="radiogroup"] label p,
        div[role="radiogroup"] label span {
            color: #25233A !important;
            font-size: 13px !important;
            font-weight: 650 !important;
        }

        /* Hover effect */
        div[role="radiogroup"] label:hover {
            background: #EDE9FE !important;
            border-color: #C4B5FD !important;
        }

        div[role="radiogroup"] label:hover p,
        div[role="radiogroup"] label:hover span {
            color: #4935A8 !important;
        }

        /* Active navigation item */
        div[role="radiogroup"] label:has(input:checked) {
            background: linear-gradient(
                110deg,
                #342477,
                #5942B5
            ) !important;

            border-color: #4935A8 !important;
            box-shadow: 0 3px 10px rgba(73, 53, 168, 0.18);
        }

        div[role="radiogroup"] label:has(input:checked) p,
        div[role="radiogroup"] label:has(input:checked) span {
            color: #FFFFFF !important;
        }

        /* Hide radio indicators */
        div[role="radiogroup"] label > div:first-child {
            display: none !important;
        }

        /* Navigation divider */
        hr {
            border-color: #E5E7EB !important;
            margin-top: 20px !important;
        }

        /* ==================================================
           RESPONSIVE DESIGN
        ================================================== */

        @media screen and (max-width: 768px) {
            .nav-container {
                padding: 17px;
                border-radius: 14px;
            }

            .nav-brand {
                font-size: 18px;
            }

            div[role="radiogroup"] {
                gap: 6px !important;
            }

            div[role="radiogroup"] label {
                padding: 8px 10px !important;
            }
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
