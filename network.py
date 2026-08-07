import json
import socket
import urllib.request

GAME_VERSION = "4.5"
TCP_PORT = 50000
MAX_PLAYERS = 16
MAX_TEAM_PLAYERS = 8
TICK_RATE = 60
STATE_RATE = 20

def send_json(sock, data):
    sock.sendall((json.dumps(data, separators=(",", ":")) + "\n").encode("utf-8"))

def parse_server_address(value):
    value = value.strip()

    if not value:
        raise ValueError("ENTER THE HOST IP")

    host = value
    port = TCP_PORT

    if value.count(":") == 1:
        possible_host, possible_port = value.rsplit(":", 1)

        if possible_port.isdigit():
            host = possible_host.strip()
            port = int(possible_port)

    if not host:
        raise ValueError("ENTER THE HOST IP")
    if port < 1 or port > 65535:
        raise ValueError("INVALID PORT")

    return host, port

def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def get_public_ip():
    services = [
        "https://api.ipify.org",
        "https://checkip.amazonaws.com"
    ]

    for service in services:
        try:
            with urllib.request.urlopen(service, timeout=4) as response:
                ip = response.read().decode("utf-8").strip()
                socket.inet_aton(ip)
                return ip
        except (OSError, ValueError, urllib.error.URLError):
            pass

    return "UNAVAILABLE"
