import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_crear_contacto():
    response = client.post("/contactos", json={
        "nombre": "Ana",
        "telefono": "123",
        "email": "ana@mail.com"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Ana"

def test_listar_contactos():
    response = client.get("/contactos")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
