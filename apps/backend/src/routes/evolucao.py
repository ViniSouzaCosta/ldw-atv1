from flask import Blueprint, request, jsonify
from models import Evolucao
from database import db
from schemas.evolucao_schema import EvolucaoSchema, EvolucaoCreateSchema
from pydantic import ValidationError

evolucao_bp = Blueprint('evolucoes', __name__)

@evolucao_bp.route('/', methods=['GET'])
def get_all():
    """
    Lista todas as Evoluções
    ---
    tags:
      - Evoluções
    responses:
      200:
        description: Lista de Evoluções
        schema:
          type: array
          items:
            $ref: '#/definitions/Evolucao'
    """
    evolucoes = Evolucao.query.all()
    result = [EvolucaoSchema(**e.to_dict()).model_dump() for e in evolucoes]
    return jsonify(result)

@evolucao_bp.route('/<int:evolucao_id>', methods=['GET'])
def get_by_id(evolucao_id):
    """
    Busca uma Evolução por ID
    ---
    tags:
      - Evoluções
    parameters:
      - name: evolucao_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Evolução encontrada
        schema:
          $ref: '#/definitions/Evolucao'
      404:
        description: Evolução não encontrada
        schema:
          $ref: '#/definitions/Error'
    """
    evolucao = Evolucao.query.get(evolucao_id)
    if not evolucao:
        return jsonify({"error": "Evolução não encontrada"}), 404
    return jsonify(EvolucaoSchema(**evolucao.to_dict()).model_dump())

@evolucao_bp.route('/', methods=['POST'])
def create_evolucao():
    """
    Cria uma nova Evolução
    ---
    tags:
      - Evoluções
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            origem:
              type: string
            destino:
              type: string
            metodo:
              type: string
    responses:
      201:
        description: Evolução criada
        schema:
          $ref: '#/definitions/Evolucao'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
    """
    try:
        data = EvolucaoCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    evolucao = Evolucao(origem=data.origem, destino=data.destino, metodo=data.metodo)
    db.session.add(evolucao)
    db.session.commit()
    return jsonify(EvolucaoSchema(**evolucao.to_dict()).model_dump()), 201

@evolucao_bp.route('/<int:evolucao_id>', methods=['PUT'])
def update_evolucao(evolucao_id):
    """
    Atualiza uma Evolução existente
    ---
    tags:
      - Evoluções
    parameters:
      - name: evolucao_id
        in: path
        type: integer
        required: true
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            origem:
              type: string
            destino:
              type: string
            metodo:
              type: string
    responses:
      200:
        description: Evolução atualizada
        schema:
          $ref: '#/definitions/Evolucao'
      400:
        description: Dados inválidos
        schema:
          $ref: '#/definitions/Error'
      404:
        description: Evolução não encontrada
        schema:
          $ref: '#/definitions/Error'
    """
    evolucao = Evolucao.query.get(evolucao_id)
    if not evolucao:
        return jsonify({"error": "Evolução não encontrada"}), 404

    try:
        data = EvolucaoCreateSchema.model_validate(request.get_json() or {})
    except ValidationError as exc:
        return jsonify({"error": exc.errors()}), 400

    evolucao.origem = data.origem
    evolucao.destino = data.destino
    evolucao.metodo = data.metodo
    db.session.commit()
    return jsonify(EvolucaoSchema(**evolucao.to_dict()).model_dump())

@evolucao_bp.route('/<int:evolucao_id>', methods=['DELETE'])
def delete_evolucao(evolucao_id):
    """
    Remove uma Evolução
    ---
    tags:
      - Evoluções
    parameters:
      - name: evolucao_id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Evolução removida
      404:
        description: Evolução não encontrada
        schema:
          $ref: '#/definitions/Error'
    """
    evolucao = Evolucao.query.get(evolucao_id)
    if not evolucao:
        return jsonify({"error": "Evolução não encontrada"}), 404

    db.session.delete(evolucao)
    db.session.commit()
    return ('', 204)
