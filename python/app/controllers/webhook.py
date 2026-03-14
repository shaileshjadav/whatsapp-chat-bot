import os
import logging
from flask import Response

logger = logging.getLogger(__name__)
WEBHOOK_TOKEN = os.getenv('WEBHOOK_TOKEN', 'wp-chat-bot')


def verify_token(request) -> Response:
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')

    if mode == 'subscribe' and token == WEBHOOK_TOKEN:
        logger.info('Webhook verified successfully!')
        return Response(challenge, status=200)

    logger.warning('Webhook verification failed')
    return Response(status=403)
