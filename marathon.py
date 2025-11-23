"""
Marathon Pacing Strategy Solver
AI Assignment - Search Algorithms
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import webbrowser
import threading
import time
class RequestHandler(BaseHTTPRequestHandler):
    """HTTP request handler to serve the HTML file"""
    def do_GET(self):
        """Handle GET requests"""
        try:
            # Read the HTML file
            with open('index.html', 'r', encoding='utf-8') as file:
                content = file.read()
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            # Error if index.html is not found
            self.send_response(404)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            error_msg = "<h1>Error: index.html not found!</h1><p>Make sure index.html is in the same folder as marathon_solver.py</p>"
            self.wfile.write(error_msg.encode('utf-8'))
    def log_message(self, format, *args):
        """Suppress logging messages"""
        pass
def open_browser(port):
    """Open browser after server starts"""
    time.sleep(1)
    webbrowser.open(f'http://localhost:{port}')
def run_server(port=8000):
    """Start the HTTP server"""
    server = HTTPServer(('localhost', port), RequestHandler)
    print(f"Server running at http://localhost:{port}")
    # Open browser automatically
    threading.Thread(target=open_browser, args=(port,), daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.shutdown()
if __name__ == '__main__':
    run_server()