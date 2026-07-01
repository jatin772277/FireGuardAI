"""
utils.py
Common utility functions for the FireGuard project.
"""
from pathlib import Path
import pandas as pd
def load_csv(file_path):
    """
    Load a CSV file.
    Parameters
    ----------
    file_path : str or Path
    Returns
    -------
    pandas.DataFrame
    """
    return pd.read_csv(file_path)
    
def save_csv(df, file_path):
    """
    Save a DataFrame to CSV.
    Parameters
    ----------
    df : pandas.DataFrame
    file_path : str or Path
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True,exist_ok=True)
    df.to_csv(file_path, index=False)
    
def round_prediction(value, digits=2):
    """
    Round a numeric prediction.
    Parameters
    ----------
    value : float
    digits : int
    Returns
    -------
    float
    """
    return round(float(value), digits)

def format_percentage(probability):
    """
    Convert probability into percentage string.
    Example:
        0.873 -> 87.30%
    """
    return f"{probability * 100:.2f}%"

def create_output_directory(directory):
    """
    Create directory if it does not exist.
    """
    Path(directory).mkdir(parents=True,exist_ok=True)

def check_columns(df, required_columns):
    """
    Check whether required columns exist.
    Raises
    ------
    ValueError
    """
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

def print_separator(length=60):
    """
    Print separator line.
    """
    print("=" * length)

