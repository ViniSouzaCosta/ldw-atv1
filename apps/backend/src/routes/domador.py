from flask import Blueprint, request, jsonify
from models import Domador
from database import db
from schemas.domador_schema import DomadorSchema, DomadorCreateSchema
from pydantic import ValidationError

domador_bp = Blueprint('domadores', __name__)

@domador_bp.route('/', methods=['GET'])
def get_all():
    """
    Lista todos os Domadores
    ---
    tags:
      - Domadores
    responses:
      200:
        description: Lista de Domadores
        schema:
          type: array
          items:
            $ref: '#/definitions/Domador'
    """
    domadores = Domador.query.all()
    result = [DomadorSchema(**d.to_dict()).model_dump() for d in domadores]
    return jsonify(result)

@domador_bp.route('/<int:domador_id>', methods=['GET'])
def get_by_id(domador_id):
    """
    Busca um Domador por ID
    ---
    tags:
      - Domadores
    parameters:
      - name: domador_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Domador encontrado
        schema:
          $ref: '#/definitions/Domador'
      404:
        description: Domador não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    domador = Domador.query.get(domador_id)
    if not domador:
        return jsonify({"error": "Domador não encontrado"}), 404
    return jsonify(DomadorSchema(**domador.to_dict()).model_dump())

@domador_bp.route('/', methods=['POST'])
def create_domador():
    """
    Cria um novo Domador
    ---
    tags:
      - Domadores
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
            idade:
              type: integer
    responses:
      201:
        description: Domador criado
        schema:
          $ref: '#/definitions/Domador'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
    """
    try:
        data = DomadorCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    domador = Domador(nome=data.nome, idade=data.idade)
    db.session.add(domador)
    db.session.commit()
    return jsonify(DomadorSchema(**domador.to_dict()).model_dump()), 201

@domador_bp.route('/<int:domador_id>', methods=['PUT'])
def update_domador(domador_id):
    """
    Atualiza um Domador existente
    ---
    tags:
      - Domadores
    parameters:
      - name: domador_id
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
            idade:
              type: integer
    responses:
      200:
        description: Domador atualizado
        schema:
          $ref: '#/definitions/Domador'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
      404:
        description: Domador não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    domador = Domador.query.get(domador_id)
    if not domador:
        return jsonify({"error": "Domador não encontrado"}), 404

    try:
        data = DomadorCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    domador.nome = data.nome
    domador.idade = data.idade
    db.session.commit()
    return jsonify(DomadorSchema(**domador.to_dict()).model_dump())

@domador_bp.route('/<int:domador_id>', methods=['DELETE'])
def delete_domador(domador_id):
    """
    Remove um Domador
    ---
    tags:
      - Domadores
    parameters:
      - name: domador_id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Domador removido
      404:
        description: Domador não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    domador = Domador.query.get(domador_id)
    if not domador:
        return jsonify({"error": "Domador não encontrado"}), 404

    db.session.delete(domador)
    db.session.commit()
    return ('', 204)
