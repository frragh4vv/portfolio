# -*- coding: utf-8 -*-
import subprocess
import time
import json
import urllib.request
import websocket
import base64
import os

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
USER_DATA_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile_test_now"
ARTIFACTS_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e"

edge_proc = subprocess.Popen([
    EDGE_EXE,
    "--remote-debugging-port=9289",
    "--remote-allow-origins=*",
    f"--user-data-dir={USER_DATA_DIR}",
    "--no-first-run",
    "--no-default-browser-check",
    "--window-size=1440,900",
    "http://127.0.0.1:8000/index.html"
])

time.sleep(2)

tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9289/json").read())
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

send("Runtime.enable")
send("Log.enable")
time.sleep(3)

# Capture screenshot
res = send("Page.captureScreenshot", {"format": "png"})
data = base64.b64decode(res["result"]["data"])
path = os.path.join(ARTIFACTS_DIR, "index_rendered_after_js_fix.png")
with open(path, "wb") as f:
    f.write(data)
print(f"Captured {path}")

ws.close()
edge_proc.terminate()
