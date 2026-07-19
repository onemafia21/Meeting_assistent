from http.server import SimpleHTTPRequestHandler, HTTPServer
import json

class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/delete":
            length = int(self.headers['Content-Length'])
            data = json.loads(self.rfile.read(length))

            with open("my_calendar/events.json", "w") as f:
                json.dump(data, f, indent=4)

            self.send_response(200)
            self.end_headers()

server = HTTPServer(("localhost", 8000), Handler)
server.serve_forever()
