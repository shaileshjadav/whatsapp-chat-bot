import json
import logging
from flask import Blueprint, request, jsonify
from app.controllers.chatbot import handle_message
from app.controllers.webhook import verify_token

webhook_bp = Blueprint('webhook', __name__)
logger = logging.getLogger(__name__)


@webhook_bp.get('')
def webhook_verify():
    return verify_token(request)


# Endpoint to receive webhook events withot training slash at the end
@webhook_bp.post('')
async def webhook_receive():
    try:
        body = request.get_json() 
        logger.info('Webhook received: %s', json.dumps(body, indent=2))

        data = body.get('entry', [])
        for entry in data:
            for change in entry.get('changes', []):
                value = change.get('value', {})
                phone_number_id = value.get('metadata', {}).get('phone_number_id')
                messages = value.get('messages', [])
                for message in messages:
                    # Only process text messages (per WhatsApp webhook schema)
                    if message.get('type') != 'text':
                        continue

                    await handle_message(
                        from_number=message.get('from'),
                        text=message.get('text', {}),
                        phone_number_id=phone_number_id,
                    )

        return jsonify({'received': True}), 200
    except Exception as e:
        logger.error('Error processing webhook: %s', e)
        return jsonify({'error': 'Internal server error'}), 500
