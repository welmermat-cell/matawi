from http.server import BaseHTTPRequestHandler, HTTPServer
import json, os

messages = []

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/messages':
            self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers()
            self.wfile.write(json.dumps(messages).encode())
        else:
            path = 'mat_awi.html' if self.path=='/' else self.path[1:]
            if os.path.exists(path):
                self.send_response(200); self.end_headers()
                self.wfile.write(open(path,'rb').read())
            else:
                self.send_response(404); self.end_headers()
    def do_POST(self):
        if self.path == '/send':
            l = int(self.headers.get('Content-Length',0))
            msg = json.loads(self.rfile.read(l))
            messages.append(msg)
            self.send_response(200); self.end_headers()
            self.wfile.write(b'ok')
    def log_message(self,*a): pass

port = int(os.environ.get('PORT', 8000))
print(f"Matawi LIVE on port {port}")
HTTPServer(('0.0.0.0',port),H).serve_forever()