import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer

class StatusHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            
            # التحقق من حالة واجهة wg0
            try:
                # تنفيذ أمر فحص WireGuard
                result = subprocess.run(['wg', 'show', 'wg0'], capture_output=True, text=True)
                
                if result.returncode == 0 and result.stdout.strip():
                    status = "سيرفر WireGuard يعمل بنجاح 🟢\n\nالتفاصيل:\n" + result.stdout
                else:
                    status = "سيرفر WireGuard متوقف 🔴"
            except Exception as e:
                status = f"حدث خطأ أثناء الفحص: {str(e)}"
                
            self.wfile.write(status.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    port = 8080
    print(f"Starting HTTP status server on port {port}...")
    server = HTTPServer(('0.0.0.0', port), StatusHandler)
    server.serve_forever()
