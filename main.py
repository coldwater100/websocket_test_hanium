import asyncio
from communication.ws_client import WSClient

async def main():
    client = WSClient()
    await client.connect()

    async def send_loop():
        while True:
            event = {
                "type": "event",           # ✅ 메시지 타입
                "action": "plant_pressed", # ✅ 액션
                "source": "jetson"         # ✅ 출처
            }
            # dict 그대로 넘기면 WSClient가 알아서 JSON 변환
            await client.send(event)
            print("[Jetson] Sent:", event)
            break
            await asyncio.sleep(1)

    async def recv_loop():
        while True:
            msg = await client.receive()
            print("[Jetson] Received:", msg)

    await asyncio.gather(send_loop(), recv_loop())

asyncio.run(main())
