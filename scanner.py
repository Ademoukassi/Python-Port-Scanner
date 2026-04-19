import socket
import threading
from tqdm import tqdm

open_ports = []

services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "Windows RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    902: "VMware",
    912: "VMware",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP Alt",
    8443: "HTTPS Alt",
}

def check_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((ip, port))
    s.close()
    if result == 0:
        open_ports.append(port)

host = input("Enter target IP or hostname: ")
ip = socket.gethostbyname(host)
print(f"Resolved {host} → {ip}")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print(f"\nScanning {ip}...\n")

threads = []

for port in range(start_port, end_port + 1):
    t = threading.Thread(target=check_port, args=(ip, port))
    threads.append(t)
    t.start()

for t in tqdm(threads, desc="Scanning", unit="port"):
    t.join()

print(f"{'PORT':<10} {'SERVICE'}")
print("-" * 25)

filename = f"scan_{ip.replace('.', '_')}.txt"

with open(filename, "w") as f:
    f.write(f"Scan results for {ip}\n")
    f.write("-" * 25 + "\n")
    f.write(f"{'PORT':<10} {'SERVICE'}\n")
    f.write("-" * 25 + "\n")

    for port in sorted(open_ports):
        service = services.get(port, "Unknown")
        print(f"{port:<10} {service}")
        f.write(f"{port:<10} {service}\n")

print(f"\nScan complete. Results saved to {filename}")