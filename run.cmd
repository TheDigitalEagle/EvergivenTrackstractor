@echo off
setlocal
set SCRIPT_DIR=%~dp0
set PYTHON=%SCRIPT_DIR%\.venv\Scripts\python.exe
if not exist "%PYTHON%" (
    echo Virtual environment not found. Run "python -m venv .venv" and "pip install -r requirements.txt" first.
    exit /b 1
)
"%PYTHON%" "%SCRIPT_DIR%\extract_tracking_numbers.py" %*
