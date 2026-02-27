# Quick Start Guide

## Navigate to Project Directory

The colon (`:`) in "Work:SS" can cause issues. Use one of these methods:

### Method 1: Step by step (recommended)
```bash
cd ~/Desktop
cd "Desktop - Aviral's MacBook Air (2)"
cd "Work:SS"
cd studentlife-ops
```

### Method 2: Use the helper script
```bash
cd ~/Desktop/"Desktop - Aviral's MacBook Air (2)"/"Work:SS"/studentlife-ops
source navigate.sh
```

### Method 3: Escape the colon
```bash
cd ~/Desktop/"Desktop - Aviral's MacBook Air (2)"/"Work:SS"/studentlife-ops
```

### Method 4: Use tab completion
Type `cd ~/Desktop/` then press Tab to auto-complete each directory name.

## Install Dependencies

Once you're in the `studentlife-ops` directory:

```bash
# Check you're in the right place
pwd
ls -la requirements.txt

# Install dependencies
pip3 install --user -r requirements.txt
```

If you get permission errors, use a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the App

```bash
python3 app.py
```

Then open your browser to: **http://127.0.0.1:5000**

## Troubleshooting

If you still can't navigate:
1. Open Finder
2. Navigate to: Desktop → "Desktop - Aviral's MacBook Air (2)" → "Work:SS" → studentlife-ops
3. Right-click the folder → Services → New Terminal at Folder (or drag folder to Terminal)
