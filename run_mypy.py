#!/usr/bin/env python3
"""
Script to run mypy with proper configuration to avoid duplicate module errors
"""

import os
import subprocess
import sys


def run_mypy():
    """Run mypy with proper package configuration"""

    # Change to project root directory
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    os.chdir(project_root)

    # Run mypy with explicit package bases
    cmd = [
        "mypy",
        "--explicit-package-bases",
        "--config-file",
        "mypy.ini",
        "src/",
        "scripts/",
        "tests/" if os.path.exists("tests") else "test_*.py",
    ]

    print("🔍 Running mypy type checking...")
    print(f"   Command: {' '.join(cmd)}")
    print()

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print("✅ mypy passed - no type errors found!")
            return True
        else:
            print("❌ mypy found errors:")
            print(result.stdout)
            if result.stderr:
                print("Stderr:", result.stderr)
            return False

    except FileNotFoundError:
        print("❌ mypy not installed. Install with: pip install mypy")
        return False
    except Exception as e:
        print(f"❌ Error running mypy: {e}")
        return False


if __name__ == "__main__":
    success = run_mypy()
    sys.exit(0 if success else 1)
