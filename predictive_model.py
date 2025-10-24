import joblib
import numpy as np

# Load pre-trained model (RandomForest or XGBoost)
model = joblib.load("models/engine_health_model.pkl")

def predict_failure(df):
    """
    Predicts probability of failure for each vehicle
    """
    features = df[['speed', 'battery', 'temperature', 'engine_health']]
    df['failure_prob'] = model.predict_proba(features)[:,1]
    return df
