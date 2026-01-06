@echo off
echo =========================================
echo  House Price Prediction - Auto Runner
echo =========================================
echo.

REM Go to project directory
cd /d "%~dp0"

REM Create venv if not exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate venv
echo Activating virtual environment...
call venv\Scripts\activate

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt

REM Train model
echo Training model...
python train_model.py

REM Run Streamlit app
echo Starting Streamlit app...
python -m streamlit run app.py

pause
