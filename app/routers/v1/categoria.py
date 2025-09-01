from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import models
from app.schemas import schemas
from app.database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.CategoriaOut, status_code=201)
def create_categoria(categoria: schemas.CategoriaIn, db: Session = Depends(get_db)):
    db_categoria = models.Categoria(nome=categoria.nome)
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    return db_categoria