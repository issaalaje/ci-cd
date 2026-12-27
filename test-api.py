import httpx
BASE = "http://localhost:8000"

def test_invalid():
    assert httpx.post(BASE + "/predict", json={"text": ""}).status_code == 422

def test_prediction():
    r = httpx.post(BASE + "/predict", json={"text": "I love it!"})
    assert r.status_code == 200
    assert "label" in r.json()  # match your API contract
