
import sqlite3
import matplotlib.pyplot as plt

def show_traffic_summary():
    conn = sqlite3.connect("packets.db")
    cursor = conn.cursor()
    cursor.execute("SELECT src_ip, COUNT(*) FROM packets GROUP BY src_ip")
    data = cursor.fetchall()
    conn.close()

    if not data:
        print("No traffic data available.")
        return

    ips = [row[0] for row in data]
    counts = [row[1] for row in data]

    plt.figure()
    plt.bar(ips, counts)
    plt.xlabel("Source IP")
    plt.ylabel("Packet Count")
    plt.title("Traffic Summary")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    show_traffic_summary()
