"""
Configuration management for the Python agent
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(env_path)


class Config:
    """Application configuration"""

    # API Configuration
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    # Model Configuration
    MODEL = "claude-opus-4-5-20251101"  # Latest Claude model

    # Project Configuration
    PROJECT_ROOT = Path(__file__).parent.parent.parent

    @staticmethod
    def validate():
        """Validate required configuration"""
        if not Config.ANTHROPIC_API_KEY:
            raise ValueError(
                "ANTHROPIC_API_KEY environment variable not set. "
                "Please copy .env.example to .env and add your API key."
            )
        print("✓ Configuration validated successfully")


if __name__ == "__main__":
    Config.validate()
