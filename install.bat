@echo off
echo ==================================
echo Eye Gaze Corrector - Installation
echo ==================================
echo.

:: Check Python version
echo Checking Python version...
python --version
if errorlevel 1 (
    echo Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)
echo.

:: Install requirements
echo Installing required packages...
echo This may take a few minutes...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Installation failed. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo ==================================
echo Installation Complete!
echo ==================================
echo.
echo You can now run:
echo   * GUI version: python eye_gaze_corrector_gui.py
echo   * CLI version: python eye_gaze_corrector.py input.mp4 output.mp4
echo.
echo For help: python eye_gaze_corrector.py --help
echo.
pause
