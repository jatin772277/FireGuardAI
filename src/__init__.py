"""
FireGuard

Wildfire Prediction System using Machine Learning

Author: Jatin Baghel
"""

__version__ = "1.0.0"

from .feature_engineering import feature_engineering
from .model_loader import load_models
from .risk import risk_level
from .prediction_pipeline import FirePredictionPipeline