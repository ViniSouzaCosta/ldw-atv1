from flask import Blueprint, request, jsonify
from models import Digimon
from database import db
from schemas.digimon_schema import DigimonSchema

digimon_bp = Blueprint('digimons', __name__)

@digimon_bp.route('/', methods=['GET'])
def get_all():
    """
    Lista todos os Digimons
    ---
    tags:
      - Digimons
    responses:
      200:
        description: Lista de Digimons
        schema:
          type: array
          items:
            $ref: '#/definitions/Digimon'
    """
    digimons = Digimon.query.all()
    result = [DigimonSchema(**d.to_dict()).model_dump() for d in digimons]
    return jsonify(result)