"""
about.py

About FireGuard AI
"""

from pathlib import Path

import streamlit as st

from frontend.helpers.constants import (
    PROJECT_NAME,
    PROJECT_TAGLINE,
    LOGO
)


def show():

    # ======================================================
    # Header
    # ======================================================

    col1, col2 = st.columns([1,4])

    with col1:

        if Path(LOGO).exists():

            st.image(
                str(LOGO),
                width=120
            )

    with col2:

        st.title(PROJECT_NAME)

        st.subheader(PROJECT_TAGLINE)

    st.divider()

    # ======================================================
    # Project
    # ======================================================

    st.header("🌍 Project Overview")

    st.write("""
FireGuard AI is an AI-powered Wildfire Prediction and Decision Support
System developed to assist forest departments in predicting wildfire
occurrence, estimating burned area, assessing wildfire risk,
and recommending emergency resource deployment.

The application integrates Machine Learning,
Feature Engineering, Risk Assessment,
and Decision Support into a single interactive dashboard.
""")

    st.divider()

    # ======================================================
    # Dataset
    # ======================================================

    st.header("📂 Dataset")

    col1, col2 = st.columns(2)

    with col1:

        st.success("NASA FIRMS Fire Dataset")

        st.success("ERA5 Weather Data")

    with col2:

        st.success("MODIS Vegetation")

        st.success("SRTM DEM Elevation")

    st.divider()

    # ======================================================
    # Models
    # ======================================================

    st.header("🧠 Machine Learning Models")

    st.markdown("""

- **XGBoost Classifier**
    - Predict wildfire occurrence.

- **XGBoost Regressor**
    - Estimate burned area.

- **Random Forest**
    - Baseline comparison model.

""")

    st.divider()

    # ======================================================
    # Workflow
    # ======================================================

    st.header("⚙ Project Workflow")

    workflow = """

NASA FIRMS Dataset

↓

Data Cleaning

↓

Feature Engineering

↓

Classification

↓

Regression

↓

Risk Assessment

↓

Decision Support

↓

Resource Allocation

↓

Interactive Dashboard

"""

    st.code(

        workflow,

        language="text"

    )

    st.divider()

    # ======================================================
    # Technologies
    # ======================================================

    st.header("💻 Technologies")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:

        st.info("Python")

        st.info("Pandas")

        st.info("NumPy")

        st.info("Scikit-Learn")

    with tech2:

        st.info("XGBoost")

        st.info("Plotly")

        st.info("Matplotlib")

        st.info("Joblib")

    with tech3:

        st.info("Streamlit")

        st.info("Git")

        st.info("GitHub")

        st.info("VS Code")

    st.divider()

    # ======================================================
    # Features
    # ======================================================

    st.header("🚀 Key Features")

    st.markdown("""

✅ Wildfire Prediction

✅ Burned Area Estimation

✅ Risk Assessment

✅ Intelligent Resource Allocation

✅ Resource Substitution

✅ Emergency Action Planning

✅ Interactive Dashboard

✅ Downloadable Reports

""")

    st.divider()

    # ======================================================
    # Developer
    # ======================================================

    st.header("👨‍💻 Developer")

    st.markdown("""

**Jatin Baghel**

B.Tech CSE (Data Science)

Indian Institute of Information Technology Nagpur

""")

    st.divider()

    # ======================================================
    # Footer
    # ======================================================

    st.success(
        "🔥 FireGuard AI © 2026"
    )