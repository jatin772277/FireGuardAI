"""
home.py

FireGuard AI Home Dashboard
"""

from pathlib import Path

import streamlit as st

from frontend.helpers.constants import (
    PROJECT_NAME,
    PROJECT_TAGLINE,
    LOGO,
    HOME_BANNER
)

from frontend.components.cards import (
    metric_box,
    feature_card,
    tech_card
)


def show():

    # =====================================================
    # Hero Section
    # =====================================================

    left, right = st.columns([1, 4])

    with left:

        if Path(LOGO).exists():
            st.image(str(LOGO), width=130)

    with right:

        st.title(PROJECT_NAME)

        st.markdown(f"### {PROJECT_TAGLINE}")

        st.write(
            """
Predict wildfire occurrence, estimate burned area,
assess wildfire risk and intelligently allocate
resources using Machine Learning.
"""
        )

    if Path(HOME_BANNER).exists():

        st.image(
            str(HOME_BANNER),
            use_container_width=True
        )

    st.divider()

    # =====================================================
    # Dashboard
    # =====================================================

    st.subheader("📊 Dashboard Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_box(
            "Accuracy",
            "98.2%",
            "🎯"
        )

    with c2:
        metric_box(
            "Features",
            "28",
            "📊"
        )

    with c3:
        metric_box(
            "Models",
            "3",
            "🧠"
        )

    with c4:
        metric_box(
            "Datasets",
            "4",
            "🌍"
        )

    st.divider()

    # =====================================================
    # Features
    # =====================================================

    st.subheader("🚀 Key Features")

    r1, r2 = st.columns(2)

    with r1:

        feature_card(
            "🔥",
            "Wildfire Prediction",
            "Predict wildfire occurrence using an XGBoost classifier."
        )

        feature_card(
            "🌲",
            "Burned Area Estimation",
            "Estimate next month's burned area using regression."
        )

        feature_card(
            "⚠",
            "Risk Assessment",
            "Automatically classify wildfire risk levels."
        )

    with r2:

        feature_card(
            "🚒",
            "Decision Support",
            "Generate emergency response plans automatically."
        )

        feature_card(
            "🛰",
            "Resource Allocation",
            "Allocate available resources intelligently."
        )

        feature_card(
            "📊",
            "Analytics Dashboard",
            "Interactive charts and model evaluation."
        )

    st.divider()

    # =====================================================
    # Workflow
    # =====================================================

    st.subheader("⚙ Workflow")

    st.code(
"""
NASA FIRMS
      │
      ▼
Feature Engineering
      │
      ▼
Prediction Pipeline
      │
      ▼
Risk Assessment
      │
      ▼
Decision Support
      │
      ▼
Resource Allocation
""",
        language="text"
    )

    st.divider()

    # =====================================================
    # Technology
    # =====================================================

    st.subheader("💻 Technology Stack")

    c1, c2, c3 = st.columns(3)

    with c1:

        tech_card("Python")

        tech_card("Pandas")

        tech_card("NumPy")

        tech_card("Scikit-Learn")

    with c2:

        tech_card("XGBoost")

        tech_card("Plotly")

        tech_card("Matplotlib")

        tech_card("Joblib")

    with c3:

        tech_card("Streamlit")

        tech_card("Git")

        tech_card("GitHub")

        tech_card("VS Code")

    st.divider()

    st.caption(
        "🔥 FireGuard AI • AI Powered Wildfire Prediction & Decision Support System"
    )