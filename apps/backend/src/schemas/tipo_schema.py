
from pydantic import BaseModel

class TipoSchema(BaseModel):
    id: int
    nome: str

class TipoCreateSchema(BaseModel):
    nome: str

class TipoCreateSchema(BaseModel):
    nome: str
