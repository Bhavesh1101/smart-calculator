"""Flask application factory."""

from flask import Flask


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # reject huge request bodies

    from app.routes import bp

    app.register_blueprint(bp)
    return app
