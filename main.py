from fastapi import FastAPI, HTTPException
from produtos import Produto
from datetime import date


app = FastAPI()

bd_memoria : list[Produto] = []

@app.post("/produtos/")
async def criar_produto(produto: Produto):
    bd_memoria.append(produto)
    return produto

@app.get("/produtos/")
async def listar_produto():
    return bd_memoria

@app.get("/vencimentos/")
async def vencimentos(inicio: date, fim: date):
    proximos = []
    if fim < inicio:
        raise HTTPException(status_code=400, detail="A data final deve ser maior ou igual à inicial.")
    
    for produto in bd_memoria:
        if (inicio<=produto.vencto<=fim):

            diferenca = (produto.vencto-inicio).days

            proximos.append({
            "nome": produto.nome,
            "vencto": produto.vencto,
            "dias_faltando": diferenca
        })

    
    return proximos
    
    
