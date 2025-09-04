
from flask import Flask, jsonify
from .routes import bp as api_bp

def create_app():
    app = Flask(__name__)

    @app.get("/health")
    def health():
        return jsonify(status="ok"), 200

    app.register_blueprint(api_bp, url_prefix="/api")
    return app

# Enable `python -m app` to run dev server
if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
