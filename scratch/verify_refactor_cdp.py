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
    
    port = 9226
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

            # 1. Capture Vertical Transition Header & View Switcher
            print("Capturing vertical header...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const toggle = document.querySelector('.projects-view-toggle');
                    if (toggle) toggle.scrollIntoView({ block: 'center' });
                })()
                """
            })
            await asyncio.sleep(1)
            res1 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\refactor_1_vertical_header.png", "wb") as f:
                f.write(base64.b64decode(res1["data"]))
            print("Captured refactor_1_vertical_header.png", flush=True)

            # 2. Scroll into horizontal track and show Bizence Hackathon speech bubble tooltip
            print("Capturing speech bubble tooltip on horizontal item...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const item = document.querySelector('.horizontal-item-w.is-home-1');
                    if (item) {
                        item.scrollIntoView({ block: 'center', inline: 'center' });
                        const tooltip = item.querySelector('.project-bubble-tooltip');
                        if (tooltip) {
                            tooltip.style.opacity = '1';
                            tooltip.style.transform = 'translateX(-50%) translateY(0)';
                            tooltip.style.pointerEvents = 'auto';
                        }
                    }
                })()
                """
            })
            await asyncio.sleep(1)
            res2 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\refactor_2_speech_bubble_hover.png", "wb") as f:
                f.write(base64.b64decode(res2["data"]))
            print("Captured refactor_2_speech_bubble_hover.png", flush=True)

            # 3. Switch to 3D Cards Deck
            print("Capturing 3D cards deck...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const btnDeck = document.getElementById('btn-view-deck');
                    if (btnDeck) btnDeck.click();
                    const deckSection = document.getElementById('projects-deck-section');
                    if (deckSection) deckSection.scrollIntoView({ block: 'center' });
                    
                    const cards = document.querySelectorAll('.deck-card');
                    if (cards.length > 2) {
                        cards[2].style.transform = 'translateY(-40px) scale(1.08) rotate(0deg)';
                        cards[2].style.zIndex = '50';
                        cards[2].style.borderColor = '#d2ff00';
                        cards[2].style.boxShadow = '0 30px 60px rgba(0,0,0,0.95), 0 0 35px rgba(210,255,0,0.35)';
                    }
                })()
                """
            })
            await asyncio.sleep(1.5)
            res3 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\refactor_3_cards_deck_view.png", "wb") as f:
                f.write(base64.b64decode(res3["data"]))
            print("Captured refactor_3_cards_deck_view.png", flush=True)

            # 4. Scroll to Bottom Contact Section
            print("Capturing contact section...", flush=True)
            await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const otot = document.querySelector('[data-otot-section]') || document.querySelector('.is-otot-home');
                    if (otot) otot.scrollIntoView({ block: 'center' });
                })()
                """
            })
            await asyncio.sleep(1)
            res4 = await send("Page.captureScreenshot")
            with open(r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\refactor_4_bottom_contact_no_arrows.png", "wb") as f:
                f.write(base64.b64decode(res4["data"]))
            print("Captured refactor_4_bottom_contact_no_arrows.png", flush=True)

            # Check if any arrow canvas exists in bottom section
            eval_arrows = await send("Runtime.evaluate", {
                "expression": """
                (() => {
                    const otot = document.querySelector('[data-otot-section]');
                    if (!otot) return { found: false, count: 0 };
                    const arrows = otot.querySelectorAll('canvas[data-rive-artboard="arrow"]');
                    return { found: arrows.length > 0, count: arrows.length };
                })()
                """
            })
            print(f"Arrow check in otot section: {json.dumps(eval_arrows)}", flush=True)

    finally:
        proc.terminate()
        proc.wait()
        print("Done!", flush=True)

asyncio.run(run_verification())
