from sqlalchemy import Column, Integer, String, Numeric, Date
from database import Base

class Concurso(Base):
    __tablename__ = "concurso"

    id = Column(Integer, primary_key=True)
    orgao = Column(String(150), nullable=False)
    cargo = Column(String(150), nullable=False)
    remuneracao = Column(Numeric(12, 2), nullable=True)
    lotacao = Column(String(150), nullable=True)
    vagas = Column(Integer, nullable=True)
    status = Column(String(30), nullable=False)
    inicio_inscricoes = Column(Date, nullable=True)
    fim_inscricoes = Column(Date, nullable=True)
    data_prova = Column(Date, nullable=True)
    link_edital = Column(String(500), nullable=True)