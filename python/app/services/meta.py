import os
import logging
import requests

logger = logging.getLogger(__name__)

ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')
META_API_URL = os.getenv('META_API_URL')


async def send_message(to: str, message: str, phone_number_id: str) -> None:
    url = f'{META_API_URL}{phone_number_id}/messages'
    headers = {
        'Authorization': f'Bearer {ACCESS_TOKEN}',
        'Content-Type': 'application/json',
    }
    payload = {
        'messaging_product': 'whatsapp',
        'to': to,
        'type': 'text',
        'text': {'body': message},
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code != 200:
            logger.error('Failed to send message to %s. Response: %s %s', to, response.status_code, response.text)
        else:
            logger.info('Message sent to %s.', to)
    except Exception as e:
        logger.error('Failed to send message to %s. Error: %s', to, e)
