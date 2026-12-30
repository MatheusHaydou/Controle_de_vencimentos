from fastapi import FastAPI, HTTPException, Depends
from produtos import Produto, ProdutoSaida
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import select
from banco import ProdutoDB, get_sessao

app = FastAPI()

@app.post("/produtos/", response_model=ProdutoSaida)
def criar(produto: Produto, sessao: Session = Depends(get_sessao)):
    novo = ProdutoDB(nome= produto.nome, categoria= produto.categoria, vencto= produto.vencto)
    sessao.add(novo)
    sessao.commit()
    return novo

@app.get("/produtos/", response_model=list[ProdutoSaida])
def listar(sessao: Session = Depends(get_sessao)):
    return sessao.scalars(select(ProdutoDB)).all()

@app.get("/vencimentos/")
async def vencimentos(inicio: date, fim: date, sessao: Session = Depends(get_sessao)):
    proximos = []
    if fim < inicio:
        raise HTTPException(status_code=400, detail="A data final deve ser maior ou igual à inicial.")

    produtos_db = sessao.scalars(select(ProdutoDB)).all()
    for produto in produtos_db:
        if (inicio<=produto.vencto<=fim):

            diferenca = (produto.vencto-inicio).days

            proximos.append({
            "nome": produto.nome,
            "vencto": produto.vencto,
            "dias_faltando": diferenca
        })
            
    
    return proximos


    


