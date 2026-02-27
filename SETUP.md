# Quick Setup Guide

## Find and Navigate to Project Directory

The project is located at:
```
~/Desktop/Desktop - Aviral's MacBook Air (2)/Work:SS/studentlife-ops
```

**To navigate there, use quotes:**

```bash
cd ~/Desktop/"Desktop - Aviral's MacBook Air (2)"/"Work:SS"/studentlife-ops
```

**Or use tab completion:**
```bash
cd ~/Desktop/
cd Desktop\ -\ Aviral\'s\ MacBook\ Air\ \(2\)/
cd Work:SS/
cd studentlife-ops/
```

## Install Dependencies

Once in the project directory:

```bash
# Option 1: Install with --user flag
pip3 install --user -r requirements.txt

# Option 2: Use virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the App

```bash
python3 app.py
```

Then open your browser to: `http://127.0.0.1:5000`
