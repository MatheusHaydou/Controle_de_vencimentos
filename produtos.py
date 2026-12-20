from datetime import date
from fastapi import FastAPI
from pydantic import BaseModel

class Produto(BaseModel):
    nome : str
    categoria : str
    vencto : date

