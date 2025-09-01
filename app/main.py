from fastapi import FastAPI
from fastapi_pagination import add_pagination
from app.routers.v1 import atleta, categoria, centro_treinamento
from app.database import engine, Base

# Cria as tabelas no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(title="WorkoutAPI")

# Include routers
app.include_router(atleta.router, prefix="/v1/atletas", tags=["atletas"])
app.include_router(categoria.router, prefix="/v1/categorias", tags=["categorias"])
app.include_router(centro_treinamento.router, prefix="/v1/centros_treinamento", tags=["centros_treinamento"])

# Adiciona o middleware de paginação
add_pagination(app)