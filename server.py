import ssl
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            status, body = 200, b"HTTPS server works\n"
        else:
            status, body = 404, b"Not found\n"
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.minimum_version = ssl.TLSVersion.TLSv1_2
context.load_cert_chain(BASE / "cert.pem", BASE / "key.pem")
with ThreadingHTTPServer(("127.0.0.1", 8443), Handler) as server:
    server.socket = context.wrap_socket(server.socket, server_side=True)
    print("https://localhost:8443", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
