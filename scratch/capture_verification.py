import asyncio
import json
import base64
import subprocess
import time
import os
import urllib.request
import websockets

async def capture():
    # Find Edge path
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    if not os.path.exists(edge_path):
        edge_path = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    
    port = 9223
    proc = subprocess.Popen([
        edge_path,
        "--headless=new",
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        "--window-size=1440,900",
        "--user-data-dir=" + os.path.abspath("scratch/edge_profile_test")
    ])
    
    await asyncio.sleep(2)
    try:
        # Get websocket debugger URL
        req = urllib.request.urlopen(f"http://127.0.0.1:{port}/json")
        pages = json.loads(req.read().decode())
        ws_url = pages[0]["webSocketDebuggerUrl"]
        
        async with websockets.connect(ws_url) as ws:
            msg_id = 1
            async def send(method, params=None):
                nonlocal msg_id
                msg_id += 1
                payload = {"id": msg_id, "method": method, "params": params or {}}
                await ws.send(json.dumps(payload))
                while True:
                    resp = json.loads(await ws.recv())
                    if resp.get("id") == msg_id:
                        return resp.get("result", {})
            
            await send("Page.enable")
            await send("Page.navigate", {"url": "http://localhost:8080/index.html"})
            print("Navigating...")
            await asyncio.sleep(4)
            
            # Dismiss transition if present
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const trans = document.querySelector('.transition-w');
                    if (trans) trans.remove();
                })()
                """
            })
            await asyncio.sleep(1)
            
            # 1. Capture Hero (default Raghav head)
            res = await send("Page.captureScreenshot")
            with open("scratch/preview_hero_default.png", "wb") as f:
                f.write(base64.b64decode(res["data"]))
            print("Captured scratch/preview_hero_default.png")
            
            # 2. Simulate mouse move / hover over hero to trigger golden helmet
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const hero = document.querySelector('.home-hero') || document.querySelector('[data-gl-helmet="hover"]');
                    if (hero) {
                        hero.dispatchEvent(new MouseEvent('mouseenter', { bubbles: false }));
                    }
                })()
                """
            })
            await asyncio.sleep(2)
            
            res = await send("Page.captureScreenshot")
            with open("scratch/preview_hero_hover.png", "wb") as f:
                f.write(base64.b64decode(res["data"]))
            print("Captured scratch/preview_hero_hover.png")
            
            # 3. Scroll to project cards section
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const track = document.querySelector('.s.is-horizontal-track');
                    if (track) {
                        track.scrollIntoView();
                    } else {
                        window.scrollTo(0, 1500);
                    }
                })()
                """
            })
            await asyncio.sleep(2)
            
            res = await send("Page.captureScreenshot")
            with open("scratch/preview_projects.png", "wb") as f:
                f.write(base64.b64decode(res["data"]))
            print("Captured scratch/preview_projects.png")

            # 4. Scroll to contact / OTOT section to verify images removed
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const contact = document.querySelector('[data-otot-section]') || document.querySelector('.is-home-otot');
                    if (contact) {
                        contact.scrollIntoView();
                    } else {
                        window.scrollTo(0, 4000);
                    }
                })()
                """
            })
            await asyncio.sleep(2)
            
            res = await send("Page.captureScreenshot")
            with open("scratch/preview_contact.png", "wb") as f:
                f.write(base64.b64decode(res["data"]))
            print("Captured scratch/preview_contact.png")

    finally:
        proc.terminate()
        proc.wait()

asyncio.run(capture())
