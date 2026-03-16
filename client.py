import asyncio
import websockets

from dotenv import load_dotenv
import os 

load_dotenv()

PORT = os.getenv("PORT")

async def client():
    async with websockets.connect("ws://localhost:${PORT}") as websocket:
        await websocket.send("Hello server!")
        response = await websocket.recv()
        print("Server replied:", response)

asyncio.run(client())