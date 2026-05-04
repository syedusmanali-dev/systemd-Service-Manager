from http.server import SimpleHTTPRequestHandler
from socketserver import TCPServer

PORT = 8000

print("Starting Service Monitor...")

handler = SimpleHTTPRequestHandler

with TCPServer(("", PORT), handler) as httpd:
    print(f"Server running at http://localhost:{PORT}")
    httpd.serve_forever()