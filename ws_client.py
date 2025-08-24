# ws_client.py
import asyncio
import websockets
from config import WS_URL

async def test_websocket():
    async with websockets.connect(WS_URL) as websocket:
        await websocket.send("Hello from Jetson via WebSocket!")
        response = await websocket.recv()
        print("WebSocket response:", response)
