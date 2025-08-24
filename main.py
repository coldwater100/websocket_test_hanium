# main.py
import asyncio
from rest_client import test_get, test_post_data, test_post_items
from ws_client import test_websocket

if __name__ == "__main__":
    # REST API 호출
    test_get()
    test_post_data()
    test_post_items()

    # WebSocket 호출
    asyncio.run(test_websocket())
