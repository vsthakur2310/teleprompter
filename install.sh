#!/bin/bash

echo "=================================="
echo "Eye Gaze Corrector - Installation"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 not found. Please install pip first."
    exit 1
fi

echo "✅ pip3 is installed"
echo ""

# Install requirements
echo "Installing required packages..."
echo "This may take a few minutes..."
echo ""

pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================="
    echo "✅ Installation Complete!"
    echo "=================================="
    echo ""
    echo "You can now run:"
    echo "  • GUI version: python3 eye_gaze_corrector_gui.py"
    echo "  • CLI version: python3 eye_gaze_corrector.py input.mp4 output.mp4"
    echo ""
    echo "For help: python3 eye_gaze_corrector.py --help"
else
    echo ""
    echo "❌ Installation failed. Please check the error messages above."
    exit 1
fi
