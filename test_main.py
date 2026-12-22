from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app
from produtos import Produto
import pytest


c = TestClient(app)

dados = {"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}

def test_criar_produtos():
    response = c.post("/produtos/", json=dados)
    assert response.status_code == 200
    assert response.json()  == {"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}

def test_listar_produtos():
    response = c.post("/produtos/", json=dados)
    response = c.get("/produtos/")
    assert response.status_code == 200
    assert response.json()

@pytest.mark.parametrize(
        "dados_ruins",
        [
        {"nome": "Aluguel", "categoria": "boleto",},
        {"nome": "Aluguel", "categoria": "boleto", "vencto": "amanhã"}],
        ids=["sem_vencimento", "data_invalida"]
)

    
def test_dados_invalidos(dados_ruins):
    response = c.post("/produtos/", json = dados_ruins)
    assert response.status_code == 422
    assert response.json()