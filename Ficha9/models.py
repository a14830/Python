from sqlalchemy import create_engine, collumn, Integer, String, Float,Boolean, date, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite:///encomendas.db")
Base = declarative_base()

class Cliente(Base):
    __tablename__ = "clientes"
    id = collumn("id", Integer,primary_key=True,autoincrement=True)
    nome = collumn("nome", String(75),nullable=False)
    email = collumn("email", String(100),unique=True)
    telemovel = collumn("telemovel", String(9))

    def __init__(self,nm,ema,tlm):
        self.nome = nm
        self.email = ema
        self.telemovel = tlm

        def __str__(self):
            return f"{self.nome} ({self.email}) - Contato: {self.telemovel}"

    class Produto(Base):
        __tablename__ = "clientes"
        id = collumn("id", Integer,primary_key=True,autoincrement=True)
        produto = collumn("produto", String(75),nullable=False)

    class Encomendas(Base):
        __tablename__ = "Encomendas"
        cliente = collumn("cliente",ForeignKey("clientes.id"))
        data = collumn("data",Date)
        estado = collumn("estado",String(15),default="pendente")

        def __init__ (self,cliente,data,estado="pendente"):
            self.cliente = cliente 
            self.data = data
            self.estado = estado
    