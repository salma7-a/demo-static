import platform, socket, time
from importlib.metadata import version
from flask import Flask, jsonify

app = Flask(__name__)
START = time.time()

def info():
    return {"application": "demo-flask", "framework": "Flask " + version("flask"),
            "python": platform.python_version(), "machine": socket.gethostname(),
            "uptime_s": round(time.time() - START)}

PAGE = """<!doctype html><html lang="fr"><meta charset="utf-8"><title>Demo Flask</title>
<body style="font-family:system-ui;max-width:560px;margin:50px auto;padding:0 16px">
<h1>🚀 Déployé par MiniPaaS</h1><p>Cette application tourne <b>dans un conteneur LXC</b> créé automatiquement.</p>
<table border="1" cellpadding="8" style="border-collapse:collapse;width:100%">{rows}</table>
<p><a href="/health">/health</a> · <a href="/api/info">/api/info</a></p></body></html>"""

@app.route("/")
def home():
    rows = "".join(f"<tr><td>{k}</td><td><b>{v}</b></td></tr>" for k, v in info().items())
    return PAGE.format(rows=rows)

@app.route("/health")
def health():
    return jsonify(status="ok")

@app.route("/api/info")
def api_info():
    return jsonify(info())
