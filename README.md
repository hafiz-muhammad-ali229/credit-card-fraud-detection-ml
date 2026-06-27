# Credit Card Fraud Detection System

## Overview

This project implements a machine learning pipeline for detecting fraudulent credit card transactions. A Random Forest classifier is trained on an imbalanced dataset using SMOTE to improve fraud detection performance. The trained model is deployed as a FastAPI REST API and containerized with Docker for consistent deployment.

## Features

* Data preprocessing and exploratory data analysis
* Class imbalance handling using SMOTE
* Random Forest classifier for fraud detection
* FastAPI REST API for real-time predictions
* Docker containerization for reproducible deployment

## Tech Stack

* Python
* Scikit-learn
* FastAPI
* Docker
* NumPy

## API Endpoint

### Predict Fraud Transaction

**POST** `/predict`

Example request:

```json
{
  "features": [0.0, -1.35, -0.07, ..., 149.62]
}
```

Example response:

```json
{
  "Prediction": "Fraud Transaction"
}
```

## Run Locally

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the FastAPI server:

```bash
uvicorn app:app --reload
```

API documentation:

```
http://localhost:8000/docs
```

## Run with Docker

Build the Docker image:

```bash
docker build -t fraud-detection-api .
```

Run the container:

```bash
docker run -p 8000:8000 fraud-detection-api
```

## Dataset

The project uses the Credit Card Fraud Detection dataset available on Kaggle:

https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

## Author

Hafiz Muhammad Ali
