"""
model_loader.py

Loads all trained models and supporting files
required for wildfire prediction.
"""
from pathlib import Path
import joblib
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"
def load_models():
    """
    Load all trained models and metadata.

    Returns
    -------
    dict
        Dictionary containing all loaded models and files.
    """
    models = {
        "classifier" : joblib.load(MODEL_DIR / "final_classifier.pkl"),
        "classification_features" : joblib.load(MODEL_DIR / "classification_features.pkl"),
        "classification_threshold" : joblib.load(MODEL_DIR / "classification_threshold.pkl"),
        "regressor" : joblib.load(MODEL_DIR / "final_xgboost_regressor.pkl"),
        "regression_features" : joblib.load(MODEL_DIR / "regression_features.pkl")
    }
    return models
