from flask import Flask
from routes import api


def create_app():
    """
    Create Flask Application
    """
    app = Flask(__name__)

    # Register all API routes
    app.register_blueprint(api)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)