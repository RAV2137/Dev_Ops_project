from http.server import HTTPServer, BaseHTTPRequestHandler 
import json 
from datetime import datetime

class MockServer(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")    
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=4).encode("utf-8"))


    def do_GET(self):

        if self.path == "/health":
            self.send_json({
                "status": "UP",
                "server": "Mock Server",
                "timestamp": datetime.now().isoformat()
            })

        else:
            self.send_json({
                "error": "Endpoint not found",
                "path": self.path
            }, 404)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), MockServer)


print("================================")
print(" MOCK SERVER STARTED")
print("================================")
print("Health: http://localhost:8000/health")
print("================================")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    server.server_close()