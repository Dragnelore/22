import socket
import asyncio

async def main():
    server_socket = socket.socket()
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)
    server_address = ("127.0.0.1", 34561)
    server_socket.setblocking(False)
    server_socket.bind(server_address)
    server_socket.listen()

    await accept_loop(server_socket)

dna = set("ACGTRYSWKMBDHVN")

def is_dna(text):
    text = text.strip().upper()
    if not text:
        return False
    for ch in text:
        if ch not in dna:
            return False
    else:
        return True 



async def accept_loop(server_socket):
    loop = asyncio.get_running_loop()
    while True:
        connection, address = await loop.sock_accept(server_socket)
        connection.setblocking(False)
        print("подключрлся ", address)
        asyncio.create_task(echo(connection,loop))


async def echo(connetion, loop):
    try:
        while True:
            data = await loop.sock_recv(connetion,20)
            if not data:
                break
            text = data.decode("utf-8")
            if is_dna(text):
                reply = "Это днк\n"
            else:
                reply = "Это не днк\n"
            await loop.sock_sendall(connetion,reply.encode("utf-8"))
            
    finally:
        connetion.close()

if __name__ == "__main__":
    asyncio.run(main())