# Project Sovereign Alpha by AgenThink: sukuk_yield_prediction.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


'''# Sovereign-Financial-Agent-PoC: Sukuk Yield Prediction Model
# This script predicts the yield of Sukuk (Islamic bonds) based on market and instrument data.

import pandas as pd
from pycaret.regression import *

# --- Configuration ---
DATA_PATH = '../data/regional_islamic_bank_sukuk.csv' # Example path with historical Sukuk data
TARGET_VARIABLE = 'Yield' # The column representing the Sukuk yield
MODEL_NAME = 'sukuk_yield_predictor_v1'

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
    """Initializes PyCaret, trains and tunes a regression model for yield prediction."""
    if data is None or target not in data.columns:
        print("Error: Cannot train model due to missing data or target variable.")
        return None

    # Initialize PyCaret Regression setup
    s = setup(data=data, target=target, session_id=132, 
              log_experiment=True, experiment_name='islamic_bank_sukuk_yield')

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
    print("Starting Sukuk Yield Prediction Model Training...")
    sukuk_data = load_data(DATA_PATH)
    
    if sukuk_data is not None:
        trained_model = train_model(sukuk_data, TARGET_VARIABLE)
        save_trained_model(trained_model, MODEL_NAME)
        print("Sukuk yield prediction model training complete.")
'''
