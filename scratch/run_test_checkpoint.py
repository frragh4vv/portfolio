# -*- coding: utf-8 -*-
import subprocess
import time
import json
import urllib.request
import websocket
import base64
import os

EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
USER_DATA_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile"
ARTIFACTS_DIR = r"C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e"

edge_proc = subprocess.Popen([
    EDGE_EXE,
    "--remote-debugging-port=9270",
    "--remote-allow-origins=*",
    f"--user-data-dir={USER_DATA_DIR}",
    "--no-first-run",
    "--no-default-browser-check",
    "--window-size=1440,900",
    "http://127.0.0.1:8000/test_checkpoint.html"
])

time.sleep(3)

tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9270/json").read())
target_tab = None
for tab in tabs:
    if "index.html" in tab.get("url", ""):
        target_tab = tab
        break

if not target_tab:
    target_tab = tabs[0]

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
        res = json.loads(ws.recv())
        if res.get("id") == msg_id:
            return res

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

# 1. Dismiss loader
eval_js("""
(() => {
  const trans = document.querySelector('.transition-w');
  if (trans) { trans.classList.add('is-hidden'); setTimeout(() => trans.remove(), 200); }
})()
""")
time.sleep(2)

# Check console errors
errors = eval_js("window._testErrors || []")
print("Console errors:", errors)

# Capture 1: Hero View (Centered RAGHAV & Kinetic Rotator)
capture("overhaul_1_hero.png")

# Capture 2: Rotate words check
time.sleep(2.5)
current_word = eval_js("document.querySelector('#hero-role-rotator .hero-role-word.is-active')?.textContent")
print("Active rotating role:", current_word)
capture("overhaul_2_hero_rotated.png")

# Capture 3: Hover on WebGL Portrait to check formal suit blend
eval_js("""
(() => {
  const evt = new MouseEvent('mousemove', {
    clientX: window.innerWidth / 2,
    clientY: window.innerHeight / 2,
    bubbles: true
  });
  window.dispatchEvent(evt);
})()
""")
time.sleep(1.5)
capture("overhaul_3_portrait_hover.png")

# Capture 4: Scrolled State (Brand morphed to navbar)
eval_js("window.scrollTo(0, 500); window.dispatchEvent(new Event('scroll'));")
time.sleep(1.2)
capture("overhaul_4_scrolled_nav.png")

# Capture 5: Horizontal Track with Featured Projects
eval_js("""
(() => {
  const track = document.querySelector('.is-horizontal-track');
  if (track) { track.scrollIntoView(); }
})()
""")
time.sleep(1.5)
capture("overhaul_5_projects_track.png")

# Capture 6: Project Card Hover Popup
eval_js("""
(() => {
  const card = document.querySelector('.horizontal-item-w.is-home-1');
  if (card) {
    card.classList.add('is-test-hover');
    const modal = card.querySelector('.project-hover-modal');
    if (modal) {
      modal.style.opacity = '1';
      modal.style.transform = 'translateY(0)';
      modal.style.pointerEvents = 'auto';
    }
  }
})()
""")
time.sleep(1)
capture("overhaul_6_project_hover_popup.png")

ws.close()
edge_proc.terminate()
print("Verification finished.")
