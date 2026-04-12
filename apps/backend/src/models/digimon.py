from database import db

class Digimon(db.Model):
    __tablename__ = 'digimons'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    nivel = db.Column(db.String(50), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "nivel": self.nivel,
            "tipo": self.tipo
        }