from flask import Blueprint, jsonify

domador_bp = Blueprint('domadores', __name__)

@domador_bp.route('/', methods=['GET'])
def get_all():
    return jsonify([])