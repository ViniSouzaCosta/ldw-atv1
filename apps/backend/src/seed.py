from app import create_app
from database import db
from models import Digimon, Tipo, Domador, Evolucao
from dotenv import load_dotenv

load_dotenv()

def seed():
    app = create_app()

    with app.app_context():
        print(">>> Limpando tabelas...")
        db.session.query(Evolucao).delete()
        db.session.query(Domador).delete()
        db.session.query(Tipo).delete()
        db.session.query(Digimon).delete()

        digimons = [
            Digimon(nome="Agumon", nivel="Rookie", tipo="Vaccine"),
            Digimon(nome="Gabumon", nivel="Rookie", tipo="Data"),
        ]
        tipos = [
            Tipo(nome="Vaccine"),
            Tipo(nome="Data"),
            Tipo(nome="Virus"),
        ]
        domadores = [
            Domador(nome="Tai", idade=14),
            Domador(nome="Matt", idade=13),
        ]
        evolucoes = [
            Evolucao(origem="Agumon", destino="Greymon", metodo="Buster Flame"),
            Evolucao(origem="Gabumon", destino="Garurumon", metodo="Blue Blaster"),
        ]

        print(">>> Inserindo dados...")
        db.session.add_all(tipos + domadores + digimons + evolucoes)
        db.session.commit()

        print(">>> Totais no banco...")
        print(f"Digimons: {len(Digimon.query.all())}")
        print(f"Tipos: {len(Tipo.query.all())}")
        print(f"Domadores: {len(Domador.query.all())}")
        print(f"Evoluções: {len(Evolucao.query.all())}")

if __name__ == "__main__":
    seed()