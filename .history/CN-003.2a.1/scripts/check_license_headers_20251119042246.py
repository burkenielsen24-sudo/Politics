#!/usr/bin/env python3
"""
check_license_headers.py

Validates that all Python source files contain license headers.

Usage:
    python scripts/check_license_headers.py
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
REQUIRED_HEADER = "License: MIT"


def check_file(filepath):
    """Check if a Python file contains the required license header."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read(500)  # Check first 500 chars
        
    if REQUIRED_HEADER in content:
        return True
    else:
        print(f"❌ Missing license header: {filepath}")
        return False


def main():
    """Check all Python files in the project."""
    python_files = list(PROJECT_ROOT.rglob("*.py"))
    
    # Exclude test files and __init__.py
    python_files = [
        f for f in python_files 
        if not f.name.startswith("test_") and f.name != "__init__.py"
    ]
    
    if not python_files:
        print("⚠️  No Python files found to check")
        return 0
    
    print(f"Checking {len(python_files)} Python files for license headers...")
    
    failed = []
    for filepath in python_files:
        if not check_file(filepath):
            failed.append(filepath)
    
    if failed:
        print(f"\n❌ {len(failed)} file(s) missing license headers")
        print("\nAdd this to the top of each file:")
        print(f'"""\n{REQUIRED_HEADER} (see LICENSE)\n"""')
        return 1
    else:
        print(f"✅ All {len(python_files)} files have license headers")
        return 0


if __name__ == "__main__":
    sys.exit(main())
