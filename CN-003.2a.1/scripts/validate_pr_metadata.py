#!/usr/bin/env python3
"""
validate_pr_metadata.py

Validates that PR descriptions contain required metadata fields.

Usage:
    python scripts/validate_pr_metadata.py
    
Environment variables:
    GITHUB_EVENT_PATH: Path to GitHub event JSON (auto-set by GitHub Actions)
"""

import sys
import json
import os
from pathlib import Path

REQUIRED_FIELDS = [
    "Module:",
    "Entry Type:",
    "Difficulty:",
    "License:",
    "Maintainer:",
    "Technical reviewer:",
    "Ethics reviewer:"
]


def validate_pr_body(body):
    """Check if PR body contains all required metadata fields."""
    if not body:
        print("❌ PR body is empty")
        return False
    
    missing = []
    for field in REQUIRED_FIELDS:
        if field not in body:
            missing.append(field)
    
    if missing:
        print("❌ Missing required metadata fields:")
        for field in missing:
            print(f"   - {field}")
        return False
    
    print("✅ All required metadata fields present")
    return True


def main():
    """Validate PR metadata from GitHub Actions event."""
    event_path = os.getenv("GITHUB_EVENT_PATH")
    
    if not event_path:
        print("⚠️  Not running in GitHub Actions (GITHUB_EVENT_PATH not set)")
        print("   Skipping validation")
        return 0
    
    with open(event_path, 'r') as f:
        event = json.load(f)
    
    pr_body = event.get("pull_request", {}).get("body", "")
    
    if validate_pr_body(pr_body):
        return 0
    else:
        print("\nPlease update your PR description to include all required fields.")
        print("See .github/PULL_REQUEST_TEMPLATE.md for the template.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
