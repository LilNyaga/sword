# script focuses on network scanning a crucial technique in identifying active devices and services on a network
import socket

def scan_host(ip,port,timeout):
    
    try:
        socket.setdefaulttimeout(timeout)
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        result = s.connect_ex((ip,port))
        if result == 0:
            return True
        else:
            return False
    except Exception as e:

            return False

active_host = []
for i in range (1,255):
    ip = f'172.18.0.{i}'

    if scan_host(ip,80,0.5):# check if port 80 is open with 0.5 timeout
        active_host.append(ip)

print(f'Active hosts:{active_host}')