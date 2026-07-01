"""
session.py

Utility functions for managing Streamlit Session State.
"""

import streamlit as st


# ============================================================
# Initialize Session State
# ============================================================

def initialize_session():
    """
    Initialize all session variables.
    """

    defaults = {

        # Prediction Results
        "prediction_result": None,

        "fire_probability": None,

        "probability_label": None,

        "fire_occurrence": None,

        "burned_pixels": None,

        "risk_level": None,

        "recommendation": None,

        # Decision Support
        "resource_report": None,

        "available_resources": None,

        # Uploaded/Input Data
        "input_data": None,

        # Flags
        "prediction_completed": False,

        "resource_allocated": False,

    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


# ============================================================
# Prediction
# ============================================================

def save_prediction(result):
    """
    Save complete prediction dataframe.
    """

    st.session_state.prediction_result = result

    row = result.iloc[0]

    st.session_state.fire_probability = row["fire_probability"]

    st.session_state.probability_label = row["probability_label"]

    st.session_state.fire_occurrence = row["fire_occurrence"]

    st.session_state.burned_pixels = row["predicted_burned_pixels"]

    st.session_state.risk_level = row["risk_level"]

    st.session_state.recommendation = row["recommendation"]

    st.session_state.prediction_completed = True


# ============================================================
# Decision Support
# ============================================================

def save_resource_report(report):

    st.session_state.resource_report = report

    st.session_state.resource_allocated = True


# ============================================================
# Input Data
# ============================================================

def save_input_data(df):

    st.session_state.input_data = df


# ============================================================
# Getters
# ============================================================

def get_prediction():

    return st.session_state.prediction_result


def get_resource_report():

    return st.session_state.resource_report


def get_input_data():

    return st.session_state.input_data


# ============================================================
# Status
# ============================================================

def prediction_exists():

    return st.session_state.get(
        "prediction_completed",
        False
    )


def resource_exists():

    return st.session_state.get(
        "resource_allocated",
        False
    )


# ============================================================
# Reset
# ============================================================

def clear_prediction():

    st.session_state.prediction_result = None

    st.session_state.fire_probability = None

    st.session_state.probability_label = None

    st.session_state.fire_occurrence = None

    st.session_state.burned_pixels = None

    st.session_state.risk_level = None

    st.session_state.recommendation = None

    st.session_state.prediction_completed = False


def clear_resources():

    st.session_state.resource_report = None

    st.session_state.available_resources = None

    st.session_state.resource_allocated = False


def clear_all():

    clear_prediction()

    clear_resources()

    st.session_state.input_data = None