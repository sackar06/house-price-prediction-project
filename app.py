"""
House Price Prediction - Streamlit App
A web application for predicting house prices based on various features.
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered",
    initial_sidebar_state="expanded"
)

# File paths
DATASET_PATH = "House Price Prediction Dataset.csv"
MODEL_PATH = "house_price_model.pkl"
ENCODERS_PATH = "label_encoders.pkl"

@st.cache_resource
def load_model():
    """Load the trained model and encoders"""
    if os.path.exists(MODEL_PATH) and os.path.exists(ENCODERS_PATH):
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        with open(ENCODERS_PATH, 'rb') as f:
            encoders = pickle.load(f)
        return model, encoders
    return None, None

@st.cache_data
def load_dataset():
    """Load the dataset for display"""
    if os.path.exists(DATASET_PATH):
        return pd.read_csv(DATASET_PATH)
    return None

def preprocess_input(features, encoders):
    """Preprocess user input for prediction"""
    # Create a DataFrame with the input features
    feature_dict = {
        'Area': features['Area'],
        'Bedrooms': features['Bedrooms'],
        'Bathrooms': features['Bathrooms'],
        'Floors': features['Floors'],
        'YearBuilt': features['YearBuilt'],
        'Location': features['Location'],
        'Condition': features['Condition'],
        'Garage': features['Garage']
    }
    
    df = pd.DataFrame([feature_dict])
    
    # Encode categorical variables using saved encoders
    for col in ['Location', 'Condition', 'Garage']:
        if col in encoders:
            df[col] = encoders[col].transform([features[col]])[0]
    
    return df

def predict_price(model, features, encoders):
    """Make price prediction"""
    try:
        # Preprocess input
        processed_features = preprocess_input(features, encoders)
        
        # Make prediction
        prediction = model.predict(processed_features)
        return prediction[0]
    except Exception as e:
        st.error(f"Error making prediction: {str(e)}")
        return None

# Title and description
st.title("🏠 House Price Predictor")
st.markdown("Enter the details of your house to get an estimated price prediction.")

# Load model and dataset
model, encoders = load_model()
dataset = load_dataset()

# Sidebar for dataset exploration
with st.sidebar:
    st.header("📊 Dataset Information")
    if dataset is not None:
        st.metric("Total Houses", len(dataset))
        st.metric("Average Price", f"₹{dataset['Price'].mean():,.2f}")
        st.metric("Price Range", f"₹{dataset['Price'].min():,.0f} - ${dataset['Price'].max():,.0f}")
        
        
        if st.checkbox("Show Dataset Sample"):
            st.dataframe(dataset.head(10), use_container_width=True)
        
        if st.checkbox("Show Dataset Statistics"):
            st.dataframe(dataset.describe(), use_container_width=True)

# Check if model exists
if model is None or encoders is None:
    st.warning("⚠️ Model not found. Please train the model first.")
    st.info("""
    **To train the model:**
    1. Make sure your dataset is in the same folder as this app
    2. Run: `python train_model.py`
    3. Refresh this page after training completes
    """)
    
    # Show dataset info if available
    if dataset is not None:
        st.markdown("---")
        st.subheader("📈 Dataset Overview")
        st.dataframe(dataset.head(20), use_container_width=True)
    
    st.stop()

# Get unique values for categorical features from encoders
location_options = list(encoders['Location'].classes_) if 'Location' in encoders else []
condition_options = list(encoders['Condition'].classes_) if 'Condition' in encoders else []
garage_options = list(encoders['Garage'].classes_) if 'Garage' in encoders else []

# If encoders are not available, get from dataset
if not location_options and dataset is not None:
    location_options = sorted(dataset['Location'].unique().tolist())
    condition_options = sorted(dataset['Condition'].unique().tolist())
    garage_options = sorted(dataset['Garage'].unique().tolist())

# Input form
st.markdown("---")
st.subheader("📝 House Details")

col1, col2 = st.columns(2)

with col1:
    area = st.number_input(
        "Area (sq ft)",
        min_value=100,
        max_value=10000,
        value=2000,
        step=100,
        help="Total area of the house in square feet"
    )
    
    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        max_value=10,
        value=3,
        step=1
    )
    
    bathrooms = st.number_input(
        "Bathrooms",
        min_value=1.0,
        max_value=10.0,
        value=2.0,
        step=0.5
    )
    
    floors = st.number_input(
        "Floors",
        min_value=1,
        max_value=5,
        value=2,
        step=1
    )

with col2:
    year_built = st.number_input(
        "Year Built",
        min_value=1800,
        max_value=2024,
        value=2000,
        step=1
    )
    
    location = st.selectbox(
        "Location",
        options=location_options,
        help="Area where the house is located"
    )
    
    condition = st.selectbox(
        "Condition",
        options=condition_options,
        help="Overall condition of the house"
    )
    
    garage = st.selectbox(
        "Garage",
        options=garage_options,
        format_func=lambda x: "Yes" if str(x).lower() in ['yes', '1', 'true'] else "No",
        help="Whether the house has a garage"
    )

# Prepare features dictionary
features = {
    'Area': area,
    'Bedrooms': bedrooms,
    'Bathrooms': bathrooms,
    'Floors': floors,
    'YearBuilt': year_built,
    'Location': location,
    'Condition': condition,
    'Garage': garage
}

# Prediction button
st.markdown("---")

if st.button("🔮 Predict Price", type="primary", use_container_width=True):
    # Reload model if needed
    model, encoders = load_model()
    
    if model and encoders:
        # Make prediction
        with st.spinner("Calculating price prediction..."):
            price = predict_price(model, features, encoders)
        
        if price:
            # Display result
            st.markdown("### 💰 Predicted Price")
            
            # Large price display
            st.success(f"**₹{price:,.2f}**")
            
            # Additional context
            if dataset is not None:
                avg_price = dataset['Price'].mean()
                price_diff = price - avg_price
                price_diff_pct = (price_diff / avg_price) * 100
                
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Market Average", f"₹{avg_price:,.2f}")
                with col_b:
                    st.metric("Difference", f"₹{price_diff:,.2f}")
                with col_c:
                    st.metric("Percent Difference", f"{price_diff_pct:+.1f}%")
            
            # Additional info
            st.info("💡 This is an estimate based on the provided features. Actual prices may vary based on market conditions and other factors.")
            
            # Feature importance (if available)
            if hasattr(model, 'feature_importances_'):
                with st.expander("📊 Feature Importance"):
                    feature_names = ['Area', 'Bedrooms', 'Bathrooms', 'Floors', 'YearBuilt', 
                                   'Location', 'Condition', 'Garage']
                    importances = model.feature_importances_
                    importance_df = pd.DataFrame({
                        'Feature': feature_names,
                        'Importance': importances
                    }).sort_values('Importance', ascending=False)
                    st.bar_chart(importance_df.set_index('Feature'))
    else:
        st.error("Model not available. Please train the model first using train_model.py")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "House Price Prediction Model | Built with Streamlit"
    "</div>",
    unsafe_allow_html=True
)

