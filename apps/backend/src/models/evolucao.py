
from database import db

class Evolucao(db.Model):
    __tablename__ = 'evolucoes'

    id = db.Column(db.Integer, primary_key=True)
    origem = db.Column(db.String(100), nullable=False)
    destino = db.Column(db.String(100), nullable=False)
    metodo = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'origem': self.origem,
            'destino': self.destino,
            'metodo': self.metodo
        }
