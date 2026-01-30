# Pytest AI API Testing Framework

End-to-end API test automation framework for AI services using
FastAPI + pytest.

## Tech Stack
- Python
- FastAPI
- pytest
- requests
- Pydantic

## Project Structure


pytest-framework/
│
├── app/ # FastAPI app
├── clients/ # API client wrapper
├── config/ # Config & env handling
├── tests/ # Pytest test cases
└── pytest.ini

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v


## Setup Instructions

Always run everything inside the venv:

source .venv/bin/activate
pip install -r requirements.txt
pytest

to start the fastapi app in terminal

python -m uvicorn app.main:app --reload


🌐 Open API Docs (from Windows browser)

Once it’s running:

👉 http://localhost:8000/docs

👉 http://localhost:8000/redoc

You should now see:

/health

/ask

/rag/ask