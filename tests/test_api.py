from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200


def test_upload_e_profile():
    r = client.post("/datasets/upload", files={"file": ("data.csv", b"a,b\n1,2", "text/csv")})
    assert r.status_code == 200
    did = r.json()["id"]
    r2 = client.get(f"/datasets/{did}/profile")
    assert r2.status_code == 200
    assert r2.json()["id"] == did
