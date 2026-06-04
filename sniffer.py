from scapy.all import sniff
from scapy.layers.inet import IP

def process_packet(packet):

    if packet.haslayer(IP):

        src = packet[IP].src
        dst = packet[IP].dst
        protocol = packet[IP].proto

        print(f"Source IP: {src}")
        print(f"Destination IP: {dst}")
        print(f"Protocol: {protocol}")
        print("-" * 40)

sniff(prn=process_packet, count=10)