import subprocess, time, json, urllib.request, base64, websocket

proc = subprocess.Popen([
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    '--headless=new',
    '--remote-debugging-port=9226',
    '--remote-allow-origins=*',
    r'--user-data-dir=C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile',
    '--window-size=1440,900',
    'http://localhost:8080/index.html'
])
time.sleep(3)
try:
    tabs = json.loads(urllib.request.urlopen('http://localhost:9226/json').read())
    ws_url = tabs[0]['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url, timeout=10)
    
    msg_id = 1
    def cmd(method, params=None):
        global msg_id
        msg_id += 1
        curr = msg_id
        ws.send(json.dumps({'id': curr, 'method': method, 'params': params or {}}))
        while True:
            resp = json.loads(ws.recv())
            if resp.get('id') == curr:
                return resp.get('result', {})

    cmd('Runtime.enable')
    cmd('Page.enable')
    time.sleep(3)
    cmd('Runtime.evaluate', {'expression': 'document.querySelector(".transition-w")?.remove();'})
    cmd('Runtime.evaluate', {'expression': 'window.scrollTo(0, 9000);'})
    time.sleep(2)
    res = cmd('Page.captureScreenshot', {'format': 'png'})
    with open(r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\test_contact_bottom.png', 'wb') as f:
        f.write(base64.b64decode(res['data']))
    ws.close()
finally:
    proc.terminate()
