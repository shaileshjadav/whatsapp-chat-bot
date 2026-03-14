import logging

from dotenv import load_dotenv
load_dotenv()

import os
from app import create_app
from asgiref.wsgi import WsgiToAsgi

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(name)s - %(message)s')

# Expose an ASGI-compatible app so uvicorn can run it directly (e.g. `uvicorn run:app`).
app = WsgiToAsgi(create_app())

if __name__ == '__main__':
    port = int(os.getenv('PORT', 3000))
    print(f'Server is running on port {port}')
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=port)
