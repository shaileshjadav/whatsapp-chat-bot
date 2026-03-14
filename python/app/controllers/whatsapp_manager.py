import os
import logging
import requests

logger = logging.getLogger(__name__)

ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
WHATSAPP_BUSINESS_ACCOUNT_ID = os.getenv('WHATSAPP_BUSINESS_ACCOUNT_ID')
API_VERSION = os.getenv('API_VERSION', 'v22.0')


def _base_url() -> str:
    return f'https://graph.facebook.com/{API_VERSION}/{WHATSAPP_BUSINESS_ACCOUNT_ID}/message_templates'


def _headers() -> dict:
    return {
        'Authorization': f'Bearer {ACCESS_TOKEN}',
        'Content-Type': 'application/json',
    }


def create_message_template(template: dict) -> dict:
    response = requests.post(_base_url(), json=template, headers=_headers())
    response.raise_for_status()
    logger.info('Template "%s" created successfully: %s', template.get('name'), response.json())
    return response.json()


def get_message_templates() -> dict:
    response = requests.get(_base_url(), headers=_headers())
    response.raise_for_status()
    logger.info('Message templates retrieved: %s', response.json())
    return response.json()


def delete_message_template(template_name: str) -> dict:
    response = requests.delete(_base_url(), json={'name': template_name}, headers=_headers())
    response.raise_for_status()
    logger.info('Template "%s" deleted successfully', template_name)
    return response.json()
