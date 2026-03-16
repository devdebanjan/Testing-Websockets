import asyncio
import websockets
from dotenv import load_dotenv
import os 
load_dotenv()

PORT = os.getenv("PORT")

async def handler(connection):
    print("Client connected")

    message = await connection.recv()
    print("Received from client:", message)
    await connection.send("Hello client!")


async def main():
    async with websockets.serve(handler, "localhost", PORT):
        print("Server running at ws://localhost:{PORT}")
        #await asyncio.Future()  # runs forever
        await asyncio.sleep(30)

asyncio.run(main())