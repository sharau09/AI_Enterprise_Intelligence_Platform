"""Configuration loaded from environment variables; never commit API keys."""
import os

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
# Backwards-compatible alias for older modules.
API_KEY = GEMINI_API_KEY
