"""
tables.py

Reusable tables for FireGuard AI.
"""

import pandas as pd
import streamlit as st


# ==========================================================
# Generic DataFrame Table
# ==========================================================

def dataframe_table(df: pd.DataFrame, title=None):
    """
    Display a dataframe.
    """

    if title:
        st.subheader(title)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================================
# Prediction Summary Table
# ==========================================================

def prediction_table(result_df):
    """
    Display prediction summary.
    """

    st.subheader("🔥 Prediction Summary")

    columns = [

        "fire_probability",

        "probability_label",

        "fire_occurrence",

        "predicted_burned_pixels",

        "risk_level",

        "recommendation"

    ]

    available = [

        col for col in columns

        if col in result_df.columns

    ]

    st.dataframe(

        result_df[available],

        use_container_width=True,

        hide_index=True

    )


# ==========================================================
# Resource Allocation Table
# ==========================================================

def resource_table(resource_report):
    """
    Display resource allocation.
    """

    st.subheader("🚒 Resource Allocation")

    rows = []

    for resource, info in resource_report.items():

        if resource == "recommendations":
            continue

        rows.append({

            "Resource":
                resource.replace("_", " ").title(),

            "Required":
                info["required"],

            "Available":
                info["available"],

            "Allocated":
                info["allocated"],

            "Shortage":
                info["shortage"],

            "Status":
                info["status"]

        })

    df = pd.DataFrame(rows)

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )


# ==========================================================
# Recommendations Table
# ==========================================================

def recommendation_table(recommendations):
    """
    Display recommendation list.
    """

    st.subheader("🛡 Safety Recommendations")

    for rec in recommendations:

        st.success(rec)


# ==========================================================
# Metrics Table
# ==========================================================

def metrics_table(metrics: dict, title="Metrics"):
    """
    Display evaluation metrics.
    """

    st.subheader(title)

    df = pd.DataFrame(

        metrics.items(),

        columns=[

            "Metric",

            "Value"

        ]

    )

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )


# ==========================================================
# Feature Importance Table
# ==========================================================

def feature_importance_table(df):
    """
    Display feature importance dataframe.
    """

    st.subheader("📈 Feature Importance")

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    st.set_page_config(

        layout="wide"

    )

    sample_prediction = pd.DataFrame({

        "fire_probability":[0.94],

        "probability_label":["Very High"],

        "fire_occurrence":[1],

        "predicted_burned_pixels":[2740],

        "risk_level":["High"],

        "recommendation":[

            "Deploy firefighting resources immediately."

        ]

    })

    prediction_table(

        sample_prediction

    )

    report = {

        "fire_trucks":{

            "required":7,

            "available":5,

            "allocated":5,

            "shortage":2,

            "status":"Insufficient"

        },

        "fire_fighters":{

            "required":37,

            "available":30,

            "allocated":30,

            "shortage":7,

            "status":"Insufficient"

        },

        "drones":{

            "required":5,

            "available":2,

            "allocated":4,

            "shortage":1,

            "status":"Substituted"

        },

        "helicopters":{

            "required":3,

            "available":6,

            "allocated":5,

            "shortage":0,

            "status":"Substituted"

        },

        "ambulances":{

            "required":3,

            "available":2,

            "allocated":2,

            "shortage":1,

            "status":"Insufficient"

        },

        "control_teams":{

            "required":5,

            "available":4,

            "allocated":4,

            "shortage":1,

            "status":"Insufficient"

        },

        "recommendations":[

            "Request additional fire trucks.",

            "Use helicopters to compensate for drones."

        ]

    }

    st.divider()

    resource_table(report)

    st.divider()

    recommendation_table(

        report["recommendations"]

    )

    st.divider()

    metrics_table({

        "Accuracy":0.94,

        "ROC AUC":0.924,

        "Precision":0.83,

        "Recall":0.79

    })