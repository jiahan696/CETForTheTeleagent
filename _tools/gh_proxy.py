"""CONNECT tunnel with DoH/known-IP fallback (in-process helper)."""
from __future__ import annotations

import json
import socket
import socketserver
import sys
import threading
import urllib.parse
import urllib.request

LISTEN_HOST = "127.0.0.1"
LISTEN_PORT = 8899
DOH_ENDPOINT = "https://doh.pub/dns-query"

KNOWN: dict[str, list[str]] = {
    "github.com": [
        "140.82.112.3",
        "140.82.113.3",
        "140.82.121.4",
        "20.205.243.166",
    ],
    "api.github.com": ["140.82.112.6", "140.82.113.6", "20.205.243.168"],
    "uploads.github.com": ["140.82.112.6", "140.82.113.6", "20.205.243.168"],
    "codeload.github.com": ["140.82.112.9", "140.82.113.9"],
    "objects.githubusercontent.com": ["185.199.108.133", "185.199.109.133"],
    "raw.githubusercontent.com": ["185.199.108.133", "185.199.109.133"],
}

_cache: dict[str, str] = {}
_lock = threading.Lock()


def _doh(host: str) -> list[str]:
    query = urllib.parse.urlencode({"name": host, "type": "A"})
    request = urllib.request.Request(
        f"{DOH_ENDPOINT}?{query}", headers={"accept": "application/dns-json"}
    )
    with urllib.request.urlopen(request, timeout=6) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return [row["data"] for row in payload.get("Answer", []) if row.get("type") == 1]


def candidates(host: str) -> list[str]:
    with _lock:
        cached = _cache.get(host)
    options: list[str] = [cached] if cached else []
    options += [ip for ip in KNOWN.get(host, []) if ip not in options]
    try:
        options.extend(ip for ip in _doh(host) if ip not in options)
    except Exception as exc:
        print(f"[proxy] doh failed for {host}: {exc}", file=sys.stderr, flush=True)
    return options


class Tunnel(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        client = self.request
        data = b""
        while b"\r\n\r\n" not in data:
            chunk = client.recv(4096)
            if not chunk:
                return
            data += chunk
            if len(data) > 65536:
                return
        request_line = data.split(b"\r\n", 1)[0].decode("latin-1")
        parts = request_line.split()
        if len(parts) != 3 or parts[0].upper() != "CONNECT":
            client.sendall(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n")
            return
        host, _, port_text = parts[1].rpartition(":")
        port = int(port_text or "443")

        upstream = None
        last_error = "no address"
        for address in candidates(host):
            try:
                upstream = socket.create_connection((address, port), timeout=12)
                upstream.settimeout(None)
                with _lock:
                    _cache[host] = address
                break
            except OSError as exc:
                last_error = f"{address}: {exc}"
                continue
        if upstream is None:
            with _lock:
                _cache.pop(host, None)
            print(f"[proxy] connect failed {host}: {last_error}", file=sys.stderr, flush=True)
            client.sendall(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
            return

        client.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")

        def pump(source: socket.socket, target: socket.socket) -> None:
            try:
                while True:
                    block = source.recv(65536)
                    if not block:
                        break
                    target.sendall(block)
            except OSError as exc:
                print(f"[proxy] pump error: {exc}", file=sys.stderr, flush=True)
            finally:
                try:
                    target.shutdown(socket.SHUT_WR)
                except OSError:
                    pass

        thread = threading.Thread(target=pump, args=(client, upstream), daemon=True)
        thread.start()
        pump(upstream, client)
        thread.join(timeout=5)
        try:
            upstream.close()
        except OSError:
            pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    server = Server((LISTEN_HOST, LISTEN_PORT), Tunnel)
    print(f"proxy listening on {LISTEN_HOST}:{LISTEN_PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass