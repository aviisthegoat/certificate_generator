#!/bin/bash
# Helper script to navigate to the project directory

cd ~/Desktop
cd "Desktop - Aviral's MacBook Air (2)"
cd "Work:SS"
cd studentlife-ops

echo "Current directory: $(pwd)"
echo ""
echo "Files in this directory:"
ls -la
echo ""
echo "To install dependencies, run:"
echo "  pip3 install --user -r requirements.txt"
echo ""
echo "Or use virtual environment:"
echo "  python3 -m venv venv"
echo "  source venv/bin/activate"
echo "  pip install -r requirements.txt"
echo ""
echo "Then run the app:"
echo "  python3 app.py"
