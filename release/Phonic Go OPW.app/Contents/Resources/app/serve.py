#!/usr/bin/env python3
from __future__ import annotations

import argparse
import http.server
import pathlib
import socket
import socketserver


class ReusableTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


def get_local_ip() -> str:
    probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        probe.connect(("8.8.8.8", 80))
        return probe.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        probe.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve the Phonic Go app on your LAN.")
    parser.add_argument("--host", default="0.0.0.0", help="Host to bind. Default: 0.0.0.0")
    parser.add_argument("--port", type=int, default=8080, help="Port to bind. Default: 8080")
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent
    handler = lambda *handler_args, **handler_kwargs: http.server.SimpleHTTPRequestHandler(
        *handler_args,
        directory=str(root),
        **handler_kwargs,
    )

    with ReusableTCPServer((args.host, args.port), handler) as httpd:
        lan_ip = get_local_ip()
        print(f"Serving Phonic Go from {root}")
        print(f"Local:   http://127.0.0.1:{args.port}")
        print(f"LAN IP:  http://{lan_ip}:{args.port}")
        print("Press Ctrl+C to stop.")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
