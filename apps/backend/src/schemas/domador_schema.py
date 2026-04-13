
from pydantic import BaseModel

class DomadorSchema(BaseModel):
    id: int
    nome: str
    idade: int

class DomadorCreateSchema(BaseModel):
    nome: str
    idade: int

class DomadorCreateSchema(BaseModel):
    nome: str
    idade: int
