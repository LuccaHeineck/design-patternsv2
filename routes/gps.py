from flask import Blueprint, jsonify, request
from patterns.strategy import CarStrategy, PublicTransportStrategy, BikeStrategy, WalkStrategy
from services import gps_context

gps_bp = Blueprint("gps", __name__)

@gps_bp.route("/api/gps", methods=["POST"])
def get_estimate():
    data = request.json or {}
    mode = data.get("mode")
    distance = float(data.get("distance", 10))

    # escolhe a estratégia
    if mode == "car":
        strategy = CarStrategy()
    elif mode == "public":
        strategy = PublicTransportStrategy()
    elif mode == "bike":
        strategy = BikeStrategy()
    elif mode == "walk":
        strategy = WalkStrategy()
    else:
        return jsonify({"error": "Modo inválido"}), 400

    gps_context.set_strategy(strategy)
    result = gps_context.estimate_time(distance)
    return jsonify(result)
