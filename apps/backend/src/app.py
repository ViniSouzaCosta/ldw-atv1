from flask import Flask
from flasgger import Swagger
from dotenv import load_dotenv
import os

from schemas.digimon_schema import DigimonSchema
from schemas.tipo_schema import TipoSchema
from schemas.domador_schema import DomadorSchema
from schemas.evolucao_schema import EvolucaoSchema

load_dotenv()

def create_app():
    app = Flask(__name__)

    from database import init_db
    init_db(app)

    app.config['SWAGGER'] = {
        'title': 'Digimon API',
        'uiversion': 3,
        'description': 'API de Digimons',
        'specs_route': '/apidocs/'
    }

    swagger_template = {
        "tags": [
            {"name": "Digimons"},
            {"name": "Tipos"},
            {"name": "Domadores"},
            {"name": "Evoluções"},
            {"name": "Health"}
        ],
        "definitions": {
            "Digimon": DigimonSchema.model_json_schema(),
            "Tipo": TipoSchema.model_json_schema(),
            "Domador": DomadorSchema.model_json_schema(),
            "Evolucao": EvolucaoSchema.model_json_schema(),
            "Error": {
                "type": "object",
                "properties": {
                    "error": {"type": "string"}
                }
            }
        }
    }

    Swagger(app, template=swagger_template)

    from routes.digimon import digimon_bp
    from routes.tipo import tipo_bp
    from routes.domador import domador_bp
    from routes.evolucao import evolucao_bp
    from routes.health import health_bp

    app.register_blueprint(digimon_bp, url_prefix='/api/digimons')
    app.register_blueprint(tipo_bp, url_prefix='/api/tipos')
    app.register_blueprint(domador_bp, url_prefix='/api/domadores')
    app.register_blueprint(evolucao_bp, url_prefix='/api/evolucoes')
    app.register_blueprint(health_bp, url_prefix='/api')

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)