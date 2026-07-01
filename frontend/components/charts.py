"""
charts.py

Reusable chart components for FireGuard AI.
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from frontend.helpers.constants import PLOT_FILES


# ==========================================================
# Display Saved Plot
# ==========================================================

def show_saved_plot(title, path):

    st.subheader(title)

    path = Path(path)

    if path.exists():

        st.image(
            str(path),
            use_container_width=True
        )

    else:

        st.warning(
            f"Plot not found:\n{path}"
        )


# ==========================================================
# Show All Model Evaluation Plots
# ==========================================================

def show_all_plots():

    st.header("📈 Model Evaluation")

    for title, path in PLOT_FILES.items():

        show_saved_plot(
            title,
            path
        )


# ==========================================================
# Fire Probability Gauge
# ==========================================================

def fire_probability_gauge(probability):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=probability * 100,

            title={"text": "Fire Probability (%)"},

            gauge={

                "axis": {

                    "range": [0, 100]

                },

                "bar": {

                    "color": "red"

                },

                "steps": [

                    {

                        "range": [0, 30],

                        "color": "green"

                    },

                    {

                        "range": [30, 60],

                        "color": "yellow"

                    },

                    {

                        "range": [60, 80],

                        "color": "orange"

                    },

                    {

                        "range": [80, 100],

                        "color": "red"

                    }

                ]

            }

        )

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# Burned Pixels Chart
# ==========================================================

def burned_pixels_chart(burned_pixels):

    df = pd.DataFrame({

        "Category": [

            "Predicted Burned Pixels"

        ],

        "Pixels": [

            burned_pixels

        ]

    })

    fig = px.bar(

        df,

        x="Category",

        y="Pixels",

        title="Predicted Burned Pixels"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# Resource Allocation Chart
# ==========================================================

def resource_chart(resources):

    df = pd.DataFrame({

        "Resource": list(resources.keys()),

        "Allocated": list(resources.values())

    })

    fig = px.bar(

        df,

        x="Resource",

        y="Allocated",

        title="Allocated Resources"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# Resource Utilization
# ==========================================================

def utilization_chart(report):

    rows = []

    for resource, info in report.items():

        if resource == "recommendations":

            continue

        rows.append({

            "Resource":

                resource.replace("_", " ").title(),

            "Required":

                info["required"],

            "Allocated":

                info["allocated"]

        })

    df = pd.DataFrame(rows)

    fig = go.Figure()

    fig.add_bar(

        x=df["Resource"],

        y=df["Required"],

        name="Required"

    )

    fig.add_bar(

        x=df["Resource"],

        y=df["Allocated"],

        name="Allocated"

    )

    fig.update_layout(

        barmode="group",

        title="Required vs Allocated Resources"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# Risk Distribution
# ==========================================================

def risk_distribution(risk):

    df = pd.DataFrame({

        "Risk":[risk],

        "Count":[1]

    })

    fig = px.pie(

        df,

        names="Risk",

        values="Count",

        title="Predicted Risk"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# ==========================================================
# Prediction Dashboard
# ==========================================================

def prediction_dashboard(

    probability,

    burned_pixels,

    risk

):

    col1, col2 = st.columns(2)

    with col1:

        fire_probability_gauge(

            probability

        )

    with col2:

        burned_pixels_chart(

            burned_pixels

        )

    st.divider()

    risk_distribution(

        risk

    )


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    st.set_page_config(

        layout="wide"

    )

    prediction_dashboard(

        0.91,

        2870,

        "High"

    )

    st.divider()

    resource_chart({

        "Fire Trucks":7,

        "Fire Fighters":35,

        "Drones":4,

        "Helicopters":3,

        "Ambulances":2,

        "Control Teams":5

    })

    st.divider()

    show_all_plots()