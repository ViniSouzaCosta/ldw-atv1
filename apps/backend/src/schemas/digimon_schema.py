from pydantic import BaseModel

class DigimonSchema(BaseModel):
    id: int
    nome: str
    nivel: str
    tipo: str

class DigimonCreateSchema(BaseModel):
    nome: str
    nivel: str
    tipo: str