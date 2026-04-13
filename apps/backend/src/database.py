from flask_sqlalchemy import SQLAlchemy
import os


db = SQLAlchemy()


def init_db(app):
    database_url = os.getenv('DATABASE_URL')
    if not database_url:
        raise RuntimeError("DATABASE_URL não configurada!")

    if database_url.startswith("sqlite:///") and not database_url.startswith("sqlite:////"):
        backend_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        sqlite_path = database_url.replace("sqlite:///", "")
        database_url = f"sqlite:///{os.path.normpath(os.path.join(backend_root, sqlite_path))}"

    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    with app.app_context():
        from models import Digimon, Tipo, Domador, Evolucao
        db.create_all()