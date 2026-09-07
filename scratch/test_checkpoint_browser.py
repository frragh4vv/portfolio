import subprocess
import time
import json
import urllib.request
import os
import websocket
import base64

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(edge_path):
    edge_path = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'

user_data_dir = os.path.abspath('scratch/edge_profile_checkpoint')

proc = subprocess.Popen([
    edge_path,
    '--headless=new',
    '--remote-debugging-port=9260',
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
    tabs = json.loads(urllib.request.urlopen('http://localhost:9260/json').read())
    ws_url = tabs[0]['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url, timeout=10)
    
    ws.send(json.dumps({"id": 1, "method": "Runtime.enable"}))
    ws.send(json.dumps({"id": 2, "method": "Page.enable"}))
    ws.send(json.dumps({"id": 3, "method": "Log.enable"}))
    ws.send(json.dumps({"id": 4, "method": "Network.enable"}))
    ws.send(json.dumps({"id": 5, "method": "Page.navigate", "params": {"url": "http://localhost:8000/test_checkpoint.html"}}))
    
    start = time.time()
    errors = []
    while time.time() - start < 8:
        try:
            ws.settimeout(0.5)
            raw = ws.recv()
            msg = json.loads(raw)
            method = msg.get("method", "")
            params = msg.get("params", {})
            if "exceptionThrown" in method:
                errors.append(("EXCEPTION", json.dumps(params)))
            elif "consoleAPICalled" in method and params.get("type") == "error":
                args = params.get("args", [])
                text = " ".join([str(a.get("value", a)) for a in args])
                errors.append(("CONSOLE_ERROR", text))
        except Exception:
            pass

    print("Total errors caught:", len(errors))
    for etype, err in errors:
        print(f"[{etype}] {err[:200]}")

    # Capture screenshot
    ws.send(json.dumps({"id": 10, "method": "Page.captureScreenshot"}))
    while True:
        raw = ws.recv()
        msg = json.loads(raw)
        if msg.get("id") == 10:
            data = msg.get("result", {}).get("data", "")
            out_path = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\test_checkpoint_preview.png"
            with open(out_path, "wb") as f:
                f.write(base64.b64decode(data))
            print("Saved test_checkpoint_preview.png successfully!")
            break

    ws.close()
finally:
    proc.terminate()
