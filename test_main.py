from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app


cliente = TestClient(app)

def test_read_main():
    response = cliente.get("/")
    assert response.status_code == 200
    assert response.json()  == {"msg": "Olá"}