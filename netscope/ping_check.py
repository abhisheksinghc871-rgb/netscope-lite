import subprocess
import platform


def ping_host(host: str) -> bool:
    """
    Returns True if host is reachable, otherwise False.
    Works on Windows, Linux, and macOS.
    """

    # Windows uses -n, Linux/macOS use -c
    param = "-n" if platform.system().lower() == "windows" else "-c"

    command = ["ping", param, "1", host]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0