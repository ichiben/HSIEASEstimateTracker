@echo off
setlocal

cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    py -m venv .venv
    if errorlevel 1 (
        echo.
        echo Could not create the Python virtual environment.
        pause
        exit /b 1
    )
)

echo Installing or updating required Python packages...
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Could not install the required Python packages.
    pause
    exit /b 1
)

echo.
echo Running HSI EAS calculation...
".venv\Scripts\python.exe" hsieas.py
if errorlevel 1 (
    echo.
    echo The program failed. Check the error above.
)

echo.
pause
endlocal