# -*- coding: utf-8 -*-
import asyncio
import json
import base64
import subprocess
import os
import urllib.request
import websockets

async def capture():
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    if not os.path.exists(edge_path):
        edge_path = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    
    port = 9245
    profile_dir = os.path.abspath("scratch/edge_profile_clean_9245")
    proc = subprocess.Popen([
        edge_path,
        "--headless=new",
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        "--window-size=1440,900",
        f"--user-data-dir={profile_dir}"
    ])
    
    out_dir = r"C:\Users\Hp\.gemini\antigravity-ide\brain\a4f50d11-13d6-4029-aa61-ae5183d0fcc6"
    os.makedirs(out_dir, exist_ok=True)
    
    try:
        ws_url = None
        for attempt in range(12):
            try:
                await asyncio.sleep(1)
                req = urllib.request.urlopen(f"http://127.0.0.1:{port}/json")
                pages = json.loads(req.read().decode())
                if pages and "webSocketDebuggerUrl" in pages[0]:
                    ws_url = pages[0]["webSocketDebuggerUrl"]
                    print(f"Connected to Edge: {ws_url}", flush=True)
                    break
            except Exception as e:
                print(f"Waiting for Edge... ({attempt+1}/12)", flush=True)
        
        if not ws_url:
            raise RuntimeError("Could not connect to Edge")

        async with websockets.connect(ws_url, max_size=50*1024*1024) as ws:
            msg_id = 1
            async def send(method, params=None):
                nonlocal msg_id
                msg_id += 1
                curr_id = msg_id
                payload = {"id": curr_id, "method": method, "params": params or {}}
                await ws.send(json.dumps(payload))
                while True:
                    raw = await ws.recv()
                    resp = json.loads(raw)
                    if resp.get("id") == curr_id:
                        return resp.get("result", {})

            await send("Page.enable")
            await send("Page.navigate", {"url": "http://localhost:8085/index.html"})
            print("Navigating to http://localhost:8085...", flush=True)

            # Wait for document readyState
            for _ in range(15):
                await asyncio.sleep(1)
                res = await send("Runtime.evaluate", {
                    "expression": "document.readyState === 'complete'"
                })
                if res.get("result", {}).get("value") is True:
                    print("Page readyState complete!", flush=True)
                    break

            # Let animations/loader settle or dismiss loader
            await asyncio.sleep(3)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const trans = document.querySelector('.transition-w');
                    if (trans) trans.remove();
                    const loader = document.getElementById('loading-indicator');
                    if (loader) loader.style.display = 'none';
                })()
                """
            })
            await asyncio.sleep(1)

            # Capture Hero
            res0 = await send("Page.captureScreenshot")
            hero_path = os.path.join(out_dir, "site_hero_preview.png")
            with open(hero_path, "wb") as f:
                f.write(base64.b64decode(res0["data"]))
            print(f"Hero screenshot saved to {hero_path}", flush=True)

            # Scroll down and capture projects section
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const deck = document.getElementById('projects-deck-section') || document.querySelector('.horizontal-track');
                    if (deck) {
                        deck.scrollIntoView({ block: 'center', behavior: 'instant' });
                    } else {
                        window.scrollBy(0, 800);
                    }
                })()
                """
            })
            await asyncio.sleep(2)
            res1 = await send("Page.captureScreenshot")
            section_path = os.path.join(out_dir, "site_projects_preview.png")
            with open(section_path, "wb") as f:
                f.write(base64.b64decode(res1["data"]))
            print(f"Projects section screenshot saved to {section_path}", flush=True)

    finally:
        proc.terminate()

if __name__ == "__main__":
    asyncio.run(capture())
