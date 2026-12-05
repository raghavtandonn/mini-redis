import asyncio
from miniredis.protocol import read_command, simple_string, error

async def handle_client(reader, writer):
    addr = writer.get_extra_info("peername")
    print(f"Connection from {addr}")
    try: 
        while True:
            try:
                command = await read_command(reader)
            except asyncio.IncompleteReadError:
                break  # client disconnected
            print(f"Command: {command}")
            if command[0].upper() == "PING":
                writer.write(simple_string("PONG"))
            else:
                writer.write(error(f"ERR unknown command '{command[0]}'"))
            await writer.drain()
    finally:
        print(f"Closing connection from {addr}")
        writer.close()
        await writer.wait_closed()

async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 6380)
    print("Listening on 127.0.0.1:6380")
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())