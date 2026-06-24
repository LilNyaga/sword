import socket



def tcp_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost',5500))
    welcome_message = client_socket.recv(1024)
    print(welcome_message.decode("utf-8"))
    client_socket.close()
tcp_client()

