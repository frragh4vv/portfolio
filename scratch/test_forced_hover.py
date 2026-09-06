import subprocess, time, json, urllib.request, base64, websocket, os

edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
user_data_dir = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e\scratch\edge_profile'
out_dir = r'C:\Users\Hp\.gemini\antigravity-ide\brain\f228c3e4-7dd9-4722-8e77-c28870242a9e'

proc = subprocess.Popen([
    edge_path,
    '--headless=new',
    '--remote-debugging-port=9230',
    '--remote-allow-origins=*',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-fre',
    f'--user-data-dir={user_data_dir}',
    '--window-size=1440,900',
    'http://localhost:8080/index.html'
])

time.sleep(3)

try:
    tabs = json.loads(urllib.request.urlopen('http://localhost:9230/json').read())
    ws = websocket.create_connection(tabs[0]['webSocketDebuggerUrl'], timeout=15)
    
    msg_id = 1
    def send(method, params=None):
        global msg_id
        msg_id += 1
        curr = msg_id
        ws.send(json.dumps({'id': curr, 'method': method, 'params': params or {}}))
        while True:
            resp = json.loads(ws.recv())
            if resp.get('id') == curr:
                return resp.get('result', {})

    send('Runtime.enable')
    send('Page.enable')
    time.sleep(4)
    send('Runtime.evaluate', {'expression': 'document.querySelector(".transition-w")?.remove();'})

    # 1. Force uHelmetHover = 0.0 (Unhovered / hidden state)
    send('Runtime.evaluate', {
        'expression': '''
        (() => {
            const headScene = window.landoGL.world.scenes.find(s => s.id === "head");
            if (headScene) headScene.renderPlane.mesh.material.uniforms.uHelmetHover.value = 0.0;
        })()
        '''
    })
    time.sleep(1)
    res0 = send('Page.captureScreenshot', {'format': 'png'})
    with open(os.path.join(out_dir, "test_forced_uHelmetHover_0.png"), "wb") as f:
        f.write(base64.b64decode(res0['data']))
    print("Saved test_forced_uHelmetHover_0.png")

    # 2. Force uHelmetHover = 1.0 (Hovered / revealed state)
    send('Runtime.evaluate', {
        'expression': '''
        (() => {
            const headScene = window.landoGL.world.scenes.find(s => s.id === "head");
            if (headScene) headScene.renderPlane.mesh.material.uniforms.uHelmetHover.value = 1.0;
        })()
        '''
    })
    time.sleep(1)
    res1 = send('Page.captureScreenshot', {'format': 'png'})
    with open(os.path.join(out_dir, "test_forced_uHelmetHover_1.png"), "wb") as f:
        f.write(base64.b64decode(res1['data']))
    print("Saved test_forced_uHelmetHover_1.png")

    ws.close()
finally:
    proc.terminate()
