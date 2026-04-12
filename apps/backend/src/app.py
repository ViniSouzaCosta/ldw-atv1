from flask import Flask
from flasgger import Swagger
from dotenv import load_dotenv
import os

from schemas.digimon_schema import DigimonSchema

load_dotenv()

def create_app():
    app = Flask(__name__)

    # Banco
    from database import init_db
    init_db(app)

    # Swagger config
    app.config['SWAGGER'] = {
        'title': 'Digimon API',
        'uiversion': 3,
        'description': 'API de Digimons',
        'specs_route': '/apidocs/'
    }

    # Swagger template
    swagger_template = {
        "tags": [
            {"name": "Digimons"},
            {"name": "Tipos"},
            {"name": "Domadores"},
            {"name": "Evoluções"}
        ],
        "definitions": {
            "Digimon": DigimonSchema.model_json_schema(),
            "Error": {
                "type": "object",
                "properties": {
                    "error": {"type": "string"}
                }
            }
        }
    }

    Swagger(app, template=swagger_template)

    # Blueprints
    from routes.digimon import digimon_bp
    from routes.tipo import tipo_bp
    from routes.domador import domador_bp
    from routes.evolucao import evolucao_bp

    app.register_blueprint(digimon_bp, url_prefix='/api/digimons')
    app.register_blueprint(tipo_bp, url_prefix='/api/tipos')
    app.register_blueprint(domador_bp, url_prefix='/api/domadores')
    app.register_blueprint(evolucao_bp, url_prefix='/api/evolucoes')

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)