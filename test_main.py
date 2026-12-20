from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app
from produtos import Produto


c = TestClient(app)

dados = {"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}

def test_criar_produtos():
    response = c.post("/produtos/", json=dados)
    assert response.status_code == 200
    assert response.json()  == {"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}

   
