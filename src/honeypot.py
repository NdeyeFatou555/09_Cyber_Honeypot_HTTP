from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json, time, os
os.makedirs("outputs", exist_ok=True)
LOG = "outputs/requests.log"
class Honey(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        entry = {"time": time.time(), "ip": self.client_address[0], "path": parsed.path, "query": parsed.query, "headers": dict(self.headers)}
        with open(LOG,"a") as f: f.write(json.dumps(entry)+"\n")
        self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
    def log_message(self, format, *args): return
if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8088), Honey)
    print("✅ Honeypot HTTP sur port 8088 (Ctrl+C pour arrêter)")
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    server.server_close()