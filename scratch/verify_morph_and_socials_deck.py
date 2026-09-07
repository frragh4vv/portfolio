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
    
    port = 9229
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

            # 1. Capture Hero at scrollY = 0
            print("1. Capturing Hero at scrollY = 0...", flush=True)
            res1 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\morph_1_hero_center.png", "wb") as f:
                f.write(base64.b64decode(res1["data"]))
            print("Captured morph_1_hero_center.png", flush=True)

            # 2. Capture Hero Morph in transit at scrollY = 200
            print("2. Capturing Hero morphing in transit at scrollY = 200...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    window.scrollTo(0, 200);
                    window.dispatchEvent(new Event('scroll'));
                })()
                """
            })
            await asyncio.sleep(1)
            res2 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\morph_2_hero_moving.png", "wb") as f:
                f.write(base64.b64decode(res2["data"]))
            print("Captured morph_2_hero_moving.png", flush=True)

            # 3. Capture Hero Title Docked at scrollY = 450
            print("3. Capturing Hero Title docked into navbar at scrollY = 450...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    window.scrollTo(0, 450);
                    window.dispatchEvent(new Event('scroll'));
                })()
                """
            })
            await asyncio.sleep(1)
            res3 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\morph_3_hero_docked_nav.png", "wb") as f:
                f.write(base64.b64decode(res3["data"]))
            print("Captured morph_3_hero_docked_nav.png", flush=True)

            # 4. Capture Horizontal Track Vertical Title & Leftmost Items (where red line was drawn)
            print("4. Capturing Vertical Title in Horizontal Track...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const track = document.querySelector('.horizontal-track');
                    const vTitle = document.querySelector('.horizontal-vertical-header-col');
                    if (vTitle) {
                        vTitle.scrollIntoView({ block: 'center', inline: 'center' });
                    } else if (track) {
                        track.scrollIntoView({ block: 'center' });
                    }
                })()
                """
            })
            await asyncio.sleep(1.5)
            res4 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\morph_4_vertical_sidebar_track.png", "wb") as f:
                f.write(base64.b64decode(res4["data"]))
            print("Captured morph_4_vertical_sidebar_track.png", flush=True)

            # 5. Capture Showcase Deck (Authentic Lando Socials Aesthetic)
            print("5. Capturing Showcase Deck...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const deck = document.getElementById('projects-deck-section');
                    if (deck) {
                        deck.scrollIntoView({ block: 'center' });
                    }
                    // Hover Card 2 (B2B RL Lead Engine)
                    const card2 = document.querySelector('.system-deck-card.is-card-2');
                    if (card2) {
                        card2.style.transform = 'translateY(-38px) scale(1.07) rotate(0deg)';
                        card2.style.zIndex = '50';
                        card2.style.borderColor = '#d2ff00';
                        card2.style.boxShadow = '0 35px 70px rgba(0,0,0,0.95), 0 0 35px rgba(210,255,0,0.35)';
                    }
                })()
                """
            })
            res5 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\morph_5_socials_deck_aesthetic.png", "wb") as f:
                f.write(base64.b64decode(res5["data"]))
            print("Captured morph_5_socials_deck_aesthetic.png", flush=True)

            # 6. Capture Section 4 (Contact / Let's Connect)
            print("6. Capturing Contact Section 4...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const otot = document.querySelector('[data-otot-section]') || document.querySelector('.is-otot-home');
                    if (otot) otot.scrollIntoView({ block: 'center' });
                })()
                """
            })
            await asyncio.sleep(1)
            res6 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\morph_6_contact_section.png", "wb") as f:
                f.write(base64.b64decode(res6["data"]))
            print("Captured morph_6_contact_section.png", flush=True)

    finally:
        proc.terminate()
        proc.wait()
        print("Verification complete!", flush=True)

asyncio.run(run_verification())
