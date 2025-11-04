# 🏠 House Price Predictor

A Streamlit web application for predicting house prices based on various features such as area, bedrooms, bathrooms, location, condition, and more.

## Features

- 📊 **Interactive Web Interface** - User-friendly Streamlit app
- 🤖 **Machine Learning Model** - Random Forest Regressor for accurate predictions
- 📈 **Data Exploration** - View dataset statistics and samples
- 🎯 **Real-time Predictions** - Get instant price estimates
- 📊 **Feature Importance** - Visualize which features matter most

## Dataset

The project uses `House Price Prediction Dataset.csv` which contains:
- **Area**: House area in square feet
- **Bedrooms**: Number of bedrooms
- **Bathrooms**: Number of bathrooms
- **Floors**: Number of floors
- **YearBuilt**: Year the house was built
- **Location**: House location (Downtown, Suburban, Urban, Rural)
- **Condition**: House condition (Excellent, Good, Fair, Poor)
- **Garage**: Whether the house has a garage (Yes/No)
- **Price**: House price (target variable)

## Installation

1. **Navigate to the project directory:**
   ```bash
   cd "e:\projects\house price prediction"
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or if using a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   pip install -r requirements.txt
   ```

## Usage

### Step 1: Train the Model

First, train the model using your dataset:

```bash
python train_model.py
```

This will:
- Load the dataset
- Preprocess the data (encode categorical variables)
- Train a Random Forest Regressor model
- Evaluate the model performance
- Save the trained model and encoders

### Step 2: Run the Streamlit App

After training, launch the web application:

**Option 1: Using Streamlit command**
```bash
streamlit run app.py
```

**Option 2: Using Python module**
```bash
python -m streamlit run app.py
```

**Option 3: Using batch file (Windows)**
```bash
run.bat
```

**Option 4: Using PowerShell script**
```bash
.\run.ps1
```

The app will open in your default web browser at `http://localhost:8501`

## How to Use the App

1. **Enter House Details:**
   - Fill in all the house features in the form
   - Area, Bedrooms, Bathrooms, Floors, Year Built
   - Location, Condition, and Garage availability

2. **Get Prediction:**
   - Click the "🔮 Predict Price" button
   - View the predicted price and comparison with market average
   - Explore feature importance to understand what drives the price

3. **Explore Dataset:**
   - Use the sidebar to view dataset statistics
   - Check dataset samples and summary statistics

## Project Structure

```
house price prediction/
├── House Price Prediction Dataset.csv  # Your dataset
├── app.py                              # Streamlit application
├── train_model.py                      # Model training script
├── house_price_model.pkl               # Trained model (generated)
├── label_encoders.pkl                  # Categorical encoders (generated)
├── requirements.txt                    # Python dependencies
├── run.bat                             # Windows batch file to run app
├── run.ps1                             # PowerShell script to run app
└── README.md                           # This file
```

## Model Performance

The Random Forest Regressor model typically achieves:
- **R² Score**: High accuracy (varies based on dataset)
- **RMSE**: Root Mean Squared Error shows prediction error
- **MAE**: Mean Absolute Error in dollars

View detailed metrics when training the model.

## Troubleshooting

### Import Errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Check that you're using the correct Python environment

### Model Not Found Error
- Run `python train_model.py` first to train and save the model
- Ensure `house_price_model.pkl` and `label_encoders.pkl` are in the same directory

### PowerShell Execution Policy Error
- Use `run.bat` instead, or
- Run: `powershell -ExecutionPolicy Bypass -File run.ps1`
- Or use: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Dataset Not Found
- Ensure `House Price Prediction Dataset.csv` is in the project directory
- Check the filename matches exactly (case-sensitive)

## Technologies Used

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Scikit-learn**: Machine learning library
- **Python**: Programming language

## Notes

- The model accuracy depends on the quality and size of your dataset
- Categorical variables (Location, Condition, Garage) are automatically encoded
- Predictions are estimates and actual prices may vary based on market conditions
- For production use, consider retraining with larger, more recent datasets

## License

This project is open source and available for educational purposes.

