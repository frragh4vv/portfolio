# -*- coding: utf-8 -*-
import asyncio
import json
import base64
import subprocess
import os
import urllib.request
import websockets

async def test_scroll():
    edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    if not os.path.exists(edge_path):
        edge_path = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    
    port = 9250
    profile_dir = os.path.abspath("scratch/edge_profile_test_scroll")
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
                    break
            except Exception:
                pass
        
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
            await send("Page.navigate", {"url": "http://localhost:8000/index.html"})
            await asyncio.sleep(3)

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

            # Scroll progressively through the page to allow ScrollTrigger and WebGL canvas to transition
            await send("Runtime.evaluate", {
                "expression": """
                (async () => {
                    const totalHeight = document.body.scrollHeight;
                    // Step scroll through horizontal track to trigger color change
                    for (let y = 0; y <= totalHeight; y += 400) {
                        window.scrollTo(0, y);
                        window.dispatchEvent(new Event('scroll'));
                        if (window.ScrollTrigger) window.ScrollTrigger.update();
                        await new Promise(r => setTimeout(r, 60));
                    }
                })()
                """,
                "awaitPromise": True
            })
            await asyncio.sleep(1.5)

            # Capture Deck Section
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const deck = document.getElementById('projects-deck-section');
                    if (deck) deck.scrollIntoView({ block: 'center' });
                    window.dispatchEvent(new Event('scroll'));
                    if (window.ScrollTrigger) window.ScrollTrigger.update();
                })()
                """
            })
            await asyncio.sleep(1.5)
            res_deck = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\verified_deck_white_canvas.png", "wb") as f:
                f.write(base64.b64decode(res_deck["data"]))
            print("Captured verified_deck_white_canvas.png")

            # Capture Contact Section
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const otot = document.querySelector('[data-otot-section]') || document.querySelector('.is-otot-home');
                    if (otot) otot.scrollIntoView({ block: 'center' });
                    window.dispatchEvent(new Event('scroll'));
                    if (window.ScrollTrigger) window.ScrollTrigger.update();
                })()
                """
            })
            await asyncio.sleep(1.5)
            res_contact = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\verified_contact_alignment.png", "wb") as f:
                f.write(base64.b64decode(res_contact["data"]))
            print("Captured verified_contact_alignment.png")

    finally:
        proc.terminate()
        proc.wait()

asyncio.run(test_scroll())
