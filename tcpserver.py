import socket

def start_server(host,port):
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.bind((host,port))
        s.listen()
        print(f'Server listening on {host}:{port}')
        conn,addr = s.accept()

        with conn:
            print(f'connected by {addr}')
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                conn.sendall(data)

start_server('localhost',5500)

#this script ensacupulates the essence of socket programming illustrating how a server listens for incoming connections and echoes received message back to client