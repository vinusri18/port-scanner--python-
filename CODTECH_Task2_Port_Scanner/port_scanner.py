"""
CODTECH Internship - Task 2: Port Scanner (Python)
Safe learning version: scans localhost only.
"""
import socket
from datetime import datetime

COMMON_PORTS = [
    20, 21, 22, 23, 25, 53, 80, 110, 123, 135, 139, 143,
    443, 445, 465, 587, 993, 995, 1433, 1521, 3306, 3389,
    5432, 5900, 6379, 8080, 8443, 27017
]
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "::1"}


def scan_port(host: str, port: int, timeout: float = 0.4) -> bool:
    """Return True if a TCP connection to this local port succeeds."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            return sock.connect_ex((host, port)) == 0
    except OSError:
        return False


def main():
    print("=" * 48)
    print("       LOCALHOST PORT SCANNER")
    print("=" * 48)
    print("Safety scope: this program scans your own computer only.")
    host = input("Enter target (localhost or 127.0.0.1): ").strip().lower()

    if host not in ALLOWED_HOSTS or host == "::1":
        print("Target rejected. Use localhost or 127.0.0.1 only.")
        return

    print("\n1. Scan common ports")
    print("2. Scan a small custom range (maximum 256 ports)")
    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        ports = COMMON_PORTS
    elif choice == "2":
        try:
            start = int(input("Starting port (1-65535): "))
            end = int(input("Ending port (1-65535): "))
        except ValueError:
            print("Please enter valid whole numbers.")
            return
        if not (1 <= start <= end <= 65535) or end - start + 1 > 256:
            print("Invalid range. Use valid ports and a range of at most 256 ports.")
            return
        ports = range(start, end + 1)
    else:
        print("Invalid choice.")
        return

    print(f"\nScanning {host} at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 48)
    open_ports = []

    for port in ports:
        if scan_port(host, port):
            try:
                service = socket.getservbyport(port, "tcp")
            except OSError:
                service = "unknown"
            open_ports.append((port, service))
            print(f"[OPEN] Port {port:<5} Service: {service}")

    print("-" * 48)
    if open_ports:
        print(f"Scan complete. Open TCP ports found: {len(open_ports)}")
    else:
        print("Scan complete. No open ports found in the selected list.")
    print("Only localhost was scanned.")


if __name__ == "__main__":
    main()
