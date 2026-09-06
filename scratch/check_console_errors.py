import subprocess
import time
import json
import urllib.request
import websocket

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
user_data_dir = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile'

proc = subprocess.Popen([
    edge_path,
    '--headless=new',
    '--remote-debugging-port=9232',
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
    tabs = json.loads(urllib.request.urlopen('http://localhost:9232/json').read())
    ws_url = tabs[0]['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url, timeout=10)
    
    ws.send(json.dumps({"id": 1, "method": "Runtime.enable"}))
    ws.send(json.dumps({"id": 2, "method": "Page.enable"}))
    ws.send(json.dumps({"id": 3, "method": "Network.enable"}))
    ws.send(json.dumps({"id": 4, "method": "Network.setCacheDisabled", "params": {"cacheDisabled": True}}))
    ws.send(json.dumps({"id": 5, "method": "Page.navigate", "params": {"url": "http://localhost:8080/index.html"}}))
    
    start = time.time()
    while time.time() - start < 8:
        try:
            raw = ws.recv()
            msg = json.loads(raw)
            method = msg.get("method", "")
            if "exception" in method.lower() or "exception" in str(msg).lower():
                print("EXCEPTION:", json.dumps(msg, indent=2))
            elif "consoleAPICalled" in method:
                args = msg.get("params", {}).get("args", [])
                text = " ".join([str(a.get("value", a)) for a in args])
                print("CONSOLE:", text)
        except Exception as e:
            pass
    ws.close()
finally:
    proc.terminate()
