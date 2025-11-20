import os

class Config:
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY") or "NO_KEY_PROVIDED"
    MODEL_NAME = os.environ.get("MODEL_NAME") or "gpt-5-nano"
