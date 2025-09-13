from flask import Blueprint, jsonify, request
from services import current_order

order_bp = Blueprint('order', __name__)

@order_bp.route('/api/order/status')
def get_order_status():
    return jsonify(current_order.get_status())

@order_bp.route('/api/order/action', methods=['POST'])
def execute_order_action():
    data = request.json or {}
    action = data.get('action')

    if not action:
        return jsonify({"error": "Ação não especificada"}), 400

    result = current_order.execute_action(action)
    return jsonify(result)

@order_bp.route('/api/order/reset', methods=['POST'])
def reset_order():
    global current_order
    current_order = current_order.__class__()  # recria a instância
    return jsonify({"message": "Pedido resetado", "status": current_order.get_status()})
