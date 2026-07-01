"""
sidebar.py

Reusable sidebar component.
"""

from pathlib import Path
import streamlit as st


def render_sidebar():

    with st.sidebar:

        # -----------------------------------------------------
        # Logo
        # -----------------------------------------------------

        BASE_DIR = Path(__file__).resolve().parent.parent.parent

        logo = BASE_DIR / "assets" / "logo.png"

        if logo.exists():

            st.image(str(logo), use_container_width=True)

        # -----------------------------------------------------
        # Title
        # -----------------------------------------------------

        st.title("🔥 FireGuard AI")

        st.caption(
            "Wildfire Prediction & Decision Support System"
        )

        st.markdown("---")

        # -----------------------------------------------------
        # Navigation
        # -----------------------------------------------------

        selected_page = st.radio(

            "Navigation",

            [

                "🏠 Home",

                "🔥 Prediction",

                "🚒 Decision Support",

                "📊 Visualizations",

                "ℹ️ About"

            ]

        )

        st.markdown("---")

        # -----------------------------------------------------
        # Backend Status
        # -----------------------------------------------------

        st.subheader("🤖 Backend Status")

        st.success("Feature Engineering")

        st.success("Prediction Pipeline")

        st.success("Resource Allocation")

        st.success("Decision Support")

        st.markdown("---")

        # -----------------------------------------------------
        # Models
        # -----------------------------------------------------

        st.subheader("🧠 Models")

        st.write("• XGBoost Classifier")

        st.write("• XGBoost Regressor")

        st.write("• Random Forest (Baseline)")

        st.markdown("---")

        # -----------------------------------------------------
        # Dataset
        # -----------------------------------------------------

        st.subheader("📂 Dataset")

        st.write("Source : NASA FIRMS")

        st.write("Weather : ERA5")

        st.write("Terrain : DEM")

        st.write("Vegetation : MODIS")

        st.markdown("---")

        # -----------------------------------------------------
        # Version
        # -----------------------------------------------------

        st.subheader("ℹ️ Project")

        st.write("Version : 1.0")

        st.write("Institute : IIIT Nagpur")

        st.write("B.Tech Project")

        st.markdown("---")

        st.caption("© FireGuard AI")

    return selected_page