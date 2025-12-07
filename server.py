from http.server import HTTPServer, BaseHTTPRequestHandler


class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # HTTP 200 OK
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        # Response body
        html = """
        <html>
          <head><title>EC2 Web Server</title></head>
          <body>
            <h1>Hello from EC2!</h1>
            <p>This page is served by a basic Python HTTP server running on AWS.</p>
          </body>
        </html>
        """
        self.wfile.write(html.encode("utf-8"))


if __name__ == "__main__":
    host = "0.0.0.0"  # Listen on all interfaces
    port = 8000       # You can change this if you want

    httpd = HTTPServer((host, port), SimpleHandler)
    print(f"Serving on http://{host}:{port}")
    httpd.serve_forever()
