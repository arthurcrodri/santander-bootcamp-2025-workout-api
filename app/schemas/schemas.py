from pydantic import BaseModel, Field
from typing import Optional

# Schemas para Categoria
class CategoriaIn(BaseModel):
    nome: str = Field(..., description="Nome da categoria", max_length=40)

class CategoriaOut(CategoriaIn):
    id: int

# Schemas para Centro de Treinamento
class CentroTreinamentoIn(BaseModel):
    nome: str = Field(..., description="Nome do centro de treinamento", max_length=20)
    endereco: str = Field(..., max_length=60)
    proprietario: str = Field(..., max_length=30)

class CentroTreinamentoOut(CentroTreinamentoIn):
    id: int

# Schemas para Atleta
class AtletaIn(BaseModel):
    nome: str = Field(..., max_length=50)
    cpf: str = Field(..., max_length=11)
    idade: int
    peso: float
    altura: float
    sexo: str = Field(..., max_length=1)
    categoria: str
    centro_treinamento: str

class AtletaOut(BaseModel):
    nome: str
    centro_treinamento: str
    categoria: str

class AtletaGetAll(BaseModel):
    nome: str
    centro_treinamento: str
    categoria: str