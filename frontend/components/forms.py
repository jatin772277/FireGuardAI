"""
forms.py

Reusable forms for FireGuard AI.
"""

import streamlit as st
import pandas as pd


# ==========================================================
# Prediction Form
# ==========================================================

def prediction_form():
    """
    Collect user inputs required for prediction.

    Returns
    -------
    pandas.DataFrame or None
    """

    st.subheader("🔥 Wildfire Prediction Input")

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            zone_lat = st.number_input(
                "Latitude",
                value=-5.5,
                format="%.4f"
            )

            zone_lon = st.number_input(
                "Longitude",
                value=-47.0,
                format="%.4f"
            )

            month_num = st.slider(
                "Month",
                1,
                12,
                1
            )

            fire_count = st.number_input(
                "Fire Count",
                min_value=0,
                value=5
            )

            avg_frp = st.number_input(
                "Average FRP",
                min_value=0.0,
                value=15.0
            )

            max_frp = st.number_input(
                "Maximum FRP",
                min_value=0.0,
                value=25.0
            )

            avg_brightness = st.number_input(
                "Average Brightness",
                min_value=0.0,
                value=320.0
            )

            burned_pixels = st.number_input(
                "Burned Pixels",
                min_value=0.0,
                value=0.0
            )

        with col2:

            elevation = st.number_input(
                "Elevation",
                value=350.0
            )

            vegetation = st.slider(
                "Vegetation Index",
                0,
                100,
                70
            )

            slope = st.number_input(
                "Slope",
                value=10.0
            )

            temperature = st.number_input(
                "Temperature (°C)",
                value=30.0
            )

            precipitation = st.number_input(
                "Precipitation",
                value=5.0
            )

            wind_speed = st.number_input(
                "Wind Speed",
                value=12.0
            )

            relative_humidity = st.slider(
                "Relative Humidity",
                0,
                100,
                45
            )

        submitted = st.form_submit_button(
            "🚀 Predict Wildfire"
        )

    if not submitted:
        return None

    data = pd.DataFrame({

        "zone_lat":[zone_lat],
        "zone_lon":[zone_lon],
        "month_num":[month_num],
        "fire_count":[fire_count],
        "avg_frp":[avg_frp],
        "max_frp":[max_frp],
        "avg_brightness":[avg_brightness],
        "burned_pixels":[burned_pixels],
        "elevation":[elevation],
        "vegetation":[vegetation],
        "slope":[slope],
        "temperature":[temperature],
        "precipitation":[precipitation],
        "wind_speed":[wind_speed],
        "relative_humidity":[relative_humidity],

        # Lag features
        "prev_fire_count":[0],
        "prev_avg_frp":[0],
        "prev_burned_pixels":[0]

    })

    return data


# ==========================================================
# Resource Availability Form
# ==========================================================

def resource_form():
    """
    Collect available resources.
    """

    st.subheader("🚒 Available Resources")

    with st.form("resource_form"):

        col1, col2 = st.columns(2)

        with col1:

            fire_trucks = st.number_input(
                "Fire Trucks",
                min_value=0,
                value=5
            )

            fire_fighters = st.number_input(
                "Fire Fighters",
                min_value=0,
                value=30
            )

            drones = st.number_input(
                "Drones",
                min_value=0,
                value=3
            )

        with col2:

            helicopters = st.number_input(
                "Helicopters",
                min_value=0,
                value=2
            )

            ambulances = st.number_input(
                "Ambulances",
                min_value=0,
                value=2
            )

            control_teams = st.number_input(
                "Control Teams",
                min_value=0,
                value=4
            )

        submitted = st.form_submit_button(
            "Allocate Resources"
        )

    if not submitted:
        return None

    return {

        "fire_trucks": fire_trucks,

        "fire_fighters": fire_fighters,

        "drones": drones,

        "helicopters": helicopters,

        "ambulances": ambulances,

        "control_teams": control_teams

    }

