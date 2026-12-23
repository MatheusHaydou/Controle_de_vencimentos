from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app, bd_memoria
from produtos import Produto
import pytest

c = TestClient(app)

dados = {"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}


@pytest.fixture(autouse=True)
def limpar_lista():
    bd_memoria.clear()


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

def test_vencimentos_dentro_da_janela():
    response = c.post("/produtos/", json=dados)

    janela={"inicio":"2026-12-20", "fim":"2026-12-31"}
    response = c.get("/vencimentos/", params=janela)
    assert response.status_code == 200
    assert response.json() == [{"nome": "Aluguel",
                                "vencto": "2026-12-25",
                                "dias_faltando": 5}]

def test_vencimentos_invertidos():
    janela={"inicio":"2026-12-31", "fim":"2026-12-20"}  
    response = c.get("/vencimentos/", params=janela)
    assert response.status_code == 400
    assert response.json() == {"detail": "A data final deve ser maior ou igual à inicial."}