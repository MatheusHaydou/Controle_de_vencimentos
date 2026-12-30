from fastapi import FastAPI
from fastapi.testclient import TestClient
from main import app
from produtos import Produto
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from banco import Base, ProdutoDB, get_sessao
from sqlalchemy.pool import StaticPool
import pytest

engine_teste = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool)

Base.metadata.create_all(engine_teste)

def get_sessao_teste():
    with Session(engine_teste) as sessao:
        yield sessao

app.dependency_overrides[get_sessao] = get_sessao_teste
c = TestClient(app)

dados = {"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}

@pytest.fixture(autouse=True)
def banco_limpo():
    Base.metadata.create_all(engine_teste)
    yield
    Base.metadata.drop_all(engine_teste)

@pytest.fixture()
def item_criado(banco_limpo):
    response = c.post("/produtos/", json=dados)
    assert response.status_code == 200

def test_criar_produtos():
    response = c.post("/produtos/", json=dados)
    assert response.status_code == 200
    assert response.json()  == {"id": 1,"nome": "Aluguel", "categoria": "boleto", "vencto": "2026-12-25"}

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

def test_vencimentos_dentro_da_janela(item_criado):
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

def test_fora_da_janela(item_criado):
    janela = {"inicio": "2027-01-01", "fim": "2027-01-10"}
    response = c.get("/vencimentos/", params= janela)
    assert response.status_code == 200
    assert response.json() == []

def test_item_no_inicio(item_criado):
    janela={"inicio":"2026-12-25", "fim":"2026-12-31"}
    response = c.get("/vencimentos/", params=janela)
    assert response.status_code == 200
    assert response.json() == [{"nome": "Aluguel",
                                "vencto": "2026-12-25",
                                "dias_faltando": 0}]

def test_item_no_fim(item_criado):
    janela={"inicio":"2026-12-20", "fim":"2026-12-25"}
    response = c.get("/vencimentos/", params=janela)
    assert response.status_code == 200
    assert response.json() == [{"nome": "Aluguel",
                                "vencto": "2026-12-25",
                                "dias_faltando": 5}]