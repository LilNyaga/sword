#asynchorous network programming
import asyncio

async def handle_echo(reader,writer):
    data = await reader.read(10)
    writer.write(data)
    await writer.drain()
    writer.close()

async def start_server(host,port):
    server = await asyncio.start_server(handle_echo,host,port)
    async with server:
        await server.serve_forever()


asyncio.run(start_server('localhost',8888))
        