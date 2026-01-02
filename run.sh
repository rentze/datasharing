#!/bin/bash
# Launcher script for Python Agent (Linux/Mac)

echo "======================================"
echo "Python Agent - Autonomous Launcher"
echo "======================================"
echo ""

# Find Python 3.10+
PYTHON_CMD=""

for cmd in python3.13 python3.12 python3.11 python3.10 python3 python; do
    if command -v $cmd &> /dev/null; then
        VERSION=$($cmd --version 2>&1 | grep -oP '\d+\.\d+' | head -1)
        MAJOR=$(echo $VERSION | cut -d. -f1)
        MINOR=$(echo $VERSION | cut -d. -f2)

        if [ "$MAJOR" -ge 3 ] && [ "$MINOR" -ge 10 ]; then
            PYTHON_CMD=$cmd
            echo "✓ Found $cmd (version $VERSION)"
            break
        fi
    fi
done

if [ -z "$PYTHON_CMD" ]; then
    echo "ERROR: Python 3.10 or higher not found!"
    echo "Please install Python 3.10+ from https://www.python.org/downloads/"
    read -p "Press Enter to exit..."
    exit 1
fi

# Launch the agent
echo ""
echo "Launching Python Agent..."
echo ""

$PYTHON_CMD main.py "$@"
