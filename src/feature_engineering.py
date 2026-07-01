"""
feature_engineering.py
Contains all feature engineering functions required for 
wildfire prediction
"""
import numpy as np
import pandas as pd
def validate_input(df : pd.DataFrame) -> None:
    """
    validate that all required base columns are present
    """
    required_columns = [
        "zone_lat",
        "zone_lon",
        "fire_count",
        "avg_frp",
        "max_frp",
        "avg_brightness",
        "burned_pixels",
        "elevation",
        "vegetation",
        "slope",
        "temperature",
        "precipitation",
        "wind_speed",
        "relative_humidity",
        "month_num",
        "prev_fire_count",
        "prev_avg_frp",
        "prev_burned_pixels"
    ]
    missing = [col for col in required_columns if col not in df.columns]
    if missing :
        raise ValueError(f"Missing Required Columns: {missing}")


def feature_engineering(df : pd.DataFrame) -> pd.DataFrame:
    """
    Perform feature engineering exactly as done during model training.
    Parameters
    ----------
    df : pandas.DataFrame
        Input dataframe containing raw features.

    Returns
    -------
    pandas.DataFrame
        DataFrame with engineered features.
    """
    validate_input(df)
    #Month Encoding
    df = df.copy()
    df["month_sin"] = np.sin(2 * np.pi * df["month_num"] / 12)
    df["month_cos"] = np.cos(2 * np.pi * df["month_num"] / 12)

    #Fire Features
    df["frp_per_fire"] = (df["avg_frp"] / (df["fire_count"] + 1))
    df["brightness_per_fire"] = (df["avg_brightness"] / (df["fire_count"] + 1))

    #Weather Features
    df["dryness_index"] = (df["temperature"] / (df["relative_humidity"] + 1))

    #Iteraction Features
    df["temp_fire"] = (df["temperature"] * df["fire_count"])
    df["wind_fire"] = (df["wind_speed"] * df["fire_count"])
    df["veg_fire"] = (df["vegetation"] * df["fire_count"])
    df["slope_wind"] = (df["slope"] * df["wind_speed"])

    #Ratio Features
    df["frp_density"] = (df["avg_frp"] / (df["fire_count"] + 1))
    df["max_frp_ratio"] = (df["max_frp"] / (df["avg_frp"] + 1))

    return df

