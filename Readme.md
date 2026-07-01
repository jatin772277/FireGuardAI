# 🔥 FireGuard AI

**AI-Powered Wildfire Prediction & Decision Support System**

FireGuard AI is an end-to-end Machine Learning application that predicts wildfire occurrence, estimates burned area, assesses wildfire risk, and recommends emergency resource allocation through an interactive Streamlit dashboard.

---

## 📌 Project Overview

Wildfires are becoming increasingly frequent due to climate change and environmental conditions. Early prediction and efficient emergency planning can significantly reduce damage to forests, wildlife, and nearby communities.

FireGuard AI combines historical wildfire records, weather conditions, terrain information, and vegetation data to provide intelligent wildfire predictions and decision support.

The system consists of:

* Wildfire Occurrence Prediction
* Burned Area Estimation
* Wildfire Risk Assessment
* Emergency Resource Allocation
* Interactive Dashboard
* Model Evaluation Visualizations

---

# 🚀 Features

### 🔥 Wildfire Prediction

Predicts whether wildfire is likely to occur using an XGBoost Classifier.

### 🌲 Burned Area Prediction

Estimates the expected burned area using an XGBoost Regressor.

### ⚠ Risk Assessment

Automatically categorizes wildfire severity into:

* No Fire
* Low
* Moderate
* High
* Extreme

### 🚒 Decision Support System

Automatically recommends emergency resources including:

* Fire Trucks
* Fire Fighters
* Drones
* Helicopters
* Ambulances
* Control Teams

It also generates:

* Resource shortages
* Resource substitutions
* Emergency action plans

### 📊 Interactive Dashboard

Built using Streamlit with:

* Prediction Interface
* Decision Support
* Model Evaluation
* Visualizations
* About Page

---

# 🧠 Machine Learning Models

| Task                    | Model              |
| ----------------------- | ------------------ |
| Wildfire Classification | XGBoost Classifier |
| Burned Area Prediction  | XGBoost Regressor  |
| Baseline Model          | Random Forest      |

---

# 📂 Dataset

The project combines multiple environmental datasets:

* NASA FIRMS Wildfire Data
* ERA5 Weather Data
* MODIS Vegetation Data
* SRTM DEM Elevation Data

### Input Features

Examples include:

* Latitude
* Longitude
* Temperature
* Relative Humidity
* Wind Speed
* Precipitation
* Fire Count
* Average FRP
* Elevation
* Vegetation
* Slope

---

# ⚙ Project Workflow

```text
NASA FIRMS Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Wildfire Classification
        │
        ▼
Burned Area Prediction
        │
        ▼
Risk Assessment
        │
        ▼
Decision Support
        │
        ▼
Resource Allocation
        │
        ▼
Interactive Dashboard
```

---

# 📁 Project Structure

```text
FireGuardAI/

├── app.py
├── frontend/
├── src/
├── models/
├── data/
├── outputs/
├── notebooks/
├── tests/
├── requirements.txt
└── README.md
```

---

# 📸 Application Screenshots

Place screenshots inside:

```
assets/screenshots/
```

Suggested screenshots:

* Home Page
* Prediction Page
* Decision Support
* Visualizations
* About Page

---

# 📈 Model Evaluation

The application includes visualization of:

* Confusion Matrix
* ROC Curve
* Precision-Recall Curve
* Classification Feature Importance
* Regression Feature Importance
* Actual vs Predicted
* Residual Plot

---

# 🛠 Technologies Used

## Programming

* Python

## Machine Learning

* Scikit-Learn
* XGBoost
* Joblib

## Data Processing

* Pandas
* NumPy

## Visualization

* Plotly
* Matplotlib

## Frontend

* Streamlit

---

# ▶ Installation

Clone the repository

```bash
git clone https://github.com/your-username/FireGuardAI.git
```

Move into the project

```bash
cd FireGuardAI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📊 Future Improvements

* Interactive wildfire map
* SHAP model explainability
* PDF report generation
* Cloud deployment
* Real-time weather integration
* Live wildfire monitoring

---

# 👨‍💻 Author

**Jatin Baghel**

B.Tech Computer Science and Engineering (Data Science)

Indian Institute of Information Technology Nagpur

---

# 📄 License

This project is developed for educational and research purposes.
