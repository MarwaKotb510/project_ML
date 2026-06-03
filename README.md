# Predictive Maintenance System using Machine Learning

## Project Overview

This project aims to predict machine failures using machine learning techniques based on industrial sensor data. Early failure prediction helps reduce maintenance costs, minimize downtime, and improve operational efficiency.

## Dataset

The project uses the AI4I 2020 Predictive Maintenance Dataset, which contains machine operating parameters and failure information.

### Features

* Type
* Air Temperature [K]
* Process Temperature [K]
* Rotational Speed [rpm]
* Torque [Nm]
* Tool Wear [min]

### Target Variable

* Machine Failure (0 = No Failure, 1 = Failure)

## Project Workflow

### 1. Data Preprocessing

* Checked for missing values and duplicates.
* Encoded categorical features.
* Scaled numerical features using StandardScaler.
* Handled class imbalance using SMOTE.

### 2. Exploratory Data Analysis (EDA)

* Distribution analysis.
* Correlation analysis.
* Boxplots and visualizations for feature understanding.

### 3. Model Development

The following models were trained and evaluated:

* Logistic Regression
* Random Forest Classifier
* XGBoost Classifier

### 4. Model Evaluation

Models were evaluated using:

* Accuracy
* Precision
* Recall
* F1-Score
* Confusion Matrix

### 5. Deployment

A Streamlit web application was developed to allow users to input machine parameters and receive real-time failure predictions.

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* XGBoost
* SMOTE
* Matplotlib
* Seaborn
* Streamlit

## How to Run

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

## Project Structure

```text
├── app.py
├── xgboost_model.pkl
├── scaler.pkl
├── requirements.txt
├── notebook.ipynb
└── README.md
```

## Results

The XGBoost model achieved the best performance in predicting machine failures and demonstrated strong recall for identifying failure cases.

## Author

Marwa Kotb

