import os

BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
timeout = int(os.getenv("TIMEOUT", "20"))