"""
prediction_pipeline.py
End to End wildfire prediction pipeline
"""
import numpy as np
import pandas as pd
from .feature_engineering import feature_engineering
from .model_loader import load_models
from .risk import risk_level,fire_probability_label,risk_message

class FirePredictionPipeline:
    def __init__(self):
        """
        load models and metadata
        """
        models = load_models()
        self.classifier = models["classifier"]
        self.regressor = models["regressor"]
        self.regression_features = models["regression_features"]
        self.classification_features = models["classification_features"]
        self.classification_threshold = models["classification_threshold"]

    def preprocess(self,df: pd.DataFrame) -> pd.DataFrame:
        """
        Applying Feature Engineering
        """
        return feature_engineering(df)

    def classify(self,df : pd.DataFrame):
        """
        Predicting Wildfire Occurrences
        """
        X = df[self.classification_features]
        probability = self.classifier.predict_proba(X)[:,1]
        prediction = (probability >= self.classification_threshold).astype(int)
        return probability,prediction

    def predict_burn_area(self,df : pd.DataFrame):
        """
        Predict next month's burned pixels.
        """
        X = df[self.regression_features]
        prediction = self.regressor.predict(X)
        prediction = np.expm1(prediction)
        prediction = np.maximum(prediction, 0)
        return prediction

    def predict(self,df : pd.DataFrame):
        """
        Complete wildfire prediction pipeline.
        """
        df = self.preprocess(df)
        probability, fire_prediction = self.classify(df)
        burned_pixels = self.predict_burn_area(df)
        burned_pixels = np.where(fire_prediction == 1,burned_pixels,0)
        risk = [risk_level(x) for x in burned_pixels]
        probability_label = [fire_probability_label(x) for x in probability]
        message = [risk_message(x) for x in risk]
        result = df.copy()
        result["fire_probability"] = probability
        result["probability_label"] = probability_label
        result["fire_occurrence"] = fire_prediction
        result["predicted_burned_pixels"] = burned_pixels
        result["risk_level"] = risk
        result["recommendation"] = message
        return result
        



 