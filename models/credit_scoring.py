# Project Sovereign Alpha by AgenThink: credit_scoring.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


'''# Sovereign-Financial-Agent-PoC: Islamic-Compliant Credit Scoring Model
# This script builds a credit scoring model adhering to Islamic finance principles.

import pandas as pd
from pycaret.classification import *

# --- Configuration ---
DATA_PATH = '../data/regional_islamic_bank_credit.csv' # Example path
TARGET_VARIABLE = 'Credit_Risk' # e.g., 'High', 'Medium', 'Low'
MODEL_NAME = 'islamic_credit_scorer_v1'

# --- Data Loading ---
def load_data(path):
    """Loads the dataset from a CSV file."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"Error: Data file not found at {path}")
        return None

# --- Model Training ---
def train_model(data, target):
    """Initializes PyCaret, trains and tunes a classification model for credit scoring."""
    if data is None or target not in data.columns:
        print("Error: Cannot train model due to missing data or target variable.")
        return None

    # Initialize PyCaret Classification setup
    s = setup(data=data, target=target, session_id=126, 
              log_experiment=True, experiment_name='islamic_credit_scoring')

    # Compare baseline models, potentially excluding those that are not interpretable
    best_model = compare_models(exclude=['svm', 'ridge'])

    # Tune the best model
    tuned_model = tune_model(best_model)

    # Finalize the model for deployment
    final_model = finalize_model(tuned_model)

    return final_model

# --- Model Saving ---
def save_trained_model(model, name):
    """Saves the trained model pipeline."""
    if model:
        save_model(model, name)
        print(f"Model saved as {name}.pkl")

# --- Main Execution ---
if __name__ == "__main__":
    print("Starting Islamic-Compliant Credit Scoring Model Training...")
    credit_data = load_data(DATA_PATH)
    
    if credit_data is not None:
        trained_model = train_model(credit_data, TARGET_VARIABLE)
        save_trained_model(trained_model, MODEL_NAME)
        print("Credit scoring model training complete.")
'''
