"""
Autonomous setup module for Python agent

This module handles automatic dependency installation and environment setup.
"""

import os
import sys
import subprocess
from pathlib import Path


class AutoSetup:
    """Autonomous setup handler"""

    def __init__(self):
        self.project_root = Path(__file__).parent.parent.parent
        self.venv_path = self.project_root / "venv"
        self.requirements_file = self.project_root / "requirements.txt"
        self.env_file = self.project_root / ".env"
        self.env_example = self.project_root / ".env.example"

    def check_python_version(self):
        """Check if Python version is 3.10 or higher"""
        if sys.version_info < (3, 10):
            print(f"ERROR: Python 3.10 or higher required. You have {sys.version}")
            return False
        print(f"✓ Python version: {sys.version.split()[0]}")
        return True

    def setup_virtual_environment(self):
        """Create virtual environment if it doesn't exist"""
        if self.venv_path.exists():
            print("✓ Virtual environment already exists")
            return True

        print("Creating virtual environment...")
        try:
            subprocess.run(
                [sys.executable, "-m", "venv", str(self.venv_path)],
                check=True,
                capture_output=True
            )
            print("✓ Virtual environment created")
            return True
        except subprocess.CalledProcessError as e:
            print(f"ERROR: Failed to create virtual environment: {e}")
            return False

    def get_pip_executable(self):
        """Get the pip executable path for the virtual environment"""
        if sys.platform == "win32":
            return self.venv_path / "Scripts" / "pip.exe"
        else:
            return self.venv_path / "bin" / "pip"

    def check_dependencies_installed(self):
        """Check if required dependencies are installed"""
        try:
            import claude_agent_sdk
            import anyio
            import dotenv
            import docx
            print("✓ All core dependencies installed")
            return True
        except ImportError:
            print("⚠ Some dependencies are missing")
            return False

    def install_dependencies(self):
        """Install dependencies from requirements.txt"""
        if not self.requirements_file.exists():
            print("ERROR: requirements.txt not found")
            return False

        print("Installing dependencies...")
        try:
            # Use the current Python interpreter's pip
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "-q", "-r", str(self.requirements_file)],
                check=True,
                capture_output=False
            )
            print("✓ Dependencies installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"ERROR: Failed to install dependencies: {e}")
            return False

    def setup_environment_file(self):
        """Setup .env file if it doesn't exist"""
        if self.env_file.exists():
            print("✓ .env file exists")
            return True

        if not self.env_example.exists():
            print("WARNING: .env.example not found")
            return False

        print("Setting up .env file...")
        try:
            # Copy .env.example to .env
            with open(self.env_example, 'r') as src:
                content = src.read()

            with open(self.env_file, 'w') as dst:
                dst.write(content)

            print("✓ .env file created from .env.example")
            print("\n" + "=" * 60)
            print("IMPORTANT: Please edit .env file and add your Anthropic API key!")
            print("Get your API key from: https://console.anthropic.com")
            print("=" * 60 + "\n")
            return True
        except Exception as e:
            print(f"ERROR: Failed to create .env file: {e}")
            return False

    def verify_api_key(self):
        """Check if API key is configured"""
        from dotenv import load_dotenv
        load_dotenv(self.env_file)

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key or api_key == "your-api-key-here":
            print("\n" + "=" * 60)
            print("WARNING: ANTHROPIC_API_KEY not configured in .env file")
            print("=" * 60)
            print("Please:")
            print("1. Get your API key from: https://console.anthropic.com")
            print("2. Edit .env file and set: ANTHROPIC_API_KEY=your-key-here")
            print("3. Restart the application")
            print("=" * 60 + "\n")
            return False

        print("✓ API key configured")
        return True

    def run_setup(self, skip_api_check=False):
        """Run complete autonomous setup"""
        print("\n" + "=" * 60)
        print("Python Agent - Autonomous Setup")
        print("=" * 60 + "\n")

        # Check Python version
        if not self.check_python_version():
            return False

        # Check and install dependencies
        if not self.check_dependencies_installed():
            print("\nInstalling required dependencies...")
            if not self.install_dependencies():
                return False

            # Verify installation
            if not self.check_dependencies_installed():
                print("ERROR: Dependencies installation verification failed")
                return False

        # Setup environment file
        if not self.setup_environment_file():
            return False

        # Verify API key (optional for GUI mode)
        if not skip_api_check:
            if not self.verify_api_key():
                return False

        print("\n" + "=" * 60)
        print("Setup completed successfully!")
        print("=" * 60 + "\n")
        return True


def run_autonomous_setup(skip_api_check=False):
    """Run autonomous setup and return success status"""
    setup = AutoSetup()
    return setup.run_setup(skip_api_check=skip_api_check)


if __name__ == "__main__":
    run_autonomous_setup()
