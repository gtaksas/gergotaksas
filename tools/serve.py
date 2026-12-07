"""Local static preview server using only Python's standard library."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1] / "public"
os.chdir(ROOT)
server = ThreadingHTTPServer(("127.0.0.1", 8000), SimpleHTTPRequestHandler)
print("Previewing Gergő Taksás at http://localhost:8000 (Ctrl+C to stop)")
try:
    server.serve_forever()
except KeyboardInterrupt:
    pass
finally:
    server.server_close()
