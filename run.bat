@echo off
echo ========================================
echo  House Price Predictor
echo ========================================
echo.
echo Starting Streamlit app...
echo.

cd /d "%~dp0"

REM Check if virtual environment exists and use it
if exist "..\.venv\Scripts\python.exe" (
    echo Using virtual environment...
    "..\.venv\Scripts\python.exe" -m streamlit run app.py
) else if exist ".venv\Scripts\python.exe" (
    echo Using local virtual environment...
    ".venv\Scripts\python.exe" -m streamlit run app.py
) else (
    echo Using system Python...
    python -m streamlit run app.py
)

pause

