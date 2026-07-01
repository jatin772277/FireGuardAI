"""
cards.py

Reusable UI cards for FireGuard AI.
"""

import streamlit as st

# ==========================================================
# Section Header
# ==========================================================

def section_header(title: str, icon: str = ""):

    st.markdown(f"## {icon} {title}")


# ==========================================================
# Metric Card
# ==========================================================

def metric_card(
    title: str,
    value,
    delta=None,
    help_text=None
):

    st.metric(

        label=title,

        value=value,

        delta=delta,

        help=help_text

    )


# ==========================================================
# Fire Probability Card
# ==========================================================

def fire_probability_card(
    probability: float,
    label: str
):

    st.markdown("### 🔥 Fire Probability")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(

            "Probability",

            f"{probability*100:.2f}%"

        )

    with col2:

        st.metric(

            "Category",

            label

        )


# ==========================================================
# Burn Area Card
# ==========================================================

def burned_area_card(
    burned_pixels: float
):

    st.markdown("### 🌲 Predicted Burn Area")

    st.metric(

        "Burned Pixels",

        f"{burned_pixels:,.0f}"

    )


# ==========================================================
# Risk Card
# ==========================================================

def risk_card(risk: str):

    colors = {

        "No Fire": "🟢",

        "Low": "🟢",

        "Moderate": "🟡",

        "High": "🟠",

        "Extreme": "🔴"

    }

    emoji = colors.get(risk, "⚪")

    st.markdown("### ⚠ Risk Assessment")

    st.success(

        f"{emoji} {risk}"

    )


# ==========================================================
# Recommendation Card
# ==========================================================

def recommendation_card(
    recommendation: str
):

    st.markdown("### 📋 Recommendation")

    st.info(

        recommendation

    )


# ==========================================================
# Success Card
# ==========================================================

def success_card(text):

    st.success(text)


# ==========================================================
# Warning Card
# ==========================================================

def warning_card(text):

    st.warning(text)


# ==========================================================
# Error Card
# ==========================================================

def error_card(text):

    st.error(text)


# ==========================================================
# Information Card
# ==========================================================

def info_card(text):

    st.info(text)

# ==========================================================
# Resource Summary Card
# ==========================================================

def resource_summary_card(resources):

    st.markdown("### 🚒 Resource Summary")

    cols = st.columns(3)

    items = list(resources.items())

    for i, (name, value) in enumerate(items):

        with cols[i % 3]:

            st.metric(

                name.replace("_", " ").title(),

                value

            )


# ==========================================================
# Prediction Summary
# ==========================================================

def prediction_summary(

    probability,

    probability_label,

    burned_pixels,

    risk,

    recommendation

):

    fire_probability_card(

        probability,

        probability_label

    )

    st.divider()

    burned_area_card(

        burned_pixels

    )

    st.divider()

    risk_card(

        risk

    )

    st.divider()

    recommendation_card(

        recommendation

    )


# ==========================================================
# Empty State
# ==========================================================

def empty_prediction():

    st.info(

        "No prediction available yet."

    )


# ==========================================================
# Loading Spinner
# ==========================================================
def metric_box(
    title: str,
    value: str,
    icon: str = "📊"
):
    st.markdown(
        f"""
        <div style="
            background-color:#161B22;
            border:1px solid #30363D;
            border-radius:12px;
            padding:20px;
            text-align:center;
            height:160px;
        ">
            <div style="font-size:38px;">{icon}</div>
            <div style="
                font-size:30px;
                font-weight:700;
                color:#2EA043;
                margin-top:10px;
            ">
                {value}
            </div>
            <div style="
                color:#8B949E;
                margin-top:8px;
                font-size:16px;
            ">
                {title}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def feature_card(icon, title, description):

    st.markdown(
        f"""
<div style="border:2px solid red;padding:20px;">
<h3>{icon} {title}</h3>
<p>{description}</p>
</div>
""",
        unsafe_allow_html=True
    )


def tech_card(title: str):

    st.markdown(
        f"""
        <div style="
            background:#1C2128;
            border:1px solid #30363D;
            border-radius:10px;
            padding:12px;
            text-align:center;
            margin-bottom:10px;
            color:white;
            font-weight:600;
        ">
            {title}
        </div>
        """,
        unsafe_allow_html=True
    )


def status_badge(text: str, color: str):

    st.markdown(
        f"""
        <span style="
            background:{color};
            color:white;
            padding:6px 14px;
            border-radius:20px;
            font-size:14px;
            font-weight:600;
        ">
            {text}
        </span>
        """,
        unsafe_allow_html=True
    )


def resource_card(title, required, available, allocated):

    shortage = max(required - allocated, 0)

    st.markdown(
        f"""
        <div style="
            background:#161B22;
            border:1px solid #30363D;
            border-radius:12px;
            padding:18px;
            margin-bottom:12px;
        ">

        <h4>{title}</h4>

        <hr>

        <b>Required :</b> {required}<br>

        <b>Available :</b> {available}<br>

        <b>Allocated :</b> {allocated}<br>

        <b>Shortage :</b> {shortage}

        </div>
        """,
        unsafe_allow_html=True
    )

def loading_message():

    with st.spinner(

        "Running FireGuard AI..."

    ):

        pass

