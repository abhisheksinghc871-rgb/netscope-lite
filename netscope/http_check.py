import requests


def check_http(url: str):
    """
    Return HTTP status code and server header.
    """

    # Agar user ne protocol nahi diya ho toh HTTPS assume karo
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        response = requests.get(url, timeout=5)

        return {
            "url": response.url,
            "status_code": response.status_code,
            "server": response.headers.get("Server", "Unknown")
        }

    except requests.RequestException as e:
        return {
            "url": url,
            "status_code": "ERROR",
            "server": str(e)
        }