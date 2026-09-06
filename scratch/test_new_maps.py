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

# Launch Edge with proper flags
proc = subprocess.Popen([
    edge_path,
    '--headless=new',
    '--remote-debugging-port=9228',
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
    tabs = json.loads(urllib.request.urlopen('http://localhost:9228/json').read())
    target = None
    for t in tabs:
        if 'localhost:8080' in t.get('url', ''):
            target = t
            break
    if not target and tabs:
        target = tabs[0]
        
    ws_url = target.get('webSocketDebuggerUrl')
    print("Connecting to ws:", ws_url)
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

    send_cmd("Runtime.enable")
    send_cmd("Page.enable")
    send_cmd("Console.enable")
    
    # Wait for assets to load
    print("Waiting 5s for Three.js textures to load...")
    time.sleep(5)

    # 1. Clear loader
    send_cmd("Runtime.evaluate", {
        "expression": "document.querySelector('.transition-w')?.remove(); document.querySelector('[data-start=\"hidden\"]')?.removeAttribute('data-start');"
    })
    time.sleep(1)

    # Capture 1: Default front view
    res1 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "test_new_textures_default.png"), "wb") as f:
        f.write(base64.b64decode(res1["data"]))
    print("Saved test_new_textures_default.png")

    # Move mouse to test parallax displacement
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            const ev = new MouseEvent('mousemove', {
                clientX: 250,
                clientY: 250,
                bubbles: true
            });
            window.dispatchEvent(ev);
            document.dispatchEvent(ev);
        })()
        """
    })
    time.sleep(2)

    # Capture 2: Mouse moved (tilt / depth check)
    res2 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "test_new_textures_tilt.png"), "wb") as f:
        f.write(base64.b64decode(res2["data"]))
    print("Saved test_new_textures_tilt.png")

    # Capture 3: Hover on hero (golden helmet check)
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            const el = document.querySelector('.home-hero') || document.querySelector('[data-gl-helmet="hover"]');
            if (el) el.dispatchEvent(new MouseEvent('mouseenter', { bubbles: false }));
        })()
        """
    })
    time.sleep(2)

    res3 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "test_new_textures_hover.png"), "wb") as f:
        f.write(base64.b64decode(res3["data"]))
    print("Saved test_new_textures_hover.png")

    ws.close()
finally:
    proc.terminate()
