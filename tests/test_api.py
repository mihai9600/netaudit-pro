from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/api/health").json() == {"status": "ok"}

def test_upload():
    response = client.post("/api/configs/analyze", files={"file": ("router.cfg", b"configure\n    router\n", "text/plain")})
    assert response.status_code == 200
    assert response.json()["summary"]["line_count"] == 2
    assert response.json()["findings"] == []

def test_reject_extension():
    response = client.post("/api/configs/analyze", files={"file": ("router.exe", b"bad", "application/octet-stream")})
    assert response.status_code == 400
