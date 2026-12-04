@echo off
:: Build script for HSE Dashboard Lightweight EXE
:: Run this script in Windows Command Prompt or PowerShell

echo ========================================
echo HSE Dashboard Lightweight - Build EXE
echo ========================================

:: Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found in PATH
    pause
    exit /b 1
)

:: Install lightweight dependencies
echo [1/4] Installing Python dependencies...
pip install -r backend\requirements_light.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

:: Create a clean build directory
echo [2/4] Cleaning previous build artifacts...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"

:: Build the EXE with PyInstaller
echo [3/4] Building HSE_Dashboard.exe with PyInstaller...
pyinstaller hse_dashboard.spec --clean --noconfirm
if errorlevel 1 (
    echo ERROR: PyInstaller build failed
    pause
    exit /b 1
)

:: Verify the EXE was created
echo [4/4] Verifying output...
if exist "dist\HSE_Dashboard.exe" (
    echo ========================================
    echo BUILD SUCCESSFUL!
    echo ========================================
    echo Output: dist\HSE_Dashboard.exe
    echo Size:
    dir "dist\HSE_Dashboard.exe"
    echo.
    echo To run: double-click dist\HSE_Dashboard.exe
    echo The app will open a browser at http://127.0.0.1:8000/ui
    echo Database file: hse_dashboard.db (created next to the exe)
    echo ========================================
) else (
    echo ERROR: HSE_Dashboard.exe was not created
    pause
    exit /b 1
)

pause
