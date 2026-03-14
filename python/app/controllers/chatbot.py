import logging
from app.services.meta import send_message
from app.services.llm import generate_response

logger = logging.getLogger(__name__)


async def handle_message(from_number: str, text: dict, phone_number_id: str) -> None:
    # `text` is expected to be the WhatsApp webhook 'text' object (e.g. {"body": "..."})
    message_body = text.get('body', '')

    logger.info('Message from %s: %s', from_number, message_body)

    response = generate_response(message_body)

    # Echo the message back
    await send_message(from_number, response, phone_number_id)
