# Project Sovereign Alpha by AgenThink: product_propensity.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# Sovereign-Financial-Agent-PoC: Product Propensity Model
# This script predicts customer propensity for specific Islamic financing products (e.g., Murabaha, Wakala).

import pandas as pd
from pycaret.classification import *

# --- Configuration ---
DATA_PATH = '../data/regional_islamic_bank_propensity.csv' # Example path
TARGET_VARIABLE = 'Product' # The column indicating product choice
MODEL_NAME = 'product_propensity_v1'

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
    """Initializes PyCaret, trains and tunes a multi-class classification model."""
    if data is None or target not in data.columns:
        print("Error: Cannot train model due to missing data or target variable.")
        return None

    # Initialize PyCaret Classification setup for multi-class
    s = setup(data=data, target=target, session_id=124, 
              log_experiment=True, experiment_name='islamic_bank_propensity')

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
    print("Starting Product Propensity Model Training...")
    propensity_data = load_data(DATA_PATH)
    
    if propensity_data is not None:
        trained_model = train_model(propensity_data, TARGET_VARIABLE)
        save_trained_model(trained_model, MODEL_NAME)
        print("Product propensity model training complete.")
