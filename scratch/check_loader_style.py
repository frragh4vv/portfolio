import subprocess, time, json, urllib.request, websocket

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
user_data_dir = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile'
proc = subprocess.Popen([
    edge_path, '--headless=new', '--remote-debugging-port=9232', '--remote-allow-origins=*',
    f'--user-data-dir={user_data_dir}', 'http://localhost:8080/index.html'
])
time.sleep(2)
try:
    tabs = json.loads(urllib.request.urlopen('http://localhost:9232/json').read())
    ws = websocket.create_connection(tabs[0]['webSocketDebuggerUrl'])
    ws.send(json.dumps({
        'id': 1,
        'method': 'Runtime.evaluate',
        'params': {
            'expression': '''
            (() => {
                const el = document.querySelector(".transition-w");
                if (!el) return "no el";
                const cs = window.getComputedStyle(el);
                return JSON.stringify({
                    bg: cs.backgroundColor,
                    display: cs.display,
                    position: cs.position,
                    zIndex: cs.zIndex,
                    w: cs.width,
                    h: cs.height,
                    opacity: cs.opacity,
                    visibility: cs.visibility
                });
            })()
            '''
        }
    }))
    resp = json.loads(ws.recv())
    print('Computed style:', resp)
    ws.close()
finally:
    proc.terminate()
