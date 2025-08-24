import json
import websockets
from .config import WS_URL

class WSClient:
    def __init__(self, ws_url=WS_URL):
        self.ws_url = ws_url
        self.connection = None

    async def connect(self):
        self.connection = await websockets.connect(self.ws_url)
        print("[WSClient] Connected")

    async def send(self, message):
        if isinstance(message, dict):
            await self.connection.send(json.dumps(message))
        else:
            await self.connection.send(message)

    async def receive(self):
        return await self.connection.recv()

    async def close(self):
        await self.connection.close()
