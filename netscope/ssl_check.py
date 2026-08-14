import socket
import ssl
from datetime import datetime


def check_ssl_expiry(host: str, port: int = 443):
    """
    Return SSL certificate expiry information.
    """

    try:
        # SSL context create karo
        context = ssl.create_default_context()

        # TCP connection establish karo
        with socket.create_connection((host, port), timeout=5) as sock:
            # SSL/TLS handshake perform karo
            with context.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()

        expiry_str = cert["notAfter"]

        # Example format: 'Sep 15 12:00:00 2026 GMT'
        expiry_date = datetime.strptime(expiry_str, "%b %d %H:%M:%S %Y %Z")

        days_left = (expiry_date - datetime.utcnow()).days

        return {
            "valid": True,
            "expiry_date": expiry_date.strftime("%Y-%m-%d"),
            "days_left": days_left
        }

    except Exception as e:
        return {
            "valid": False,
            "error": str(e)
        }