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
    '--remote-debugging-port=9231',
    '--remote-allow-origins=*',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-fre',
    f'--user-data-dir={user_data_dir}',
    '--window-size=1440,900',
    'http://localhost:8080/index.html'
])

time.sleep(3)

try:
    tabs = json.loads(urllib.request.urlopen('http://localhost:9231/json').read())
    ws_url = tabs[0]['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url, timeout=15)
    
    msg_id = 1
    def send_cmd(method, params=None):
        global msg_id
        msg_id += 1
        curr_id = msg_id
        ws.send(json.dumps({"id": curr_id, "method": method, "params": params or {}}))
        while True:
            resp = json.loads(ws.recv())
            if resp.get("id") == curr_id:
                return resp.get("result", {})

    send_cmd("Network.enable")
    send_cmd("Network.setCacheDisabled", {"cacheDisabled": True})
    send_cmd("Runtime.enable")
    send_cmd("Page.enable")
    
    # Capture 1: Loading Dev Screen
    res_load = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "new_1_loading_screen.png"), "wb") as f:
        f.write(base64.b64decode(res_load["data"]))
    print("Saved new_1_loading_screen.png")

    time.sleep(3) # wait for intro transition

    # Dismiss transition if still lingering
    send_cmd("Runtime.evaluate", {
        "expression": "document.querySelector('.transition-w')?.remove(); document.querySelector('[data-start=\"hidden\"]')?.removeAttribute('data-start');"
    })
    time.sleep(1)

    # Capture 2: Initial state with wireframe
    res_init = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "new_2_initial_wireframe.png"), "wb") as f:
        f.write(base64.b64decode(res_init["data"]))
    print("Saved new_2_initial_wireframe.png")

    # Simulate mouse movement over the head to trigger fluid blobs
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            for (let angle = 0; angle <= Math.PI * 4; angle += 0.2) {
                let x = 720 + Math.cos(angle) * 140;
                let y = 430 + Math.sin(angle) * 90;
                window.dispatchEvent(new MouseEvent('mousemove', { clientX: x, clientY: y, bubbles: true }));
            }
        })()
        """
    })
    time.sleep(0.3)

    # Capture 3: Fluid blobs revealing uncut photo with wireframe
    res_blob = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "new_3_fluid_uncut_photo.png"), "wb") as f:
        f.write(base64.b64decode(res_blob["data"]))
    print("Saved new_3_fluid_uncut_photo.png")

    ws.close()
finally:
    proc.terminate()
