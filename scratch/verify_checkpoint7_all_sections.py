# -*- coding: utf-8 -*-
import subprocess
import time
import json
import urllib.request
import websocket
import base64
import os

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
USER_DATA_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile_checkpoint7_verify"
ARTIFACTS_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e"

edge_proc = subprocess.Popen([
    EDGE_EXE,
    "--remote-debugging-port=9290",
    "--remote-allow-origins=*",
    f"--user-data-dir={USER_DATA_DIR}",
    "--no-first-run",
    "--no-default-browser-check",
    "--window-size=1440,900",
    "http://127.0.0.1:8000/index.html"
])

time.sleep(2)

tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9290/json").read())
target_tab = tabs[0]
for tab in tabs:
    if "index.html" in tab.get("url", ""):
        target_tab = tab
        break

ws = websocket.create_connection(target_tab["webSocketDebuggerUrl"])
msg_id = 0

def send(method, params=None):
    global msg_id
    msg_id += 1
    req = {"id": msg_id, "method": method}
    if params:
        req["params"] = params
    ws.send(json.dumps(req))
    while True:
        raw = ws.recv()
        resp = json.loads(raw)
        if resp.get("id") == msg_id:
            return resp

def eval_js(expr):
    res = send("Runtime.evaluate", {"expression": expr, "returnByValue": True})
    return res.get("result", {}).get("result", {}).get("value")

def capture(filename):
    res = send("Page.captureScreenshot", {"format": "png"})
    data = base64.b64decode(res["result"]["data"])
    path = os.path.join(ARTIFACTS_DIR, filename)
    with open(path, "wb") as f:
        f.write(data)
    print(f"Captured: {path}")
    return path

send("Runtime.enable")
send("Page.enable")

time.sleep(2.5)

# Capture 1: Hero view (3D Portrait, WebGL Contours, Centered RAGHAV)
capture("cp7_1_hero.png")

# Capture 2: Rotate words check
time.sleep(2.5)
role = eval_js("document.querySelector('#hero-role-rotator .hero-role-word.is-active')?.textContent")
print("Active rotating role:", role)
capture("cp7_2_hero_rotating.png")

# Capture 3: Scrolled 500px - Single Element Brand Morph to navbar
eval_js("window.scrollTo(0, 500); window.dispatchEvent(new Event('scroll'));")
time.sleep(1.5)
capture("cp7_3_scrolled_morph.png")

# Capture 4: Horizontal Track Highlights 1 & 2 (Bizence & MitKat staggered)
eval_js("""
(() => {
  window.scrollTo(0, 1500);
  window.dispatchEvent(new Event('scroll'));
})()
""")
time.sleep(2)
capture("cp7_4_track_highlights_dark.png")

# Capture 5: Horizontal Track Highlights 3 & 4 (Hands In Tech & Freelance on White Track)
eval_js("""
(() => {
  window.scrollTo(0, 3100);
  window.dispatchEvent(new Event('scroll'));
})()
""")
time.sleep(2)
capture("cp7_5_track_highlights_white.png")

# Capture 6: 3D Fanned Cards Deck on Transparent Contour Canvas
eval_js("""
(() => {
  const deck = document.getElementById('projects-deck-section');
  if (deck) {
    deck.scrollIntoView({ block: 'start' });
    window.scrollBy(0, -50);
  }
})()
""")
time.sleep(2)
capture("cp7_6_fanned_deck_transparent.png")

# Capture 7: Deck Card 2 Hover Lifted
eval_js("""
(() => {
  const card2 = document.querySelector('.deck-card.card-2');
  if (card2) {
    card2.style.transform = 'translateX(-6.5rem) translateY(-2.8rem) rotate(0deg)';
    card2.style.zIndex = '30';
    card2.style.borderColor = 'var(--color--lime)';
    card2.style.boxShadow = '0 35px 75px rgba(0,0,0,0.9), 0 0 35px rgba(210,255,0,0.45)';
  }
})()
""")
time.sleep(1)
capture("cp7_7_deck_card_hover.png")

# Capture 8: Section 4 (Contact) with [ EMAIL ] pill aligned flush
eval_js("""
(() => {
  const s4 = document.querySelector('.s.is-otot-home') || document.querySelector('[data-otot-section]');
  if (s4) {
    s4.scrollIntoView({ block: 'start' });
  }
})()
""")
time.sleep(1.5)
capture("cp7_8_contact_alignment.png")

ws.close()
edge_proc.terminate()
print("All 8 Checkpoint 7 captures complete!")
