from http.server import HTTPServer, SimpleHTTPRequestHandler


class HelloWorldHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b'hello world')

        elif self.path == '/teachme':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"lesson":"Teach Me feature test"}')

        else:
            super().do_GET()


HTTPServer(("", 8080), HelloWorldHandler).serve_forever()
