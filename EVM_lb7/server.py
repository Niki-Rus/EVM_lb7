from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class HttpGetHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            html = "<html><head><meta charset='utf-8'><title>Python Server</title></head><body><h1>Hello from Python server</h1></body></html>"
            self.wfile.write(html.encode("utf-8"))
        elif self.path == "/status":
            self.send_response(200)
            self.send_header("Content-type", "application/json; charset=utf-8")
            self.end_headers()
            status_data = {"status": "ok", "message": "server is alive"}
            self.wfile.write(json.dumps(status_data, ensure_ascii=False).encode("utf-8"))
        elif self.path == "/data":
            self.send_response(200)
            self.send_header("Content-type", "application/json; charset=utf-8")
            self.end_headers()
            test_data = {"id": 1, "name": "Test data", "values": [10, 20, 30]}
            self.wfile.write(json.dumps(test_data, ensure_ascii=False).encode("utf-8"))
        else:
            self.send_response(404)
            self.send_header("Content-type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write("404 Not Found".encode("utf-8"))

def run(server_class=HTTPServer, handler_class=HttpGetHandler):
    server_address = ("127.0.0.1", 8000)
    httpd = server_class(server_address, handler_class)
    print("HTTP-сервер запущен на http://127.0.0.1:8000 ...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.server_close()

if __name__ == "__main__":
    run()