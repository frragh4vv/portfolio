# -*- coding: utf-8 -*-
import asyncio
import json
import base64
import subprocess
import os
import urllib.request
import websockets

async def run_verification():
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    if not os.path.exists(edge_path):
        edge_path = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    
    port = 9230
    profile_dir = os.path.abspath("scratch/edge_profile_test")
    proc = subprocess.Popen([
        edge_path,
        "--headless=new",
        f"--remote-debugging-port={port}",
        "--remote-allow-origins=*",
        "--window-size=1440,900",
        f"--user-data-dir={profile_dir}"
    ])
    
    try:
        ws_url = None
        for attempt in range(10):
            try:
                await asyncio.sleep(1)
                req = urllib.request.urlopen(f"http://127.0.0.1:{port}/json")
                pages = json.loads(req.read().decode())
                if pages and "webSocketDebuggerUrl" in pages[0]:
                    ws_url = pages[0]["webSocketDebuggerUrl"]
                    print(f"Connected to Edge CDP: {ws_url}", flush=True)
                    break
            except Exception as e:
                print(f"Waiting for Edge... ({attempt+1}/10)", flush=True)
        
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
            await send("Page.navigate", {"url": "http://localhost:8080/index.html"})
            print("Navigating to page...", flush=True)
            await asyncio.sleep(4)

            # Dismiss preloader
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

            # Scroll progressively to horizontal track white section
            for y in [1000, 2000, 2800, 3400]:
                await send("Runtime.evaluate", {
                    "expression": f"window.scrollTo(0, {y}); window.dispatchEvent(new Event('scroll'));"
                })
                await asyncio.sleep(0.5)

            await asyncio.sleep(1.5)
            res = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\track_white_contrast_verified.png", "wb") as f:
                f.write(base64.b64decode(res["data"]))
            print("Captured track_white_contrast_verified.png", flush=True)

    finally:
        proc.terminate()
        proc.wait()
        print("Done!", flush=True)

asyncio.run(run_verification())
