import asyncio

async def handle_client(reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
    addr = writer.get_extra_info("peername")
    print(f"Connection from {addr}")

    try:
        while True:
            data = await reader.read(1024)
            if not data:
                break  # Client disconnected
            print(f"Received: {data!r}")
            writer.write(data)  # Echo back
            await writer.drain()
    finally:
        print(f"Closing connection from {addr}")
        writer.close()
        await writer.wait_closed()

async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 6380)
    print("Echo server listening on 127.0.0.1:6380")
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())