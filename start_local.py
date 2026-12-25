from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os, webbrowser, threading

ROOT = Path(__file__).resolve().parent / "public"
os.chdir(ROOT)
URL = "http://127.0.0.1:8000"
server = ThreadingHTTPServer(("127.0.0.1", 8000), SimpleHTTPRequestHandler)
print(f"Сайт запущен: {URL}")
print("Чтобы остановить сервер, нажмите Ctrl+C в этом окне.")
threading.Timer(0.8, lambda: webbrowser.open(URL)).start()
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nЛокальный сервер остановлен.")
finally:
    server.server_close()
