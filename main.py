from fastapi import FastAPI
from produtos import Produto


app = FastAPI()

bd_memoria : list[Produto] = []

app = FastAPI()
@app.post("/produtos/")
async def criar_produto(produto: Produto):
    bd_memoria.append(produto)
    return produto

@app.get("/produtos/")
async def listar_produto():
    return bd_memoria
