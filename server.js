const express = require("express");
const os = require("os");
const app = express();
const PORT = process.env.PORT || 3000;
const start = Date.now();

const info = () => ({
  application: "demo-node", framework: "Express " + require("express/package.json").version,
  node: process.version, machine: os.hostname(), uptime_s: Math.round((Date.now() - start) / 1000)
});

app.get("/", (req, res) => {
  const rows = Object.entries(info()).map(([k, v]) => `<tr><td>${k}</td><td><b>${v}</b></td></tr>`).join("");
  res.send(`<!doctype html><html lang="fr"><meta charset="utf-8"><title>Demo Node</title>
<body style="font-family:system-ui;max-width:560px;margin:50px auto;padding:0 16px">
<h1>🚀 Déployé par MiniPaaS</h1><p>Application <b>Node.js / Express</b> dans un conteneur LXC.</p>
<table border="1" cellpadding="8" style="border-collapse:collapse;width:100%">${rows}</table>
<p><a href="/health">/health</a> · <a href="/api/info">/api/info</a></p></body></html>`);
});
app.get("/health", (req, res) => res.json({ status: "ok" }));
app.get("/api/info", (req, res) => res.json(info()));
app.listen(PORT, () => console.log("Serveur sur le port " + PORT));
