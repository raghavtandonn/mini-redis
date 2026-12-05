import asyncio

# ---------- Writing replies: Python value -> RESP bytes ----------

def simple_string(s):
    
    return f"+{s}\r\n".encode()

def error(s):
    # "ERR unknown command" -> b"-ERR unknown command\r\n"
    return f"-{s}\r\n".encode()

def integer(n):
    # 5 -> b":5\r\n"
    return f":{n}\r\n".encode()

def bulk_string(s):
    # "world" -> b"$5\r\nworld\r\n"
    # None    -> b"$-1\r\n"
    if s is None:
        return b"$-1\r\n"
    return f"${len(s)}\r\n{s}\r\n".encode()


# ---------- Reading commands: RESP bytes -> Python list ----------
#example: *2\r\n$3\r\nGET\r\n$3\r\nfoo\r\n
async def read_command(reader):
    line = await reader.readuntil(b"\r\n") # read until you hit \r\n (inclusive)
    num_items = int(line[1:-2]) # gives you b"2" and turns it into 2 so we know 2 items are coming

    items = [] # empty list to collect the results
    for i in range(num_items):
        header = await reader.readuntil(b"\r\n")
        length = int(header[1:-2])

        data = await reader.readexactly(length)
        await reader.readexactly(2)

        items.append(data.decode()) # turns b"GET" into "GET"

    return items