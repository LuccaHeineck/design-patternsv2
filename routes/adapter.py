from flask import Blueprint, jsonify
from services import api_adapter

adapter_bp = Blueprint('adapter', __name__)

@adapter_bp.route('/api/user/<int:user_id>')
def get_user_info(user_id: int):
    try:
        user_info = api_adapter.get_user_info(user_id)
        return jsonify({
            "source": "Adaptado da API legada.",
            "user": user_info
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400
