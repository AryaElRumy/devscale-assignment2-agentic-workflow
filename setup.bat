@echo off
echo Setting up Agentic Workflow...
echo.

REM
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.11 or higher from https://python.org
    pause
    exit /b 1
)

REM
uv --version >nul 2>&1
if errorlevel 1 (
    echo Installing uv...
    pip install uv
    if errorlevel 1 (
        echo Error: Failed to install uv
        pause
        exit /b 1
    )
)

REM
echo Installing dependencies...
uv sync
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

REM
if not exist ".env" (
    echo Creating .env file...
    echo OPENAI_API_KEY=your_openai_api_key_here > .env
    echo TAVILY_API_KEY=your_tavily_api_key_here >> .env
    echo.
    echo IMPORTANT: Please edit the .env file and add your actual API keys!
    echo - Get OpenAI API key from: https://platform.openai.com/api-keys
    echo - Get Tavily API key from: https://tavily.com
)

echo.
echo Setup completed successfully!
echo To run the application: uv run python main.py
echo.
pause