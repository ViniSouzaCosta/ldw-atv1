from app import create_app
from database import db
from models import Digimon

def seed():
    app = create_app()

    with app.app_context():
   
        db.session.query(Digimon).delete()

        digimons = [
            Digimon(nome="Agumon", nivel="Rookie", tipo="Vaccine"),
            Digimon(nome="Greymon", nivel="Champion", tipo="Vaccine"),
            Digimon(nome="Gabumon", nivel="Rookie", tipo="Data"),
            Digimon(nome="Garurumon", nivel="Champion", tipo="Data"),
        ]

        db.session.add_all(digimons)
        db.session.commit()

        print("Seed executado com sucesso!")

if __name__ == "__main__":
    seed()