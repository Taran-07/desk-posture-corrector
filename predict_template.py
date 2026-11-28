import json, math
from http.server import BaseHTTPRequestHandler
M = json.loads('''__MODEL__''')  # weights embedded by export_vercel.py (pure Python, no numpy needed)
def predict(f):
    x = [(v - m) / s for v, m, s in zip(f, M["mu"], M["sd"])]; n = len(M["W"])
    for i, (W, b) in enumerate(zip(M["W"], M["b"])):
        y = [sum(x[r] * W[r][c] for r in range(len(x))) + b[c] for c in range(len(b))]
        x = [max(0.0, v) for v in y] if i < n - 1 else y
    mx = max(x); e = [math.exp(v - mx) for v in x]; t = sum(e); return [v / t for v in e]
class handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        body = json.dumps(obj).encode(); self.send_response(code)
        self.send_header("Content-Type", "application/json"); self.send_header("Cache-Control", "no-store")
        self.end_headers(); self.wfile.write(body)
    def do_GET(self): self._send(200, {"classes": M["classes"]})
    def do_POST(self):
        try:
            f = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))["features"]
            assert len(f) == 6 and all(isinstance(v, (int, float)) for v in f)
        except Exception: return self._send(400, {"error": "need 6 numeric features"})
        p = predict(f); c = max(range(len(p)), key=p.__getitem__)
        self._send(200, {"label": M["classes"][c], "cls": c, "confidence": p[c], "probs": dict(zip(M["classes"], p))})
