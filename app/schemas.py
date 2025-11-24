from pydantic import BaseModel

class CachorroBase(BaseModel):
    nome: str
    raca: str
    idade: int

class CachorroCreate(CachorroBase):
    pass

class Cachorro(CachorroBase):
    id: int

    class Config:
        from_attributes = True