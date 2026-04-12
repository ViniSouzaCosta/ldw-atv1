from flask import Blueprint, jsonify

tipo_bp = Blueprint('tipos', __name__)

@tipo_bp.route('/', methods=['GET'])
def get_all():
    return jsonify([])