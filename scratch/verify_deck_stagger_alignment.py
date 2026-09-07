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
    
    port = 9238
    profile_dir = os.path.abspath("scratch/edge_profile_deck_9238")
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

            # Query positions of elements
            pos = await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const deck = document.getElementById('projects-deck-section');
                    const otot = document.querySelector('[data-otot-section]') || document.querySelector('.is-otot-home');
                    return {
                        scrollHeight: document.body.scrollHeight,
                        deckTop: deck ? deck.offsetTop : null,
                        ototTop: otot ? otot.offsetTop : null
                    };
                })()
                """,
                "returnByValue": True
            })
            print("Page layout offsets:", pos.get("result", {}).get("value"), flush=True)

            # 1. Horizontal Track: Staggered Highlights 1 & 2 (Dark Background)
            print("1. Capturing Horizontal Track Highlights (1 & 2)...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    // Scroll to start of horizontal pinned track
                    window.scrollTo(0, 1600);
                    window.dispatchEvent(new Event('scroll'));
                })()
                """
            })
            await asyncio.sleep(1.5)
            res1 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\deck_1_track_start_stagger.png", "wb") as f:
                f.write(base64.b64decode(res1["data"]))
            print("Captured deck_1_track_start_stagger.png", flush=True)

            # 2. Horizontal Track: Staggered Highlights 3 & 4 (White Background with Dark Text)
            print("2. Capturing Horizontal Track Highlights (3 & 4 on White Background)...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    // Scroll to white background portion of horizontal track
                    window.scrollTo(0, 3100);
                    window.dispatchEvent(new Event('scroll'));
                })()
                """
            })
            await asyncio.sleep(1.5)
            res2 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\deck_2_track_white_contrast.png", "wb") as f:
                f.write(base64.b64decode(res2["data"]))
            print("Captured deck_2_track_white_contrast.png", flush=True)

            # 3. 3D Fanned Deck: Transparent Background with Contour Lines
            print("3. Capturing 3D Fanned Deck...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const deck = document.getElementById('projects-deck-section');
                    if (deck) {
                        deck.scrollIntoView({ block: 'start' });
                        window.scrollBy(0, -60);
                    }
                })()
                """
            })
            await asyncio.sleep(1.5)
            res3 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\deck_3_fanned_transparent.png", "wb") as f:
                f.write(base64.b64decode(res3["data"]))
            print("Captured deck_3_fanned_transparent.png", flush=True)

            # 4. 3D Fanned Deck: Card 2 Hover Lifted
            print("4. Capturing Deck Card 2 Hover...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const card2 = document.querySelector('.deck-card.card-2');
                    if (card2) {
                        card2.style.transform = 'translateX(-6.5rem) translateY(-3.2rem) rotate(0deg)';
                        card2.style.zIndex = '30';
                        card2.style.borderColor = 'var(--color--lime)';
                        card2.style.boxShadow = '0 35px 75px rgba(0,0,0,0.9), 0 0 35px rgba(210,255,0,0.45)';
                    }
                })()
                """
            })
            await asyncio.sleep(1)
            res4 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\deck_4_card_hover.png", "wb") as f:
                f.write(base64.b64decode(res4["data"]))
            print("Captured deck_4_card_hover.png", flush=True)

            # 5. Section 4 Contact Links Alignment (LET'S CONNECT with Email Pill)
            print("5. Capturing Section 4 Contact with Aligned Email Pill...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const otot = document.querySelector('[data-otot-section]') || document.querySelector('.is-otot-home');
                    if (otot) {
                        otot.scrollIntoView({ block: 'start' });
                    }
                })()
                """
            })
            await asyncio.sleep(1.5)
            res5 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\deck_5_contact_pill_aligned.png", "wb") as f:
                f.write(base64.b64decode(res5["data"]))
            print("Captured deck_5_contact_pill_aligned.png", flush=True)

    finally:
        proc.terminate()
        proc.wait()
        print("All verifications complete!", flush=True)

asyncio.run(run_verification())
