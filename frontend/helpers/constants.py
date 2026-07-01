"""
constants.py

Application-wide constants for FireGuard AI.
"""

from pathlib import Path

# ============================================================
# Project Information
# ============================================================

PROJECT_NAME = "FireGuard AI"

PROJECT_TAGLINE = (
    "AI Powered Wildfire Prediction & Decision Support System"
)

VERSION = "1.0.0"

INSTITUTE = "IIIT Nagpur"

COURSE = "B.Tech CSE (Data Science & Analytics)"

# ============================================================
# Paths
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent.parent

ASSETS_DIR = BASE_DIR / "assets"

DATA_DIR = BASE_DIR / "data"

MODELS_DIR = BASE_DIR / "models"

OUTPUT_DIR = BASE_DIR / "output"

PLOTS_DIR = OUTPUT_DIR / "plots"

REPORTS_DIR = OUTPUT_DIR / "reports"

PREDICTIONS_DIR = OUTPUT_DIR / "predictions"

# ============================================================
# Asset Paths
# ============================================================

LOGO = ASSETS_DIR / "logo" / "logo.png"

LOGO_DARK = ASSETS_DIR / "logo" / "logo_dark.png"

ICON = ASSETS_DIR / "logo" / "logo.png"

FAVICON = ASSETS_DIR / "logo" / "logo_dark.png"

HOME_BANNER = ASSETS_DIR / "banners" / "homeBanner.png"

# ============================================================
# Risk Levels
# ============================================================

RISK_LEVELS = [

    "No Fire",

    "Low",

    "Moderate",

    "High",

    "Extreme"

]

# ============================================================
# Risk Colors
# ============================================================

RISK_COLORS = {

    "No Fire": "#2ECC71",

    "Low": "#27AE60",

    "Moderate": "#F1C40F",

    "High": "#E67E22",

    "Extreme": "#E74C3C"

}

# ============================================================
# Probability Labels
# ============================================================

PROBABILITY_LABELS = [

    "Very Low",

    "Low",

    "Moderate",

    "High",

    "Very High"

]

# ============================================================
# Navigation
# ============================================================

NAVIGATION_ITEMS = [

    "🏠 Home",

    "🔥 Prediction",

    "🚒 Decision Support",

    "📊 Visualizations",

    "ℹ️ About"

]

# ============================================================
# Backend Modules
# ============================================================

BACKEND_MODULES = [

    "Feature Engineering",

    "Prediction Pipeline",

    "Resource Allocation",

    "Decision Support"

]

# ============================================================
# Models
# ============================================================

MODELS_USED = [

    "XGBoost Classifier",

    "XGBoost Regressor",

    "Random Forest (Baseline)"

]

# ============================================================
# Dataset Information
# ============================================================

DATASET_INFORMATION = {

    "Fire Data": "NASA FIRMS",

    "Weather": "ERA5",

    "Vegetation": "MODIS",

    "Terrain": "SRTM DEM"

}

# ============================================================
# Resource Names
# ============================================================

RESOURCE_NAMES = [

    "Fire Trucks",

    "Fire Fighters",

    "Drones",

    "Helicopters",

    "Ambulances",

    "Control Teams"

]

# ============================================================
# Plot Files
# ============================================================

PLOT_FILES = {

    "Classification Feature Importance":
        PLOTS_DIR / "classification_feature_importance.png",

    "Regression Feature Importance":
        PLOTS_DIR / "regression_feature_importance.png",

    "Confusion Matrix":
        PLOTS_DIR / "confusion_matrix.png",

    "ROC Curve":
        PLOTS_DIR / "roc_curve.png",

    "Precision Recall Curve":
        PLOTS_DIR / "precision_recall_curve.png",

    "Actual vs Predicted":
        PLOTS_DIR / "regression_actual_vs_predicted.png",

    "Residual Plot":
        PLOTS_DIR / "regression_residual_plot.png"

}

# ============================================================
# Theme Colors
# ============================================================

PRIMARY_COLOR = "#2E8B57"

SECONDARY_COLOR = "#F39C12"

DANGER_COLOR = "#E74C3C"

SUCCESS_COLOR = "#2ECC71"

BACKGROUND_COLOR = "#0E1117"

CARD_BACKGROUND = "#262730"

TEXT_COLOR = "#FFFFFF"

