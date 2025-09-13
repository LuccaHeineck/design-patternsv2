from flask import Flask, jsonify
from flask_cors import CORS

# blueprints
from routes.gps import gps_bp
from routes.notification import notification_bp
from routes.report import report_bp
from routes.adapter import adapter_bp
from routes.order import order_bp

def create_app():
    app = Flask(__name__)
    CORS(app)

    # register API blueprints
    app.register_blueprint(gps_bp)
    app.register_blueprint(notification_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(adapter_bp)
    app.register_blueprint(order_bp)

    @app.route('/')
    def home():
        return jsonify({
            "message": "Design Patterns API",
            "patterns": ["strategy", "decorator", "builder", "adapter", "state"]
        })

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
