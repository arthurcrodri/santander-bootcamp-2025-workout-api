from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.models import models
from app.schemas import schemas
from app.database import get_db

router = APIRouter()

@router.post(
    "/", 
    response_model=schemas.CentroTreinamentoOut, 
    summary="Criar um novo Centro de Treinamento",
    status_code=status.HTTP_201_CREATED
)
def create_centro_treinamento(
    centro_treinamento: schemas.CentroTreinamentoIn, 
    db: Session = Depends(get_db)
):
    """
    Cria um novo centro de treinamento no banco de dados.

    - **nome**: Nome do centro (deve ser único).
    - **endereco**: Endereço do centro.
    - **proprietario**: Nome do proprietário.
    """
    # Verifica se já existe um centro com o mesmo nome
    db_centro = db.query(models.CentroTreinamento).filter(
        models.CentroTreinamento.nome == centro_treinamento.nome
    ).first()

    if db_centro:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail=f"Já existe um centro de treinamento com o nome: {centro_treinamento.nome}"
        )

    db_centro_treinamento = models.CentroTreinamento(**centro_treinamento.model_dump())
    db.add(db_centro_treinamento)
    db.commit()
    db.refresh(db_centro_treinamento)
    
    return db_centro_treinamento


@router.get(
    "/", 
    response_model=List[schemas.CentroTreinamentoOut],
    summary="Consultar todos os Centros de Treinamento",
    status_code=status.HTTP_200_OK
)
def get_all_centros_treinamento(db: Session = Depends(get_db)):
    """
    Retorna uma lista de todos os centros de treinamento cadastrados.
    """
    centros = db.query(models.CentroTreinamento).all()
    return centros


@router.get(
    "/{id}", 
    response_model=schemas.CentroTreinamentoOut,
    summary="Consultar um Centro de Treinamento pelo ID",
    status_code=status.HTTP_200_OK
)
def get_centro_treinamento_by_id(id: int, db: Session = Depends(get_db)):
    """
    Retorna os detalhes de um centro de treinamento específico com base no seu ID.
    """
    centro = db.query(models.CentroTreinamento).filter(models.CentroTreinamento.id == id).first()
    
    if not centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Centro de treinamento com ID {id} não encontrado."
        )
        
    return centro