from flask import Blueprint, request, jsonify
from models import Digimon
from database import db
from schemas.digimon_schema import DigimonSchema, DigimonCreateSchema
from pydantic import ValidationError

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

@digimon_bp.route('/<int:digimon_id>', methods=['GET'])
def get_by_id(digimon_id):
    """
    Busca um Digimon por ID
    ---
    tags:
      - Digimons
    parameters:
      - name: digimon_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Digimon encontrado
        schema:
          $ref: '#/definitions/Digimon'
      404:
        description: Digimon não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    digimon = Digimon.query.get(digimon_id)
    if not digimon:
        return jsonify({"error": "Digimon não encontrado"}), 404
    return jsonify(DigimonSchema(**digimon.to_dict()).model_dump())

@digimon_bp.route('/', methods=['POST'])
def create_digimon():
    """
    Cria um novo Digimon
    ---
    tags:
      - Digimons
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
            nivel:
              type: string
            tipo:
              type: string
    responses:
      201:
        description: Digimon criado
        schema:
          $ref: '#/definitions/Digimon'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
    """
    try:
        data = DigimonCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    digimon = Digimon(nome=data.nome, nivel=data.nivel, tipo=data.tipo)
    db.session.add(digimon)
    db.session.commit()
    return jsonify(DigimonSchema(**digimon.to_dict()).model_dump()), 201

@digimon_bp.route('/<int:digimon_id>', methods=['PUT'])
def update_digimon(digimon_id):
    """
    Atualiza um Digimon existente
    ---
    tags:
      - Digimons
    parameters:
      - name: digimon_id
        in: path
        type: integer
        required: true
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
            nivel:
              type: string
            tipo:
              type: string
    responses:
      200:
        description: Digimon atualizado
        schema:
          $ref: '#/definitions/Digimon'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
      404:
        description: Digimon não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    digimon = Digimon.query.get(digimon_id)
    if not digimon:
        return jsonify({"error": "Digimon não encontrado"}), 404

    try:
        data = DigimonCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    digimon.nome = data.nome
    digimon.nivel = data.nivel
    digimon.tipo = data.tipo
    db.session.commit()
    return jsonify(DigimonSchema(**digimon.to_dict()).model_dump())

@digimon_bp.route('/<int:digimon_id>', methods=['DELETE'])
def delete_digimon(digimon_id):
    """
    Remove um Digimon
    ---
    tags:
      - Digimons
    parameters:
      - name: digimon_id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Digimon removido
      404:
        description: Digimon não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    digimon = Digimon.query.get(digimon_id)
    if not digimon:
        return jsonify({"error": "Digimon não encontrado"}), 404

    db.session.delete(digimon)
    db.session.commit()
    return ('', 204)
