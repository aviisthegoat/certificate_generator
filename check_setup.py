#!/usr/bin/env python3
"""Check if Flask app setup is correct."""

import os
import sys

print("Checking Flask app setup...")
print("=" * 60)

# Check current directory
print(f"Current directory: {os.getcwd()}")
print()

# Check if required files exist
required_files = [
    "app.py",
    "excel_parser.py",
    "cert_generator.py",
    "email_sender.py",
    "requirements.txt"
]

print("Required Python files:")
for f in required_files:
    exists = os.path.exists(f)
    print(f"  {f}: {'✓' if exists else '✗ MISSING'}")
print()

# Check templates directory
templates_dir = "templates"
templates_exists = os.path.isdir(templates_dir)
print(f"Templates directory: {'✓' if templates_exists else '✗ MISSING'}")
if templates_exists:
    templates_files = os.listdir(templates_dir)
    print(f"  Files: {', '.join(templates_files)}")
    for f in ["base.html", "index.html"]:
        exists = os.path.exists(os.path.join(templates_dir, f))
        print(f"    {f}: {'✓' if exists else '✗ MISSING'}")
print()

# Check static directory
static_dir = "static"
static_exists = os.path.isdir(static_dir)
print(f"Static directory: {'✓' if static_exists else '✗ MISSING'}")
if static_exists:
    static_files = os.listdir(static_dir)
    print(f"  Files: {', '.join(static_files)}")
    for f in ["style.css", "app.js"]:
        exists = os.path.exists(os.path.join(static_dir, f))
        print(f"    {f}: {'✓' if exists else '✗ MISSING'}")
print()

# Try importing Flask app
print("Testing Flask app import:")
try:
    from app import app
    print("  ✓ Flask app imports successfully")
    print(f"  Template folder: {app.template_folder}")
    print(f"  Static folder: {app.static_folder}")
except Exception as e:
    print(f"  ✗ Error importing Flask app: {e}")
    sys.exit(1)

print()
print("=" * 60)
if templates_exists and static_exists:
    print("✓ Setup looks good! You can run: python3 app.py")
else:
    print("✗ Missing templates or static directories!")
    print("  Please ensure templates/ and static/ directories exist.")
