import socket


def dns_lookup(domain: str) -> str:
    """Return IP address for a domain."""
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return "DNS lookup failed"