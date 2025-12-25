import asyncio

HOST = "127.0.0.1"
PORT = 9000

async def handle_client(reader, writer):
    request = await reader.read(1024)
    request_text = request.decode()
    try:
        path = request_text.split(" ")[1]
    except IndexError:
        path = "/"
    if path == "/hello":
        file_name = "hello.html"
    elif path == "/world":
        file_name = "world.html"
    else:
        writer.write(b"HTTP/1.1 404 Not Found\r\n\r\nPage not found")
        await writer.drain()
        writer.close()
        return
    with open(file_name, encoding="utf-8") as f:
        body = f.read()
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html; charset=utf-8\r\n"
        f"Content-Length: {len(body.encode())}\r\n"
        "\r\n"
        f"{body}"
    )
    writer.write(response.encode())
    await writer.drain()
    writer.close()

async def main():
    server = await asyncio.start_server(handle_client, HOST, PORT)
    print(f"Server running on http://{HOST}:{PORT}")
    async with server:
        await server.serve_forever()

asyncio.run(main())
