"""
visualizations.py

Model Evaluation and Prediction Dashboard
"""

import streamlit as st

from frontend.components.cards import section_header
from frontend.components.charts import (
    show_saved_plot,
    prediction_dashboard,
    utilization_chart
)

from frontend.helpers.constants import PLOT_FILES
from frontend.helpers.session import (
    prediction_exists,
    resource_exists
)


def show():

    st.title("📊 Visualizations")

    st.write(
        """
Explore model evaluation results,
prediction analytics,
and resource utilization.
"""
    )

    st.divider()

    # =====================================================
    # Live Prediction Dashboard
    # =====================================================

    if prediction_exists():

        section_header(
            "Live Prediction Dashboard",
            "🔥"
        )

        prediction_dashboard(

            st.session_state.fire_probability,

            st.session_state.burned_pixels,

            st.session_state.risk_level

        )

        st.divider()

    # =====================================================
    # Resource Dashboard
    # =====================================================

    if resource_exists():

        section_header(
            "Resource Utilization",
            "🚒"
        )

        allocation = st.session_state.resource_report["allocation"]

        utilization_chart(
            allocation
        )

        st.divider()

    # =====================================================
    # Classification Evaluation
    # =====================================================

    section_header(
        "Classification Evaluation",
        "🎯"
    )

    col1, col2 = st.columns(2)

    with col1:

        show_saved_plot(

            "Confusion Matrix",

            PLOT_FILES["Confusion Matrix"]

        )

        show_saved_plot(

            "ROC Curve",

            PLOT_FILES["ROC Curve"]

        )

    with col2:

        show_saved_plot(

            "Precision Recall Curve",

            PLOT_FILES["Precision Recall Curve"]

        )

        show_saved_plot(

            "Classification Feature Importance",

            PLOT_FILES["Classification Feature Importance"]

        )

    st.divider()

    # =====================================================
    # Regression Evaluation
    # =====================================================

    section_header(
        "Regression Evaluation",
        "🌲"
    )

    col1, col2 = st.columns(2)

    with col1:

        show_saved_plot(

            "Actual vs Predicted",

            PLOT_FILES["Actual vs Predicted"]

        )

        show_saved_plot(

            "Residual Plot",

            PLOT_FILES["Residual Plot"]

        )

    with col2:

        show_saved_plot(

            "Regression Feature Importance",

            PLOT_FILES["Regression Feature Importance"]

        )

    st.divider()

    # =====================================================
    # Footer
    # =====================================================

    st.success(
        "All evaluation plots are generated from the trained FireGuard AI models."
    )