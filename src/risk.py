"""
risk.py

Contains functions for wildfire risk assessment.
"""
def risk_level(predicted_burned_pixels: float) -> str:
    """
    Classify wildfire risk based on predicted burned pixels.
    Parameters
    ----------
    predicted_burned_pixels : float
    Returns
    -------
    str
        Risk category.
    """
    if predicted_burned_pixels <= 0:
        return "No Fire"

    elif predicted_burned_pixels < 100:
        return "Low"

    elif predicted_burned_pixels < 1000:
        return "Moderate"

    elif predicted_burned_pixels < 3000:
        return "High"

    else:
        return "Extreme"


def fire_probability_label(probability: float) -> str:
    """
    Convert fire probability into a descriptive label.

    Parameters
    ----------
    probability : float

    Returns
    -------
    str
    """
    if probability < 0.20:
        return "Very Low"

    elif probability < 0.40:
        return "Low"

    elif probability < 0.60:
        return "Moderate"

    elif probability < 0.80:
        return "High"

    else:
        return "Very High"
def risk_message(risk: str) -> str:
    """
    Return a human-readable message for the predicted risk.
    """

    messages = {

        "No Fire":
            "No wildfire is predicted for the selected region.",

        "Low":
            "Low wildfire risk. Continue routine monitoring.",

        "Moderate":
            "Moderate wildfire risk. Increased monitoring is recommended.",

        "High":
            "High wildfire risk. Prepare preventive measures and allocate firefighting resources.",

        "Extreme":
            "Extreme wildfire risk. Immediate action and emergency preparedness are strongly recommended."
    }

    return messages.get(risk,"Risk information unavailable.")


