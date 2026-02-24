# Project Sovereign Alpha by AgenThink: churn_prediction.py
# This script is part of a free open-source infrastructure tool from AgenThink.
# Visit us at https://www.agenthink.com for more information.


# This script uses PyCaret to build and deploy a churn prediction model.

import pandas as pd
from pycaret.classification import *

# --- Configuration ---
DATA_PATH = '../data/regional_islamic_bank_churn.csv' # Example path
TARGET_VARIABLE = 'Churn' # The column indicating if a customer has churned
MODEL_NAME = 'churn_predictor_v1'

# --- Data Loading ---
def load_data(path):
    """Loads the dataset from a CSV file."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"Error: Data file not found at {path}")
        # In a real scenario, you might generate a dummy dataset here for testing
        return None

# --- Model Training ---
def train_model(data, target):
    """Initializes PyCaret environment, trains and tunes a classification model."""
    if data is None or target not in data.columns:
        print("Error: Cannot train model due to missing data or target variable.")
        return None

    # Initialize PyCaret Classification setup
    s = setup(data=data, target=target, session_id=123, 
              log_experiment=True, experiment_name='islamic_bank_churn')

    # Compare baseline models and select the best one
    best_model = compare_models()

    # Tune the hyperparameters of the best model
    tuned_model = tune_model(best_model)

    # Finalize the model for deployment
    final_model = finalize_model(tuned_model)

    return final_model

# --- Model Saving ---
def save_trained_model(model, name):
    """Saves the trained model pipeline to a file."""
    if model:
        save_model(model, name)
        print(f"Model saved as {name}.pkl")

# --- Main Execution ---
if __name__ == "__main__":
    print("Starting Churn Prediction Model Training...")
    churn_data = load_data(DATA_PATH)
    
    if churn_data is not None:
        trained_model = train_model(churn_data, TARGET_VARIABLE)
        save_trained_model(trained_model, MODEL_NAME)
        print("Churn prediction model training complete.")
