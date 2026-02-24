
# Network Packet Sniffer with Alert System

## Features
- Real-time packet capture using Scapy
- Logs packet headers into SQLite database
- Detects flooding anomalies
- Logs alerts to file
- Optional traffic visualization using Matplotlib

## Installation
pip install -r requirements.txt

## Run Sniffer
python sniffer.py

## View Traffic Summary
python traffic_visualizer.py

## Email Alerts (Optional)
Edit alert.py and provide your Gmail credentials in function call.
