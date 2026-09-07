# -*- coding: utf-8 -*-
import subprocess
import time
import json
import urllib.request
import websocket

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
USER_DATA_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile_net"

edge_proc = subprocess.Popen([
    EDGE_EXE,
    "--remote-debugging-port=9286",
    "--remote-allow-origins=*",
    f"--user-data-dir={USER_DATA_DIR}",
    "--no-first-run",
    "--no-default-browser-check",
    "--window-size=1440,900",
    "http://127.0.0.1:8000/index.html"
])

time.sleep(2)

tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9286/json").read())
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

send("Network.enable")
send("Page.reload", {"ignoreCache": True})

failed = []
start = time.time()
while time.time() - start < 4:
    try:
        ws.settimeout(0.5)
        raw = ws.recv()
        msg = json.loads(raw)
        method = msg.get("method", "")
        if method == "Network.responseReceived":
            res = msg["params"]["response"]
            if res["status"] >= 400:
                failed.append((res["status"], res["url"]))
    except websocket.WebSocketTimeoutException:
        pass

print("=== 400+ NETWORK REQUESTS ===")
for st, url in failed:
    print(st, url)

ws.close()
edge_proc.terminate()
