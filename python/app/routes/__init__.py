from flask import Blueprint, jsonify
from .webhook import webhook_bp
from .whatsapp_manager import wp_bp


def register_routes(app):
    @app.get('/')
    def health():
        return jsonify({'status': 'ok', 'message': 'Server is running'}), 200

    app.register_blueprint(webhook_bp, url_prefix='/webhook')
    app.register_blueprint(wp_bp, url_prefix='/wp')
