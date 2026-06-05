# Heart Disease Prediction

A Streamlit web app that predicts heart disease risk using Logistic Regression trained on the UCI Heart Disease dataset.

## Tech Stack

- Python, Scikit-learn, Streamlit, Plotly

## Model

- **Algorithm:** Logistic Regression (L2, lbfgs solver)
- **Dataset:** 303 patients, 13 features
- **Accuracy:** 84.49%

## Project Structure

```
├── webapp.py               # Streamlit dashboard
├── heartdisease.sav        # Trained model
├── heart_disease_data.csv  # Dataset
├── model.ipynb             # Training notebook
└── requirements.txt
```

## Setup

```bash
git clone https://github.com/diweshsharma/Heart_Disease_prediction_model
cd heart-disease-prediction

python -m venv myenv
myenv\Scripts\activate        # Windows
# source myenv/bin/activate   # macOS/Linux

pip install -r requirements.txt
streamlit run webapp.py
```

## Input Features

| Feature | Values |
|---|---|
| Age | 29 – 77 |
| Sex | 0 = Female, 1 = Male |
| Chest Pain (cp) | 0 = Asymptomatic, 1 = Typical Angina, 2 = Atypical Angina, 3 = Non-anginal |
| Resting BP | 94 – 200 mm Hg |
| Cholesterol | 126 – 564 mg/dl |
| Fasting Blood Sugar | 0 = ≤120, 1 = >120 mg/dl |
| Resting ECG | 0 = Normal, 1 = ST-T Abnormality, 2 = LV Hypertrophy |
| Max Heart Rate | 71 – 202 bpm |
| Exercise Angina | 0 = No, 1 = Yes |
| Oldpeak | 0.0 – 6.2 |
| Slope | 0 = Upsloping, 1 = Flat, 2 = Downsloping |
| Major Vessels (ca) | 0 – 4 |
| Thalassemia | 0 = Unknown, 1 = Normal, 2 = Fixed Defect, 3 = Reversible Defect |

> **Disclaimer:** For educational purposes only. Not a substitute for medical advice.
