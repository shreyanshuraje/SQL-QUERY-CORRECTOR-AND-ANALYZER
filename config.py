import os
from dotenv import load_dotenv

class Config:
    """Application configuration settings."""
    NVIDIA_API_BASE_URL = "https://integrate.api.nvidia.com/v1"
    PRIMARY_MODEL = "meta/llama-3.1-8b-instruct"
    FALLBACK_MODEL_1 = "mistralai/mixtral-8x7b-instruct-v0.1"
    FALLBACK_MODEL_2 = "google/gemma-7b-it"

    # UI Configuration
    PAGE_TITLE = "SQL Query Error Corrector & Analyzer"
    PAGE_ICON = "⚡"
    LAYOUT = "wide"
    
    @classmethod
    def get_api_key(cls):
        # Always reload to pick up changes without restarting server
        load_dotenv(override=True)
        return os.getenv("NVIDIA_API_KEY")

    @classmethod
    def validate_config(cls):
        """Check if all required configuration is present."""
        api_key = cls.get_api_key()
        if not api_key or api_key == "your_api_key_here":
            return False, "NVIDIA_API_KEY is not set or is using the default placeholder in .env file."
        return True, "Configuration is valid."
