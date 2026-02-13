@echo off
REM Multi-Agent Ethical Simulation - Setup Script
REM For Windows

echo ==========================================
echo Multi-Agent Ethical Simulation Setup
echo ==========================================
echo.

REM Check Python version
echo Checking Python version...
python --version
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.9 or higher from python.org
    pause
    exit /b 1
)
echo.

REM Create virtual environment
echo Creating virtual environment...
if exist venv (
    echo Warning: Virtual environment already exists. Skipping creation.
) else (
    python -m venv venv
    echo Virtual environment created
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing dependencies
    pause
    exit /b 1
)
echo All dependencies installed successfully
echo.

REM Verify installation
echo Verifying installation...
python verify_installation.py
echo.

echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo Next steps:
echo 1. Get OpenAI API key: https://platform.openai.com/api-keys
echo 2. Activate virtual environment: venv\Scripts\activate
echo 3. Run the app: streamlit run app.py
echo 4. Enter your API key in the web interface
echo.
echo For more information, see QUICKSTART.md
echo.
pause
