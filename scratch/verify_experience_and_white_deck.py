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

            # 1. Hero at scrollY = 0
            print("1. Capturing Hero at scrollY = 0...", flush=True)
            res1 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_1_hero_center.png", "wb") as f:
                f.write(base64.b64decode(res1["data"]))
            print("Captured exp_1_hero_center.png", flush=True)

            # 2. Hero slowly morphing at scrollY = 320
            print("2. Capturing slower Hero morph at scrollY = 320...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    window.scrollTo(0, 320);
                    window.dispatchEvent(new Event('scroll'));
                })()
                """
            })
            await asyncio.sleep(1)
            res2 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_2_hero_slow_morph.png", "wb") as f:
                f.write(base64.b64decode(res2["data"]))
            print("Captured exp_2_hero_slow_morph.png", flush=True)

            # 3. Hero docked at top-left at scrollY = 700 (single element, zero handoff)
            print("3. Capturing Hero docked at scrollY = 700...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    window.scrollTo(0, 700);
                    window.dispatchEvent(new Event('scroll'));
                })()
                """
            })
            await asyncio.sleep(1)
            res3 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_3_hero_docked.png", "wb") as f:
                f.write(base64.b64decode(res3["data"]))
            print("Captured exp_3_hero_docked.png", flush=True)

            # 4. Horizontal Track: MY HIGHLIGHTS + Competition & MitKat Internship with adjacent text
            print("4. Capturing Horizontal Track Highlights (1 & 2)...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const vTitle = document.querySelector('.horizontal-vertical-header-col');
                    if (vTitle) {
                        vTitle.scrollIntoView({ block: 'center', inline: 'center' });
                    }
                })()
                """
            })
            await asyncio.sleep(1.5)
            res4 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_4_highlights_track_start.png", "wb") as f:
                f.write(base64.b64decode(res4["data"]))
            print("Captured exp_4_highlights_track_start.png", flush=True)

            # 5. Horizontal Track: Hands In Tech & Freelancing with adjacent text
            print("5. Capturing Horizontal Track Highlights (3 & 4)...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const cols = document.querySelectorAll('.highlight-experience-col');
                    if (cols.length >= 3) {
                        cols[2].scrollIntoView({ block: 'center', inline: 'center' });
                    }
                })()
                """
            })
            await asyncio.sleep(1.5)
            res5 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_5_highlights_track_end.png", "wb") as f:
                f.write(base64.b64decode(res5["data"]))
            print("Captured exp_5_highlights_track_end.png", flush=True)

            # 6. Showcase Systems Section on Off-White Background
            print("6. Capturing Showcase Systems on Off-White Background...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const deck = document.getElementById('projects-deck-section');
                    if (deck) deck.scrollIntoView({ block: 'center' });
                })()
                """
            })
            await asyncio.sleep(1.5)
            res6 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_6_white_systems_showcase.png", "wb") as f:
                f.write(base64.b64decode(res6["data"]))
            print("Captured exp_6_white_systems_showcase.png", flush=True)

            # 7. Section 4 Contact Links (2 under LET'S CONNECT and 2 under GET IN TOUCH)
            print("7. Capturing Section 4 Contact Links...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const otot = document.querySelector('[data-otot-section]') || document.querySelector('.is-otot-home');
                    if (otot) otot.scrollIntoView({ block: 'center' });
                })()
                """
            })
            await asyncio.sleep(1)
            res7 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\exp_7_contact_four_links.png", "wb") as f:
                f.write(base64.b64decode(res7["data"]))
            print("Captured exp_7_contact_four_links.png", flush=True)

    finally:
        proc.terminate()
        proc.wait()
        print("All verifications complete!", flush=True)

asyncio.run(run_verification())
