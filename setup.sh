#!/bin/bash

echo "Setting up Agentic Workflow..."
echo

if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.11 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
REQUIRED_VERSION="3.11"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo "Error: Python 3.11 or higher is required. Found: $PYTHON_VERSION"
    exit 1
fi

if ! command -v uv &> /dev/null; then
    echo "Installing uv..."
    pip3 install uv
    if [ $? -ne 0 ]; then
        echo "Error: Failed to install uv"
        exit 1
    fi
fi

echo "Installing dependencies..."
uv sync
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cat > .env << EOF
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
EOF
    echo
    echo "IMPORTANT: Please edit the .env file and add your actual API keys!"
    echo "- Get OpenAI API key from: https://platform.openai.com/api-keys"
    echo "- Get Tavily API key from: https://tavily.com"
fi

echo
echo "Setup completed successfully!"
echo "To run the application: uv run python main.py"
echo