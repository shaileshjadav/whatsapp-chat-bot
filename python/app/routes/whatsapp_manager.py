import logging
from flask import Blueprint, request, jsonify
from app.controllers.whatsapp_manager import (
    create_message_template,
    get_message_templates,
    delete_message_template,
)

wp_bp = Blueprint('wp', __name__)
logger = logging.getLogger(__name__)


@wp_bp.post('/templates/create')
def create_template():
    try:
        template = request.get_json()
        result = create_message_template(template)
        return jsonify(result), 201
    except Exception as e:
        logger.error('Error creating template: %s', e)
        return jsonify({'error': 'Failed to create template'}), 500


@wp_bp.get('/templates')
def list_templates():
    try:
        templates = get_message_templates()
        return jsonify(templates), 200
    except Exception as e:
        logger.error('Error retrieving templates: %s', e)
        return jsonify({'error': 'Failed to retrieve templates'}), 500


@wp_bp.delete('/templates/<name>')
def remove_template(name):
    try:
        result = delete_message_template(name)
        return jsonify(result), 200
    except Exception as e:
        logger.error('Error deleting template: %s', e)
        return jsonify({'error': 'Failed to delete template'}), 500
