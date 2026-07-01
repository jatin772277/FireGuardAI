"""
prediction.py

Wildfire Prediction Page
"""

import streamlit as st

from src.prediction_pipeline import FirePredictionPipeline

from frontend.components.forms import prediction_form

from frontend.components.cards import (
    prediction_summary,
    section_header
)

from frontend.components.tables import prediction_table

from frontend.components.charts import (
    prediction_dashboard
)

from frontend.helpers.session import (
    save_prediction
)


# ---------------------------------------------------------
# Load Model Once
# ---------------------------------------------------------

@st.cache_resource
def load_pipeline():

    return FirePredictionPipeline()


pipeline = load_pipeline()


# ---------------------------------------------------------
# Page
# ---------------------------------------------------------

def show():

    st.title("🔥 Wildfire Prediction")

    st.write(
        """
Predict wildfire occurrence, estimate burned area,
and assess wildfire risk using the trained
machine learning models.
"""
    )

    st.divider()

    # -----------------------------------------------------
    # User Input
    # -----------------------------------------------------

    input_df = prediction_form()

    if input_df is None:

        return

    # -----------------------------------------------------
    # Prediction
    # -----------------------------------------------------

    with st.spinner("Running FireGuard AI..."):

        result = pipeline.predict(input_df)

    save_prediction(result)

    row = result.iloc[0]

    st.success("Prediction Completed Successfully!")

    st.divider()

    # -----------------------------------------------------
    # Cards
    # -----------------------------------------------------

    section_header(

        "Prediction Results",

        "📊"

    )

    prediction_summary(

        row["fire_probability"],

        row["probability_label"],

        row["predicted_burned_pixels"],

        row["risk_level"],

        row["recommendation"]

    )

    st.divider()

    # -----------------------------------------------------
    # Charts
    # -----------------------------------------------------

    section_header(

        "Prediction Dashboard",

        "📈"

    )

    prediction_dashboard(

        row["fire_probability"],

        row["predicted_burned_pixels"],

        row["risk_level"]

    )

    st.divider()

    # -----------------------------------------------------
    # Prediction Table
    # -----------------------------------------------------

    section_header(

        "Prediction Table",

        "📄"

    )

    prediction_table(

        result

    )

    st.divider()

    # -----------------------------------------------------
    # Download
    # -----------------------------------------------------

    csv = result.to_csv(

        index=False

    ).encode(

        "utf-8"

    )

    st.download_button(

        label="⬇ Download Prediction",

        data=csv,

        file_name="prediction.csv",

        mime="text/csv"

    )