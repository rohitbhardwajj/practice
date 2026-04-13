from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"Hello World")

server = HTTPServer(("0.0.0.0", 5000), MyHandler)

print("Server running at http://0.0.0.0:5000/")
server.serve_forever()
#changes made
