#!/usr/bin/env python3
"""
Setup script for the ToDo API project.
This script helps set up the virtual environment and install dependencies.
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description):
    """Run a command and handle errors."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False


def main():
    """Main setup function."""
    print("🚀 Setting up ToDo API project...")
    
    # Check if Python is available
    if not run_command("python --version", "Checking Python version"):
        print("❌ Python is not installed or not in PATH")
        sys.exit(1)
    
    # Create virtual environment
    if not run_command("python -m venv venv", "Creating virtual environment"):
        print("❌ Failed to create virtual environment")
        sys.exit(1)
    
    # Determine activation script path
    if os.name == 'nt':  # Windows
        activate_script = "venv\\Scripts\\activate"
        pip_command = "venv\\Scripts\\pip"
    else:  # macOS/Linux
        activate_script = "venv/bin/activate"
        pip_command = "venv/bin/pip"
    
    # Upgrade pip first
    if not run_command(f"{pip_command} install --upgrade pip", "Upgrading pip"):
        print("⚠️  Warning: Failed to upgrade pip, continuing anyway...")
    
    # Install dependencies with pre-compiled wheels
    if not run_command(f"{pip_command} install --only-binary=all -r requirements.txt", "Installing dependencies"):
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Activate the virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Start MongoDB (if not already running)")
    print("3. Run the application:")
    print("   uvicorn app.main:app --reload")
    print("4. Visit http://localhost:8000/docs for API documentation")


if __name__ == "__main__":
    main()
