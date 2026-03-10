# Credit Card Fraud Detection System

## Overview
This project implements a machine learning pipeline for detecting fraudulent credit card transactions. The system uses a Random Forest classifier trained on an imbalanced dataset and exposes predictions through a FastAPI REST API.

## Features
- Data preprocessing and exploratory data analysis
- Handling class imbalance using SMOTE
- Random Forest model for fraud detection
- FastAPI REST API for real-time predictions
- Docker containerization for easy deployment

## Tech Stack
Python  
Scikit-learn  
FastAPI  
Docker  
NumPy  

## API Endpoint

### Predict Fraud Transaction

POST `/predict`

Example input:
# Credit Card Fraud Detection System

## Overview
This project implements a machine learning pipeline for detecting fraudulent credit card transactions. The system uses a Random Forest classifier trained on an imbalanced dataset and exposes predictions through a FastAPI REST API.

## Features
- Data preprocessing and exploratory data analysis
- Handling class imbalance using SMOTE
- Random Forest model for fraud detection
- FastAPI REST API for real-time predictions
- Docker containerization for easy deployment

## Tech Stack
Python  
Scikit-learn  
FastAPI  
Docker  
NumPy  

## API Endpoint

### Predict Fraud Transaction

POST `/predict`

Example input:
# Credit Card Fraud Detection System

## Overview
This project implements a machine learning pipeline for detecting fraudulent credit card transactions. The system uses a Random Forest classifier trained on an imbalanced dataset and exposes predictions through a FastAPI REST API.

## Features
- Data preprocessing and exploratory data analysis
- Handling class imbalance using SMOTE
- Random Forest model for fraud detection
- FastAPI REST API for real-time predictions
- Docker containerization for easy deployment

## Tech Stack
Python  
Scikit-learn  
FastAPI  
Docker  
NumPy  

## API Endpoint

### Predict Fraud Transaction

POST `/predict`

Example input:
{
"features": [0.0, -1.35, -0.07, ..., 149.62]
}
Response:
{"Prediction":"Fraud Transaction"}

## Run Locally

Install dependencies:
pip install -r requirements.txt

Run the API:
http://localhost:8000/docs

## Run with Docker

Build container:
docker build -t fraud-detection-api
Run container:
docker run -p 8000:8000 fraud-detection-api

## Dataset

The dataset is available on Kaggle:

https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

## Author

Hafiz Muhammad Ali
Save it.
Then run:
git add README.md
git commit -m "Add project README"
git push
