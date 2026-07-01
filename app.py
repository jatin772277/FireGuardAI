"""
app.py

Main entry point for FireGuard AI
"""

import streamlit as st

# ==========================================================
# Page Configuration
# (Must be the first Streamlit command)
# ==========================================================

st.set_page_config(
    page_title="FireGuard AI",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)
from pathlib import Path

def load_css():

    css_file = Path("frontend/styles/main.css")

    with open(css_file) as f:

        st.markdown(

            f"<style>{f.read()}</style>",

            unsafe_allow_html=True

        )

load_css()
# ==========================================================
# Imports
# ==========================================================

from frontend.helpers.session import initialize_session

from frontend.components.sidebar import render_sidebar

from frontend.pages import (
    home,
    prediction,
    decision_support,
    visualizations,
    about
)

# ==========================================================
# Initialize Session State
# ==========================================================

initialize_session()

# ==========================================================
# Sidebar
# ==========================================================

selected_page = render_sidebar()

# ==========================================================
# Routing
# ==========================================================

PAGE_ROUTES = {

    "🏠 Home": home.show,

    "🔥 Prediction": prediction.show,

    "🚒 Decision Support": decision_support.show,

    "📊 Visualizations": visualizations.show,

    "ℹ️ About": about.show

}

PAGE_ROUTES.get(
    selected_page,
    home.show
)()