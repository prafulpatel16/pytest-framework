# Test the /ask endpoint of the AI API

# Happy path - 200

def test_ask_happy_path(api_client):
    payload = {
        "prompt": "Tell me a joke about computers."
    }
    r = api_client.post("/ask", json=payload)
    assert r.status_code == 200, f"Expected 200, got {r.status_code}"
    data = r.json()
    assert "answer" in data, "Missing answer in response"
    assert isinstance(data["answer"], str), "Answer is not a string"

# Missing prompt - 422 validation error 422 = schema error

def test_ask_missing_prompt(api_client):
    r = api_client.post("/ask", json={})
    assert r.status_code == 422, f"Expected 422, got {r.status_code}"

# Empty prompt - 400 (business validation) 400 = business rule violation
def test_ask_empty_prompt(api_client):
    payload = {
        "prompt": "   "
    }
    r = api_client.post("/ask", json=payload)
    assert r.status_code == 400, f"Expected 400, got {r.status_code}"
    data = r.json()
    assert data.get("detail") == "Prompt cannot be empty", f"Unexpected error detail: {data}"






