#!/usr/bin/env python3
"""Simple launcher script for the Flask app."""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    try:
        from app import app
        print("=" * 60)
        print("Certificate Generator + Email Automation")
        print("=" * 60)
        print("\nStarting Flask server...")
        print("Open your browser to: http://127.0.0.1:5000")
        print("\nPress Ctrl+C to stop the server\n")
        app.run(debug=True, host="127.0.0.1", port=5000)
    except ImportError as e:
        print(f"Error importing Flask app: {e}")
        print("\nPlease install dependencies:")
        print("  pip3 install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)
