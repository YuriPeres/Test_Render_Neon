from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import crud, models, schemas
from app.database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Cachorros")

@app.get("/")
def root():
    return {"message": "API de Cachorros está rodando!"}

@app.get("/cachorros/", response_model=List[schemas.Cachorro])
def listar_cachorros(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    cachorros = crud.get_cachorros(db, skip=skip, limit=limit)
    return cachorros

@app.get("/cachorros/{cachorro_id}", response_model=schemas.Cachorro)
def buscar_cachorro(cachorro_id: int, db: Session = Depends(get_db)):
    cachorro = crud.get_cachorro(db, cachorro_id=cachorro_id)
    if cachorro is None:
        raise HTTPException(status_code=404, detail="Cachorro não encontrado")
    return cachorro

@app.post("/cachorros/", response_model=schemas.Cachorro)
def criar_cachorro(cachorro: schemas.CachorroCreate, db: Session = Depends(get_db)):
    return crud.create_cachorro(db=db, cachorro=cachorro)