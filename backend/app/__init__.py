import logging
from flask import Flask, jsonify
from app.config import config_by_name
from app.extensions import db, cors


def create_app(config_name="development"):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_by_name[config_name])

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    db.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    from app.api.cars_routes import cars_bp
    from app.api.recommend_routes import recommend_bp
    from app.api.meta_routes import meta_bp

    app.register_blueprint(cars_bp, url_prefix="/api/cars")
    app.register_blueprint(recommend_bp, url_prefix="/api/recommend")
    app.register_blueprint(meta_bp, url_prefix="/api/meta")

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok"})

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": True, "message": str(e.description) if hasattr(e, "description") else "Bad request", "code": "BAD_REQUEST"}), 400

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": True, "message": "Resource not found", "code": "NOT_FOUND"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": True, "message": "Internal server error", "code": "SERVER_ERROR"}), 500

    return app
