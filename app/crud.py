from sqlalchemy.orm import Session
from app import models, schemas

def get_cachorros(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Cachorro).offset(skip).limit(limit).all()

def get_cachorro(db: Session, cachorro_id: int):
    return db.query(models.Cachorro).filter(models.Cachorro.id == cachorro_id).first()

def create_cachorro(db: Session, cachorro: schemas.CachorroCreate):
    db_cachorro = models.Cachorro(**cachorro.model_dump())
    db.add(db_cachorro)
    db.commit()
    db.refresh(db_cachorro)
    return db_cachorro