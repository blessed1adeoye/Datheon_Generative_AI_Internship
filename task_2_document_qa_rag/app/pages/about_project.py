
"""
BGIE™ HIM Knowledge Assistant
About the Project Page
"""

import streamlit as st

from app.site_content import (
    ABOUT_PROJECT_PAGE,
    TECHNOLOGIES,
)


def render_about_project():
    """Render the project overview, architecture and technology stack."""

    project = ABOUT_PROJECT_PAGE

    # Project overview
    st.markdown(f"### {project.get('eyebrow', 'ABOUT THE PROJECT')}")

    st.title(project.get("heading", "About the Project"))

    st.subheader(project.get("subheading", ""))

    st.write(project.get("overview", ""))

    st.caption(
        f"{project.get('internship', '')} | "
        f"{project.get('task', '')}"
    )

    st.divider()

    # Project objectives
    st.markdown("## 🎯 Project Objectives")

    objectives = project.get("objectives", [])

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.divider()

    # Application architecture
    st.markdown("## 🏗️ Application Architecture")

    architecture = project.get("architecture", [])

    for index, component in enumerate(architecture, start=1):
        with st.container(border=True):
            st.markdown(
                f"**{index}. {component.get('component', 'Component')}**"
            )
            st.caption(
                f"Technology: {component.get('technology', 'Not specified')}"
            )
            st.write(component.get("purpose", ""))

    st.divider()

    # Technology stack
    st.markdown("## 🧰 Technology Stack")

    columns = st.columns(2)

    for index, technology in enumerate(TECHNOLOGIES):
        with columns[index % 2]:
            st.markdown(f"- {technology}")

    st.divider()

    # Project limitations
    st.markdown("## ⚠️ Project Limitations")

    limitations = project.get("limitations", [])

    for limitation in limitations:
        st.markdown(f"- {limitation}")

    st.divider()

    # Healthcare relevance
    st.markdown("## 🏥 Healthcare and HIM Relevance")

    st.write(
        "The BGIE™ HIM Knowledge Assistant demonstrates how "
        "healthcare and Health Information Management documents can "
        "be processed, indexed and retrieved to support knowledge "
        "discovery and information access."
    )

    st.info(
        "This application is an educational and technical demonstration. "
        "Its responses depend on the documents available in the knowledge "
        "base and should not replace professional healthcare judgement."
    )
