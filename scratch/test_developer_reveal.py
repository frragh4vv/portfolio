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

    send_cmd("Network.enable")
    send_cmd("Network.setCacheDisabled", {"cacheDisabled": True})
    send_cmd("Runtime.enable")
    send_cmd("Page.enable")
    
    # Reload page with cache disabled
    send_cmd("Page.reload", {"ignoreCache": True})
    time.sleep(0.8)

    # Capture 0: Loading screen
    res0 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "new_loader_screen.png"), "wb") as f:
        f.write(base64.b64decode(res0["data"]))
    print("Saved new_loader_screen.png")

    time.sleep(4)

    # 1. Clear loader
    send_cmd("Runtime.evaluate", {
        "expression": "document.querySelector('.transition-w')?.remove(); document.querySelector('[data-start=\"hidden\"]')?.removeAttribute('data-start');"
    })
    time.sleep(1)

    # Capture 1: Initial state (default before hover)
    res1 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "reveal_1_default.png"), "wb") as f:
        f.write(base64.b64decode(res1["data"]))
    print("Saved reveal_1_default.png")

    # 2. Trigger mouseenter on .home-hero (smooth wave reveal of developer photo)
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            const hero = document.querySelector('.home-hero');
            if (hero) hero.dispatchEvent(new MouseEvent('mouseenter', { bubbles: true }));
        })()
        """
    })
    time.sleep(1.5)

    # Capture 2: Hovered (developer photo revealed)
    res2 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "reveal_2_hovered.png"), "wb") as f:
        f.write(base64.b64decode(res2["data"]))
    print("Saved reveal_2_hovered.png")

    # 3. Simulate mouse move to test fluid ripple
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            for (let x = 600; x <= 800; x += 20) {
                window.dispatchEvent(new MouseEvent('mousemove', { clientX: x, clientY: 450, bubbles: true }));
            }
        })()
        """
    })
    time.sleep(0.5)

    # Capture 3: Fluid ripple active
    res3 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "reveal_3_fluid_ripple.png"), "wb") as f:
        f.write(base64.b64decode(res3["data"]))
    print("Saved reveal_3_fluid_ripple.png")

    # 4. Trigger mouseleave on .home-hero (smoothly conceals back)
    send_cmd("Runtime.evaluate", {
        "expression": """
        (() => {
            const hero = document.querySelector('.home-hero');
            if (hero) hero.dispatchEvent(new MouseEvent('mouseleave', { bubbles: true }));
        })()
        """
    })
    time.sleep(1.5)

    # Capture 4: Mouse left (concealed back)
    res4 = send_cmd("Page.captureScreenshot", {"format": "png"})
    with open(os.path.join(out_dir, "reveal_4_concealed.png"), "wb") as f:
        f.write(base64.b64decode(res4["data"]))
    print("Saved reveal_4_concealed.png")

    ws.close()
finally:
    proc.terminate()
