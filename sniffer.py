
from scapy.all import sniff, IP, TCP, UDP
from datetime import datetime
from collections import defaultdict
import threading

from database import init_db, insert_packet
from alert import log_alert

THRESHOLD = 20  # packets per IP threshold
traffic_counter = defaultdict(int)

def detect_anomaly(src_ip):
    if traffic_counter[src_ip] > THRESHOLD:
        alert_msg = f"Possible flooding detected from {src_ip}"
        log_alert(alert_msg)

def process_packet(packet):
    if IP in packet:
        ip_layer = packet[IP]
        protocol = "Other"
        src_port = None
        dst_port = None
        flags = ""

        if TCP in packet:
            protocol = "TCP"
            src_port = packet[TCP].sport
            dst_port = packet[TCP].dport
            flags = str(packet[TCP].flags)
        elif UDP in packet:
            protocol = "UDP"
            src_port = packet[UDP].sport
            dst_port = packet[UDP].dport

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        length = len(packet)

        data = (
            timestamp,
            ip_layer.src,
            ip_layer.dst,
            src_port,
            dst_port,
            protocol,
            length,
            flags
        )

        insert_packet(data)

        traffic_counter[ip_layer.src] += 1
        detect_anomaly(ip_layer.src)

        print(f"{timestamp} | {ip_layer.src} -> {ip_layer.dst} | {protocol} | Length: {length}")

def start_sniffing():
    init_db()
    print("[*] Starting packet sniffing... Press Ctrl+C to stop.")
    sniff(prn=process_packet, store=False)

if __name__ == "__main__":
    start_sniffing()
