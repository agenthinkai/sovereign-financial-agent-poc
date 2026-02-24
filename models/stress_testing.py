# Project Sovereign Alpha by AgenThink: stress_testing.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


'''# Sovereign-Financial-Agent-PoC: CBK-Aligned Stress Testing Model
# This script simulates the impact of economic stressors on the bank's portfolio, aligned with Central Bank of Kuwait (CBK) guidelines.

import pandas as pd
from pycaret.regression import *

# --- Configuration ---
DATA_PATH = '../data/regional_islamic_bank_stress_test.csv' # Example path with economic indicators and portfolio performance
TARGET_VARIABLE = 'Portfolio_Loss_Rate' # The variable to predict under stress
MODEL_NAME = 'cbk_stress_tester_v1'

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
    """Initializes PyCaret, trains and tunes a regression model for stress testing."""
    if data is None or target not in data.columns:
        print("Error: Cannot train model due to missing data or target variable.")
        return None

    # Initialize PyCaret Regression setup
    s = setup(data=data, target=target, session_id=127, 
              log_experiment=True, experiment_name='cbk_stress_testing')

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
    print("Starting CBK-Aligned Stress Testing Model Training...")
    stress_test_data = load_data(DATA_PATH)
    
    if stress_test_data is not None:
        # In a real scenario, you would apply stress scenarios to the input data here
        # For example, shock the economic indicators to simulate a recession
        trained_model = train_model(stress_test_data, TARGET_VARIABLE)
        save_trained_model(trained_model, MODEL_NAME)
        print("Stress testing model training complete.")
'''
