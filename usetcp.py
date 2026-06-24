import socket

def tcp_server():
    server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    server_socket.bind(('localhost',5500))
    server_socket.listen(5)
    print("TCP Server waiting for client on port 5500")

    while True:
        client_socket, address = server_socket.accept()
        print(f"Connection from {address} has been established.")
        client_socket.send(bytes("welcome to the server ", "utf-8"))
        client_socket.close()

tcp_server()

def tcp_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost',5500))
    welcome_message = client_socket.recv(1024)
    print(welcome_message.decode("utf-8"))
    client_socket.close()

tcp_client()
