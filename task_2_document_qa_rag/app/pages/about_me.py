
"""
BGIE™ HIM Knowledge Assistant
About Me Page

All profile information, professional experience,
organisational affiliations, specialisations and
website copy are retrieved from app/site_content.py.
"""

import streamlit as st

from app.site_content import ABOUT_PAGE


def render_about_me():
    """Render the developer's professional About Me page."""

    # ========================================================
    # PAGE HEADER
    # ========================================================

    st.markdown(
        f"""
        <div class="page-eyebrow">
            {ABOUT_PAGE["eyebrow"]}
        </div>

        <h1>{ABOUT_PAGE["heading"]}</h1>

        <p class="page-subtitle">
            {ABOUT_PAGE["subheading"]}
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    profile = ABOUT_PAGE["profile"]

    # ========================================================
    # PROFILE SECTION
    # ========================================================

    st.markdown(
        f"### {ABOUT_PAGE['section_headings']['profile']}"
    )

    profile_col, details_col = st.columns([1, 2])

    with profile_col:

        image_path = profile["profile_image"]

        try:
            st.image(
                f"static/{image_path}",
                use_container_width=True,
            )

        except Exception:

            st.markdown(
                """
                <div class="profile-placeholder">
                    <span>👤</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with details_col:

        st.markdown(
            f"## {profile['name']}"
        )

        st.markdown(
            f"**{profile['professional_title']}**"
        )

        st.write(
            profile["short_bio"]
        )

        st.markdown(
            f"📍 {profile['location']}"
        )

        st.markdown(
            f"**Technology Organisation:** "
            f"{profile['organisation']}"
        )

        st.markdown(
            f"**Healthcare Employer:** "
            f"{profile['employer']}"
        )

        link_col1, link_col2 = st.columns(2)

        with link_col1:

            st.link_button(
                "LinkedIn",
                profile["linkedin"],
                use_container_width=True,
            )

        with link_col2:

            st.link_button(
                "GitHub",
                profile["github"],
                use_container_width=True,
            )

    st.divider()

    # ========================================================
    # PROFESSIONAL SUMMARY
    # ========================================================

    st.markdown(
        "### Professional Summary"
    )

    st.write(
        profile["professional_summary"]
    )

    st.divider()

    # ========================================================
    # PROFESSIONAL EXPERIENCE
    # ========================================================

    st.markdown(
        f"### {ABOUT_PAGE['section_headings']['experience']}"
    )

    st.caption(
        ABOUT_PAGE["section_eyebrows"]["experience"]
    )

    for experience in ABOUT_PAGE["experience"]:

        with st.container(border=True):

            st.markdown(
                f"#### {experience['position']}"
            )

            st.markdown(
                f"**{experience['organisation']}**"
            )

            st.caption(
                f"📍 {experience['location']}"
            )

            date_text = experience["start_date"]

            if experience.get("end_date"):

                date_text += (
                    f" — {experience['end_date']}"
                )

            else:

                date_text += " — Present"

            st.caption(
                f"📅 {date_text}"
            )

            st.write(
                experience["description"]
            )

    st.divider()

    # ========================================================
    # PROFESSIONAL SPECIALISATIONS
    # ========================================================

    st.markdown(
        f"### {ABOUT_PAGE['section_headings']['specialisations']}"
    )

    st.caption(
        ABOUT_PAGE["section_descriptions"]["specialisations"]
    )

    specialisations = ABOUT_PAGE["specialisations"]

    columns = st.columns(2)

    for index, specialisation in enumerate(specialisations):

        with columns[index % 2]:

            with st.container(border=True):

                st.markdown(
                    f"#### {specialisation['title']}"
                )

                st.write(
                    specialisation["description"]
                )

    st.divider()

    # ========================================================
    # PROFESSIONAL INTERESTS
    # ========================================================

    st.markdown(
        f"### {ABOUT_PAGE['section_headings']['interests']}"
    )

    st.caption(
        ABOUT_PAGE["section_eyebrows"]["interests"]
    )

    interest_columns = st.columns(3)

    for index, interest in enumerate(ABOUT_PAGE["interests"]):

        with interest_columns[index % 3]:

            st.markdown(
                f"• {interest}"
            )

    st.divider()

    # ========================================================
    # PROFESSIONAL VISION
    # ========================================================

    st.markdown(
        f"### {ABOUT_PAGE['vision_heading']}"
    )

    st.caption(
        ABOUT_PAGE["section_eyebrows"]["vision"]
    )

    st.write(
        ABOUT_PAGE["vision"]
    )

    st.divider()

    # ========================================================
    # ORGANISATIONS AND PROFESSIONAL AFFILIATIONS
    # ========================================================

    st.markdown(
        f"### {ABOUT_PAGE['section_headings']['organisations']}"
    )

    st.caption(
        ABOUT_PAGE["section_eyebrows"]["organisation"]
    )

    st.write(
        ABOUT_PAGE["organisation_description"]
    )

    organisations = ABOUT_PAGE["organisations"]

    organisation_columns = st.columns(2)

    for index, organisation in enumerate(organisations):

        with organisation_columns[index % 2]:

            with st.container(border=True):

                st.markdown(
                    f"#### {organisation['name']}"
                )

                st.caption(
                    organisation["category"]
                )

                st.markdown(
                    f"**Role:** {organisation['role']}"
                )

                if organisation.get("location"):

                    st.markdown(
                        f"📍 {organisation['location']}"
                    )

                if organisation.get("start_date"):

                    st.markdown(
                        f"📅 Since {organisation['start_date']}"
                    )

                st.write(
                    organisation["description"]
                )

    st.divider()

    # ========================================================
    # PAGE CLOSING
    # ========================================================

    st.markdown(
        """
        <div class="about-closing">
            <p>
                Healthcare Knowledge.
                Data Intelligence.
                Innovative Technology.
            </p>
            <span>
                BGIE™ HIM Knowledge Assistant
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )




# https://bgie-him-knowledge-assistant.streamlit.app/