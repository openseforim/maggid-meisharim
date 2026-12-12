"""Local preview of this reader at /ari-nohem/, with the Open Seforim site assets (/assets/...) from the sibling
openseforim-site repo. Not used by the build.   py -3.13 scripts/serve_preview.py [port]"""
import functools
import http.server
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT.parent / "openseforim-site"


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        p = unquote(path.split("?", 1)[0].split("#", 1)[0])
        if p.startswith("/ari-nohem/") or p == "/ari-nohem":
            return str(ROOT / "docs" / p[len("/ari-nohem/"):])
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8770
    http.server.ThreadingHTTPServer(("127.0.0.1", port),
                                    functools.partial(Handler, directory=str(SITE))).serve_forever()
