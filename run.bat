@echo off
REM Launcher script for Python Agent (Windows)

echo ======================================
echo Python Agent - Autonomous Launcher
echo ======================================
echo.

REM Try to find Python
where python >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo Found Python
    python --version
    echo.
    echo Launching Python Agent...
    echo.
    python main.py %*
) else (
    echo ERROR: Python not found!
    echo Please install Python 3.10 or higher from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
