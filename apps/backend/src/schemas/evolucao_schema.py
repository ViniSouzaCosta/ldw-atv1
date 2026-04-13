
from pydantic import BaseModel

class EvolucaoSchema(BaseModel):
    id: int
    origem: str
    destino: str
    metodo: str

class EvolucaoCreateSchema(BaseModel):
    origem: str
    destino: str
    metodo: str

class EvolucaoCreateSchema(BaseModel):
    origem: str
    destino: str
    metodo: str
