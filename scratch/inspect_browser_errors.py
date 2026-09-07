import subprocess
import time
import json
import urllib.request
import os
import websocket

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(edge_path):
    edge_path = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'

user_data_dir = os.path.abspath('scratch/edge_profile_inspect_errors')

proc = subprocess.Popen([
    edge_path,
    '--headless=new',
    '--remote-debugging-port=9255',
    '--remote-allow-origins=*',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-fre',
    f'--user-data-dir={user_data_dir}',
    '--window-size=1440,900',
    'about:blank'
])

time.sleep(2)
try:
    tabs = json.loads(urllib.request.urlopen('http://localhost:9255/json').read())
    ws_url = tabs[0]['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url, timeout=10)
    
    ws.send(json.dumps({"id": 1, "method": "Runtime.enable"}))
    ws.send(json.dumps({"id": 2, "method": "Page.enable"}))
    ws.send(json.dumps({"id": 3, "method": "Log.enable"}))
    ws.send(json.dumps({"id": 4, "method": "Network.enable"}))
    ws.send(json.dumps({"id": 5, "method": "Network.setCacheDisabled", "params": {"cacheDisabled": True}}))
    ws.send(json.dumps({"id": 6, "method": "Page.navigate", "params": {"url": "http://localhost:8000/index.html"}}))
    
    start = time.time()
    while time.time() - start < 10:
        try:
            ws.settimeout(0.5)
            raw = ws.recv()
            msg = json.loads(raw)
            method = msg.get("method", "")
            params = msg.get("params", {})
            if "exceptionThrown" in method:
                print("EXCEPTION:", json.dumps(params, indent=2))
            elif "consoleAPICalled" in method:
                args = params.get("args", [])
                text = " ".join([str(a.get("value", a)) for a in args])
                print("CONSOLE:", params.get("type"), text)
            elif "entryAdded" in method:
                entry = params.get("entry", {})
                print("LOG ENTRY:", entry.get("level"), entry.get("text"))
            elif "loadingFailed" in method:
                print("NETWORK FAILED:", params.get("errorText"), params.get("type"))
            elif "responseReceived" in method:
                resp = params.get("response", {})
                if resp.get("status", 200) >= 400:
                    print("HTTP ERROR:", resp.get("status"), resp.get("url"))
        except Exception:
            pass
    ws.close()
finally:
    proc.terminate()
