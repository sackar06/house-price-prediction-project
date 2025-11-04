"""
Model Training Script for House Price Prediction
This script loads the dataset, preprocesses it, trains a model, and saves it.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import os

# File paths
DATASET_PATH = "House Price Prediction Dataset.csv"
MODEL_PATH = "house_price_model.pkl"
ENCODERS_PATH = "label_encoders.pkl"

def load_data():
    """Load the dataset"""
    print("Loading dataset...")
    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def preprocess_data(df):
    """Preprocess the data for training"""
    print("Preprocessing data...")
    
    # Make a copy to avoid modifying original
    df_processed = df.copy()
    
    # Drop Id column if it exists (not useful for prediction)
    if 'Id' in df_processed.columns:
        df_processed = df_processed.drop('Id', axis=1)
    
    # Encode categorical variables
    label_encoders = {}
    categorical_cols = ['Location', 'Condition', 'Garage']
    
    for col in categorical_cols:
        if col in df_processed.columns:
            le = LabelEncoder()
            df_processed[col] = le.fit_transform(df_processed[col])
            label_encoders[col] = le
    
    # Separate features and target
    X = df_processed.drop('Price', axis=1)
    y = df_processed['Price']
    
    print(f"Features: {list(X.columns)}")
    print(f"Target variable: Price")
    
    return X, y, label_encoders

def train_model(X, y):
    """Train the Random Forest model"""
    print("Training model...")
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"Training set: {X_train.shape[0]} samples")
    print(f"Test set: {X_test.shape[0]} samples")
    
    # Initialize and train the model
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate the model
    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)
    
    train_r2 = r2_score(y_train, y_train_pred)
    test_r2 = r2_score(y_test, y_test_pred)
    train_rmse = np.sqrt(mean_squared_error(y_train, y_train_pred))
    test_rmse = np.sqrt(mean_squared_error(y_test, y_test_pred))
    test_mae = mean_absolute_error(y_test, y_test_pred)
    
    print("\n" + "="*50)
    print("Model Performance Metrics:")
    print("="*50)
    print(f"Training R² Score: {train_r2:.4f}")
    print(f"Test R² Score: {test_r2:.4f}")
    print(f"Training RMSE: ${train_rmse:,.2f}")
    print(f"Test RMSE: ${test_rmse:,.2f}")
    print(f"Test MAE: ${test_mae:,.2f}")
    print("="*50)
    
    return model, X_test, y_test, y_test_pred

def save_model(model, label_encoders):
    """Save the trained model and encoders"""
    print("\nSaving model...")
    
    # Save the model
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model, f)
    print(f"Model saved to {MODEL_PATH}")
    
    # Save the label encoders
    with open(ENCODERS_PATH, 'wb') as f:
        pickle.dump(label_encoders, f)
    print(f"Label encoders saved to {ENCODERS_PATH}")

def main():
    """Main function"""
    print("="*50)
    print("House Price Prediction - Model Training")
    print("="*50)
    
    # Check if dataset exists
    if not os.path.exists(DATASET_PATH):
        print(f"Error: Dataset not found at {DATASET_PATH}")
        return
    
    # Load and preprocess data
    df = load_data()
    X, y, label_encoders = preprocess_data(df)
    
    # Train model
    model, X_test, y_test, y_test_pred = train_model(X, y)
    
    # Save model
    save_model(model, label_encoders)
    
    print("\n" + "="*50)
    print("Training completed successfully!")
    print("="*50)
    print("\nYou can now run the Streamlit app:")
    print("  streamlit run app.py")

if __name__ == "__main__":
    main()

