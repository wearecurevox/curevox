from flask import Flask, jsonify
from flask_cors import CORS
from extensions import db, migrate, jwt
from config import Config

# Celery
from celery_worker import make_celery, celery

# Blueprints
from blueprints.auth_bp import auth_bp
from blueprints.predict_bp import predict_bp
from blueprints.rash_bp import rash_bp
from blueprints.audio_bp import audio_bp
from blueprints.report_bp import report_bp
from blueprints.health_bp import health_bp

def create_app():
    app = Flask(__name__, static_folder="../frontend", template_folder="../frontend")
    app.config.from_object(Config)

    CORS(app, resources={r"/*": {"origins": "*"}})

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Bind celery (factory accepts app)
    make_celery(app)

    # register blueprints with sensible prefixes
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(predict_bp, url_prefix="/predict")
    app.register_blueprint(rash_bp, url_prefix="/rash")
    app.register_blueprint(audio_bp, url_prefix="/audio")
    app.register_blueprint(report_bp, url_prefix="/report")
    app.register_blueprint(health_bp, url_prefix="/health")

    @app.route("/")
    def home():
        return jsonify({"message": "CureVox API OK"}), 200

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Route not found"}), 404

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
