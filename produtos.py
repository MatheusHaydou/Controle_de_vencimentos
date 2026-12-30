from datetime import date
from pydantic import BaseModel, ConfigDict


class Produto(BaseModel):
    nome : str
    categoria : str
    vencto : date

class ProdutoSaida(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome : str
    categoria : str
    vencto : date

