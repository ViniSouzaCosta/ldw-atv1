from pydantic import BaseModel

class DigimonSchema(BaseModel):
    id: int
    nome: str
    nivel: str
    tipo: str