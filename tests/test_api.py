from io import BytesIO

import pandas as pd
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)
client.headers.update({"X-API-Key": "analysis-test-api-key"})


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


def test_upload_excel_xlsx():
    workbook = BytesIO()
    pd.DataFrame({"produto": ["caderno"], "quantidade": [3]}).to_excel(workbook, index=False)
    response = client.post(
        "/datasets/upload",
        files={
            "file": (
                "inventario.xlsx",
                workbook.getvalue(),
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        },
    )

    assert response.status_code == 200
    assert response.json()["name"] == "inventario.xlsx"
    assert response.json()["shape"] == [1, 2]


def test_listar_datasets():
    response = client.get("/datasets/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_rotas_protegidas_rejeitam_sem_credencial():
    anonymous = TestClient(app)
    response = anonymous.get("/datasets/")
    assert response.status_code == 401
