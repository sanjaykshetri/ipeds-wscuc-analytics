#!/usr/bin/env python3
"""
Setup Verification Script for IPEDS WSCUC Analytics Project
Run this to verify your environment is ready.
"""

import sys
from pathlib import Path

def check_python_version():
    """Check Python version is 3.8 or higher"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor} (Need 3.8+)")
        return False

def check_directories():
    """Check required directories exist"""
    required_dirs = [
        "data/raw",
        "data/processed",
        "notebooks",
        "powerbi",
        "docs"
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✓ {dir_path}/ exists")
        else:
            print(f"✗ {dir_path}/ missing")
            all_exist = False
    
    return all_exist

def check_required_files():
    """Check required files exist"""
    required_files = [
        "README.md",
        "requirements.txt",
        ".gitignore",
        "notebooks/01_download_ipeds.ipynb",
        "notebooks/02_clean_transform.ipynb",
        "notebooks/03_validation_checks.ipynb",
        "notebooks/config.py",
        "docs/methodology.md",
        "docs/powerbi_implementation.md",
        "docs/QUICKSTART.md",
        "docs/interview_prep.md",
        "docs/cover_letter_template.md"
    ]
    
    all_exist = True
    for file_path in required_files:
        path = Path(file_path)
        if path.exists():
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} missing")
            all_exist = False
    
    return all_exist

def check_packages():
    """Check required Python packages are installed"""
    required_packages = [
        "pandas",
        "numpy",
        "requests",
        "jupyter",
        "matplotlib",
        "seaborn"
    ]
    
    all_installed = True
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} installed")
        except ImportError:
            print(f"✗ {package} not installed")
            all_installed = False
    
    return all_installed

def main():
    """Run all verification checks"""
    print("=" * 60)
    print("IPEDS WSCUC Analytics - Setup Verification")
    print("=" * 60)
    
    print("\n1. Checking Python Version...")
    python_ok = check_python_version()
    
    print("\n2. Checking Directory Structure...")
    dirs_ok = check_directories()
    
    print("\n3. Checking Required Files...")
    files_ok = check_required_files()
    
    print("\n4. Checking Python Packages...")
    packages_ok = check_packages()
    
    print("\n" + "=" * 60)
    if python_ok and dirs_ok and files_ok and packages_ok:
        print("✓ ALL CHECKS PASSED - You're ready to go!")
        print("\nNext Steps:")
        print("1. Read PROJECT_SUMMARY.md for execution plan")
        print("2. Start with docs/QUICKSTART.md")
        print("3. Run notebooks/02_clean_transform.ipynb")
    else:
        print("✗ SOME CHECKS FAILED - Fix issues above")
        print("\nCommon fixes:")
        if not packages_ok:
            print("- Run: pip install -r requirements.txt")
        if not dirs_ok or not files_ok:
            print("- Verify you're in the project root directory")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
