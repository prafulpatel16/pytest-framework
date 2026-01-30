
def test_health_check(api_client):
    r = api_client.get("/health")
    assert r.status_code == 200, f"Expected 200, got {r.status_code}"
    data = r.json()
    assert data.get("status") == "ok", f"Unexpected health status: {data}"