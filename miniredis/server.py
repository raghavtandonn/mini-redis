import asyncio
from miniredis.protocol import read_command, simple_string, error, bulk_string, integer
from miniredis.store import Store

store = Store()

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
            name = command[0].upper()
            if name == "PING":
                writer.write(simple_string("PONG"))
            elif name == "SET":
                store.set(command[1], command[2])
                writer.write(simple_string("OK"))
            elif name == "GET":
                writer.write(bulk_string(store.get(command[1])))
            elif name == "EXPIRE":
                result = store.expire(command[1], int(command[2]))
                writer.write(integer(result))
            elif name == "TTL":
                result = store.ttl(command[1])
                writer.write(integer(result))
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