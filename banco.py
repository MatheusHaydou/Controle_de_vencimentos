from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from datetime import date
from dotenv import load_dotenv
import os

load_dotenv()
url = os.getenv("conexao", "sqlite:///vencimentos.db")
engine = create_engine(url)

class Base(DeclarativeBase):
    pass

class ProdutoDB(Base):
    __tablename__ = "produtos"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    categoria: Mapped[str]
    vencto: Mapped[date]

Base.metadata.create_all(engine)

def get_sessao():
    with Session(engine) as sessao:
        yield sessao