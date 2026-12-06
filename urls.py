import platform, socket, time
from importlib.metadata import version
from django.http import HttpResponse, JsonResponse
from django.urls import path

START = time.time()

def info():
    return {"application": "demo-django", "framework": "Django " + version("django"),
            "python": platform.python_version(), "machine": socket.gethostname(),
            "uptime_s": round(time.time() - START)}

def home(request):
    rows = "".join(f"<tr><td>{k}</td><td><b>{v}</b></td></tr>" for k, v in info().items())
    return HttpResponse(f"""<!doctype html><html lang="fr"><meta charset="utf-8"><title>Demo Django</title>
<body style="font-family:system-ui;max-width:560px;margin:50px auto;padding:0 16px">
<h1>🚀 Déployé par MiniPaaS</h1><p>Application <b>Django</b> dans un conteneur LXC.</p>
<table border="1" cellpadding="8" style="border-collapse:collapse;width:100%">{rows}</table>
<p><a href="/health">/health</a></p></body></html>""")

def health(request):
    return JsonResponse({"status": "ok"})

urlpatterns = [path("", home), path("health", health)]
