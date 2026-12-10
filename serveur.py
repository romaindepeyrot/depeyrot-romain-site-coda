import http.server
import socket
import socketserver

PORT = 8000

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    ip = get_local_ip()
    print("=========================================")
    print(" Serveur lance ! (Ctrl+C pour couper)")
    print(f" Sur PC        : http://localhost:{PORT}")
    print(f" Sur Tel & 3DS : http://{ip}:{PORT}")
    print("=========================================")
    httpd.serve_forever()
