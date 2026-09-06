import subprocess
import time
import json
import urllib.request
import base64
import os
import websocket

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
user_data_dir = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile'
out_dir = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e'

proc = subprocess.Popen([
    edge_path,
    '--headless=new',
    '--remote-debugging-port=9235',
    '--remote-allow-origins=*',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-fre',
    f'--user-data-dir={user_data_dir}_temp',
    '--window-size=1440,900',
    'about:blank'
])

time.sleep(3)

try:
    tabs = json.loads(urllib.request.urlopen('http://localhost:9235/json').read())
    ws_url = tabs[0]['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url, timeout=15)
    
    msg_id = 1
    def send_cmd(method, params=None):
        global msg_id
        msg_id += 1
        curr_id = msg_id
        ws.send(json.dumps({"id": curr_id, "method": method, "params": params or {}}))
        while True:
            try:
                resp = json.loads(ws.recv())
                if resp.get("id") == curr_id:
                    return resp.get("result", {})
            except:
                return {}

    send_cmd("Network.enable")
    send_cmd("Network.setCacheDisabled", {"cacheDisabled": True})
    send_cmd("Runtime.enable")
    send_cmd("Page.enable")
    
    send_cmd("Page.navigate", {"url": "http://localhost:8080/index.html"})
    time.sleep(4)

    # Dismiss loader
    send_cmd("Runtime.evaluate", {
        "expression": "document.querySelector('.transition-w')?.remove(); document.querySelector('[data-start=\"hidden\"]')?.removeAttribute('data-start');"
    })
    time.sleep(1)

    # Capture 1: Initial state (clean contours, photo concealed)
    res1 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "blob_1_initial.png"), "wb") as f:
        f.write(base64.b64decode(res1["data"]))
    print("Saved blob_1_initial.png")

    # Simulate mouse movement over face area to produce fluid blobs
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            // Move cursor in circular strokes over the head area
            for (let angle = 0; angle <= Math.PI * 4; angle += 0.2) {
                let x = 720 + Math.cos(angle) * 120;
                let y = 430 + Math.sin(angle) * 80;
                window.dispatchEvent(new MouseEvent('mousemove', { clientX: x, clientY: y, bubbles: true }));
            }
        })()
        """
    })
    time.sleep(0.3)

    # Capture 2: While cursor is moving, only parts under blobs should be revealed
    res2 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "blob_2_fluid_blobs.png"), "wb") as f:
        f.write(base64.b64decode(res2["data"]))
    print("Saved blob_2_fluid_blobs.png")

    # Wait for fluid ripples to dissipate
    time.sleep(2.5)

    # Capture 3: Stopped moving, blobs have dissipated
    res3 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "blob_3_dissipated.png"), "wb") as f:
        f.write(base64.b64decode(res3["data"]))
    print("Saved blob_3_dissipated.png")

    ws.close()
finally:
    proc.terminate()
