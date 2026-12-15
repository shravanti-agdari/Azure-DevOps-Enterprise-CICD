
from flask import Flask


def create_app():
    # Create the Flask application
    app = Flask(__name__)

    # Register application routes
    from app.routes import main
    app.register_blueprint(main)

    return app
