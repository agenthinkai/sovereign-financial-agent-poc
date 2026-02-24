# Project Sovereign Alpha by AgenThink: customer_lifetime_value.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


'''# Sovereign-Financial-Agent-PoC: Customer Lifetime Value (CLV) Model
# This script uses PyCaret to predict the lifetime value of a customer.

import pandas as pd
from pycaret.regression import *

# --- Configuration ---
DATA_PATH = '../data/regional_islamic_bank_clv.csv' # Example path
TARGET_VARIABLE = 'CLV' # The column representing the customer lifetime value
MODEL_NAME = 'clv_predictor_v1'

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
    """Initializes PyCaret, trains and tunes a regression model."""
    if data is None or target not in data.columns:
        print("Error: Cannot train model due to missing data or target variable.")
        return None

    # Initialize PyCaret Regression setup
    s = setup(data=data, target=target, session_id=125, 
              log_experiment=True, experiment_name='islamic_bank_clv')

    # Compare baseline models
    best_model = compare_models()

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
    print("Starting Customer Lifetime Value (CLV) Model Training...")
    clv_data = load_data(DATA_PATH)
    
    if clv_data is not None:
        trained_model = train_model(clv_data, TARGET_VARIABLE)
        save_trained_model(trained_model, MODEL_NAME)
        print("CLV model training complete.")
'''
