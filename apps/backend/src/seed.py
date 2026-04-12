from app import create_app
from database import db
from models import Digimon
from dotenv import load_dotenv

load_dotenv()

def seed():
    app = create_app()

    with app.app_context():
        print(">>> Limpando tabela...")
        db.session.query(Digimon).delete()

        digimons = [
            Digimon(nome="Agumon", nivel="Rookie", tipo="Vaccine"),
            Digimon(nome="Gabumon", nivel="Rookie", tipo="Data"),
        ]

        print(">>> Inserindo dados...")
        db.session.add_all(digimons)
        db.session.commit()

        print(">>> Buscando no banco...")
        teste = Digimon.query.all()
        print(f">>> TOTAL NO BANCO: {len(teste)}")

if __name__ == "__main__":
    seed()