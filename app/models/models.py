from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Categoria(Base):
    __tablename__ = 'categorias'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(40), unique=True, nullable=False)
    atletas = relationship("Atleta", back_populates="categoria")

class CentroTreinamento(Base):
    __tablename__ = 'centros_treinamento'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(20), unique=True, nullable=False)
    endereco = Column(String(60), nullable=False)
    proprietario = Column(String(30), nullable=False)
    atletas = relationship("Atleta", back_populates="centro_treinamento")

class Atleta(Base):
    __tablename__ = 'atletas'
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(50), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    idade = Column(Integer, nullable=False)
    peso = Column(Float(10, 2), nullable=False)
    altura = Column(Float(10, 2), nullable=False)
    sexo = Column(String(1), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    categoria_id = Column(Integer, ForeignKey('categorias.id'), nullable=False)
    centro_treinamento_id = Column(Integer, ForeignKey('centros_treinamento.id'), nullable=False)

    categoria = relationship("Categoria", back_populates="atletas")
    centro_treinamento = relationship("CentroTreinamento", back_populates="atletas")