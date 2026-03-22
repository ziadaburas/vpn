import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer

class StatusHandler(BaseHTTPRequestHandler):
    # إضافة دعم لطلبات HEAD لكي تنجح فحوصات Render
    def do_HEAD(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()

    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            
            try:
                result = subprocess.run(['wg', 'show', 'wg0'], capture_output=True, text=True)
                if result.returncode == 0 and result.stdout.strip():
                    status = "سيرفر WireGuard يعمل بنجاح 🟢\n\n" + result.stdout
                else:
                    status = "خادم الويب يعمل 🟢\nلكن WireGuard متوقف 🔴 (Render يمنع صلاحيات الشبكة NET_ADMIN)"
            except Exception as e:
                status = f"حدث خطأ: {str(e)}"
                
            self.wfile.write(status.encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    port = 8080
    print(f"Starting HTTP status server on port {port}...")
    server = HTTPServer(('0.0.0.0', port), StatusHandler)
    server.serve_forever()
