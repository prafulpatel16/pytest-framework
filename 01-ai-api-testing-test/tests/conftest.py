import pytest
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from clients.api_client import ApiClient
from config.config import BASE_URL, timeout



@pytest.fixture
def api_client():
    return ApiClient(BASE_URL, timeout)