import logging
from app.services.meta import send_message

logger = logging.getLogger(__name__)


async def handle_message(message: dict, phone_number_id: str) -> None:
    from_number = message.get('from')
    message_body = message.get('text', {}).get('body', '')

    logger.info('Message from %s: %s', from_number, message_body)

    # Echo the message back
    await send_message(from_number, f'You said: {message_body}', phone_number_id)
