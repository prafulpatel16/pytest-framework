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