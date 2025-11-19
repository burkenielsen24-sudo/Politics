#!/usr/bin/env python3
"""
test_smoke.py

Smoke tests for CN-003.2a.1 quantum interference simulations.
Ensures scripts run with --dry-run flag without errors.

Usage:
    pytest test_smoke.py --dry-run
"""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
EXAMPLES_DIR = PROJECT_ROOT / "examples"


def test_double_slit_safe_dry_run():
    """Test that double_slit_safe.py runs successfully in dry-run mode."""
    script = EXAMPLES_DIR / "double_slit_safe.py"
    assert script.exists(), f"Script not found: {script}"
    
    result = subprocess.run(
        [sys.executable, str(script), "--dry-run"],
        capture_output=True,
        text=True,
        timeout=30
    )
    
    assert result.returncode == 0, f"Script failed:\n{result.stderr}"
    assert "✅ DRY-RUN MODE" in result.stdout, "Dry-run mode not detected"
    assert "✅ Simulation complete!" in result.stdout, "Simulation did not complete"
    assert "Initial norm:" in result.stdout, "Norm check missing"


def test_double_slit_safe_help():
    """Test that double_slit_safe.py --help works."""
    script = EXAMPLES_DIR / "double_slit_safe.py"
    
    result = subprocess.run(
        [sys.executable, str(script), "--help"],
        capture_output=True,
        text=True,
        timeout=10
    )
    
    assert result.returncode == 0, f"Help failed:\n{result.stderr}"
    assert "--dry-run" in result.stdout, "--dry-run flag not documented"
    assert "--allow-production" in result.stdout, "--allow-production flag not documented"


def test_imports():
    """Test that required packages are importable."""
    required_packages = ["numpy", "matplotlib", "scipy"]
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError as e:
            pytest.fail(f"Required package '{package}' not installed: {e}")


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-v"]))
