"""
decision_support.py

Decision Support Dashboard
"""

import streamlit as st

from src.resource_allocator import (
    ResourceAllocation,
    decision_support
)

from frontend.components.forms import resource_form

from frontend.components.tables import (
    resource_table,
    recommendation_table
)

from frontend.components.cards import (
    section_header,
    prediction_summary
)

from frontend.components.charts import (
    utilization_chart
)

from frontend.helpers.session import (
    prediction_exists,
    save_resource_report
)


def show():

    st.title("🚒 Decision Support System")

    st.write(
        """
Allocate emergency resources intelligently
based on wildfire prediction.
"""
    )

    st.divider()

    # -----------------------------------------------------
    # Check Prediction
    # -----------------------------------------------------

    if not prediction_exists():

        st.warning(
            "Please perform wildfire prediction first."
        )

        return

    probability = st.session_state.get("fire_probability")

    probability_label = st.session_state.get("probability_label")

    burned_pixels = st.session_state.get("burned_pixels")

    risk = st.session_state.get("risk_level")

    recommendation = st.session_state.get("recommendation")

    # -----------------------------------------------------
    # Prediction Summary
    # -----------------------------------------------------

    section_header(
        "Prediction Summary",
        "🔥"
    )

    prediction_summary(
        probability,
        probability_label,
        burned_pixels,
        risk,
        recommendation
    )

    st.divider()

    # -----------------------------------------------------
    # Available Resources
    # -----------------------------------------------------

    section_header(
        "Available Resources",
        "🚒"
    )

    resources = resource_form()

    if resources is None:

        return

    available = ResourceAllocation(

        fire_trucks=resources["fire_trucks"],

        fire_fighters=resources["fire_fighters"],

        drones=resources["drones"],

        helicopters=resources["helicopters"],

        ambulances=resources["ambulances"],

        control_teams=resources["control_teams"]

    )

    with st.spinner(
        "Allocating Resources..."
    ):

        report = decision_support(

        fire_probability=probability,

        burned_pixels=burned_pixels,

        risk_level=risk,

        available_resources=available

    )

    save_resource_report(report)

    st.success(
        "Resources Allocated Successfully!"
    )

    st.divider()

    # -----------------------------------------------------
    # Deployment Summary
    # -----------------------------------------------------

    section_header(
        "Deployment Summary",
        "📋"
    )

    allocation = report["allocation"]
    if allocation is None:
        st.error("Resource allocation report could not be generated.")
        return
    
    resource_table(allocation)

    st.divider()

    # -----------------------------------------------------
    # Resource Utilization
    # -----------------------------------------------------

    section_header(
        "Resource Utilization",
        "📊"
    )

    utilization_chart(allocation)

    st.divider()

    # -----------------------------------------------------
    # Safety Recommendations
    # -----------------------------------------------------

    section_header(
        "Safety Recommendations",
        "🛡"
    )

    recommendation_table(

        allocation["recommendations"]

    )

    st.divider()

    # -----------------------------------------------------
    # Action Plan
    # -----------------------------------------------------

    section_header(
        "Emergency Action Plan",
        "🚨"
    )

    for step in report["action_plan"]:

        st.success(step)

    st.divider()

    # -----------------------------------------------------
    # Download
    # -----------------------------------------------------

    st.download_button(

        "⬇ Download Decision Report",

        str(report),

        file_name="decision_report.txt"

    )