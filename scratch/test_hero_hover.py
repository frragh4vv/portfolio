# -*- coding: utf-8 -*-
import subprocess
import time
import json
import urllib.request
import websocket
import base64
import os

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
USER_DATA_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile_hero_test"
ARTIFACTS_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e"

edge_proc = subprocess.Popen([
    EDGE_EXE,
    "--remote-debugging-port=9291",
    "--remote-allow-origins=*",
    f"--user-data-dir={USER_DATA_DIR}",
    "--no-first-run",
    "--no-default-browser-check",
    "--window-size=1440,900",
    "http://127.0.0.1:8000/index.html"
])

time.sleep(2)

tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9291/json").read())
target_tab = tabs[0]
for tab in tabs:
    if "index.html" in tab.get("url", ""):
        target_tab = tab
        break

ws = websocket.create_connection(target_tab["webSocketDebuggerUrl"])
msg_id = 0

def send(method, params=None):
    global msg_id
    msg_id += 1
    req = {"id": msg_id, "method": method}
    if params:
        req["params"] = params
    ws.send(json.dumps(req))
    while True:
        raw = ws.recv()
        resp = json.loads(raw)
        if resp.get("id") == msg_id:
            return resp

def eval_js(expr):
    res = send("Runtime.evaluate", {"expression": expr, "returnByValue": True})
    return res.get("result", {}).get("result", {}).get("value")

send("Runtime.enable")
send("Page.enable")
time.sleep(2.5)

# Simulate mouse movement across the center of the hero
eval_js("""
(() => {
  for (let i = 0; i < 20; i++) {
    const x = window.innerWidth * 0.35 + (i * window.innerWidth * 0.3 / 20);
    const y = window.innerHeight * 0.35 + (i * window.innerHeight * 0.3 / 20);
    const evt = new MouseEvent('mousemove', { clientX: x, clientY: y, bubbles: true });
    window.dispatchEvent(evt);
  }
})()
""")
time.sleep(1)

res = send("Page.captureScreenshot", {"format": "png"})
data = base64.b64decode(res["result"]["data"])
path = os.path.join(ARTIFACTS_DIR, "cp7_hero_hover.png")
with open(path, "wb") as f:
    f.write(data)
print(f"Captured: {path}")

ws.close()
edge_proc.terminate()
