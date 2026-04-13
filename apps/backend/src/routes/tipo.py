from flask import Blueprint, request, jsonify
from models import Tipo
from database import db
from schemas.tipo_schema import TipoSchema, TipoCreateSchema
from pydantic import ValidationError

tipo_bp = Blueprint('tipos', __name__)

@tipo_bp.route('/', methods=['GET'])
def get_all():
    """
    Lista todos os Tipos
    ---
    tags:
      - Tipos
    responses:
      200:
        description: Lista de Tipos
        schema:
          type: array
          items:
            $ref: '#/definitions/Tipo'
    """
    tipos = Tipo.query.all()
    result = [TipoSchema(**t.to_dict()).model_dump() for t in tipos]
    return jsonify(result)

@tipo_bp.route('/<int:tipo_id>', methods=['GET'])
def get_by_id(tipo_id):
    """
    Busca um Tipo por ID
    ---
    tags:
      - Tipos
    parameters:
      - name: tipo_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Tipo encontrado
        schema:
          $ref: '#/definitions/Tipo'
      404:
        description: Tipo não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    tipo = Tipo.query.get(tipo_id)
    if not tipo:
        return jsonify({"error": "Tipo não encontrado"}), 404
    return jsonify(TipoSchema(**tipo.to_dict()).model_dump())

@tipo_bp.route('/', methods=['POST'])
def create_tipo():
    """
    Cria um novo Tipo
    ---
    tags:
      - Tipos
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
    responses:
      201:
        description: Tipo criado
        schema:
          $ref: '#/definitions/Tipo'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
    """
    try:
        data = TipoCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    existing = Tipo.query.filter_by(nome=data.nome).first()
    if existing:
        return jsonify({"error": "Tipo já existe"}), 400

    tipo = Tipo(nome=data.nome)
    db.session.add(tipo)
    db.session.commit()
    return jsonify(TipoSchema(**tipo.to_dict()).model_dump()), 201

@tipo_bp.route('/<int:tipo_id>', methods=['PUT'])
def update_tipo(tipo_id):
    """
    Atualiza um Tipo existente
    ---
    tags:
      - Tipos
    parameters:
      - name: tipo_id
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
    responses:
      200:
        description: Tipo atualizado
        schema:
          $ref: '#/definitions/Tipo'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
      404:
        description: Tipo não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    tipo = Tipo.query.get(tipo_id)
    if not tipo:
        return jsonify({"error": "Tipo não encontrado"}), 404

    try:
        data = TipoCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    tipo.nome = data.nome
    db.session.commit()
    return jsonify(TipoSchema(**tipo.to_dict()).model_dump())

@tipo_bp.route('/<int:tipo_id>', methods=['DELETE'])
def delete_tipo(tipo_id):
    """
    Remove um Tipo
    ---
    tags:
      - Tipos
    parameters:
      - name: tipo_id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Tipo removido
      404:
        description: Tipo não encontrado
        schema:
          $ref: '#/definitions/Error'
    """
    tipo = Tipo.query.get(tipo_id)
    if not tipo:
        return jsonify({"error": "Tipo não encontrado"}), 404
    db.session.delete(tipo)
    db.session.commit()
    return ('', 204)
