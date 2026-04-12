from flask import Blueprint, jsonify

evolucao_bp = Blueprint('evolucoes', __name__)

@evolucao_bp.route('/', methods=['GET'])
def get_all():
    return jsonify([])