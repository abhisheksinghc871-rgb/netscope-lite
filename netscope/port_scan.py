import socket


COMMON_PORTS = {
    22: "SSH",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    6379: "Redis",
    8080: "HTTP-ALT"
}


def scan_ports(host: str, timeout: float = 1.0):
    results = []

    for port, service in COMMON_PORTS.items():
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(timeout)
                result = sock.connect_ex((host, port))

                if result == 0:
                    results.append((port, service, "OPEN"))
                else:
                    results.append((port, service, "CLOSED"))

        except Exception:
            results.append((port, service, "ERROR"))

    return results