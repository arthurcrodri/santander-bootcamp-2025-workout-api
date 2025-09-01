from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models import models
from app.schemas import schemas
from app.database import get_db
from typing import List, Optional
from fastapi_pagination import Page, add_pagination, paginate

router = APIRouter()

@router.post("/", response_model=schemas.AtletaOut, status_code=201)
def create_atleta(atleta: schemas.AtletaIn, db: Session = Depends(get_db)):
    # Busca categoria e centro de treinamento
    categoria = db.query(models.Categoria).filter(models.Categoria.nome == atleta.categoria).first()
    if not categoria:
        raise HTTPException(status_code=400, detail=f"Categoria '{atleta.categoria}' não encontrada.")
    
    centro = db.query(models.CentroTreinamento).filter(models.CentroTreinamento.nome == atleta.centro_treinamento).first()
    if not centro:
        raise HTTPException(status_code=400, detail=f"Centro de treinamento '{atleta.centro_treinamento}' não encontrado.")

    db_atleta = models.Atleta(
        **atleta.dict(exclude={'categoria', 'centro_treinamento'}),
        categoria_id=categoria.id,
        centro_treinamento_id=centro.id
    )
    
    try:
        db.add(db_atleta)
        db.commit()
        db.refresh(db_atleta)
    except IntegrityError:
        db.rollback()
        # Requisito 3: Manipulação de exceção
        raise HTTPException(status_code=303, detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}")

    return schemas.AtletaOut(
        nome=db_atleta.nome,
        categoria=db_atleta.categoria.nome,
        centro_treinamento=db_atleta.centro_treinamento.nome
    )

@router.get("/", response_model=Page[schemas.AtletaGetAll])
def get_all_atletas(
    nome: Optional[str] = Query(None, description="Filtrar por nome do atleta"),
    cpf: Optional[str] = Query(None, description="Filtrar por CPF do atleta"),
    db: Session = Depends(get_db)
):
    query = db.query(models.Atleta)
    if nome:
        query = query.filter(models.Atleta.nome == nome)
    if cpf:
        query = query.filter(models.Atleta.cpf == cpf)
    
    atletas = query.all()
    
    # Requisito 2: Resposta customizada
    atletas_out = [
        schemas.AtletaGetAll(
            nome=a.nome,
            centro_treinamento=a.centro_treinamento.nome,
            categoria=a.categoria.nome
        ) for a in atletas
    ]
    
    # Requisito 4: Paginação
    return paginate(atletas_out)