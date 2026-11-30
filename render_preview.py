"""Render halaman HTML audit ke PNG via Chrome CDP untuk verifikasi visual."""
from pathlib import Path
import base64,json,subprocess,time,uuid,urllib.request
from websockets.sync.client import connect
HTML=Path(r'D:\forex project 2\FREE_EA_TEST\AUDIT_LENGKAP.html')
OUT=Path(r'D:\forex project 2\FREE_EA_TEST\AUDIT_PREVIEW.png')
CHROME=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
port=9334
profile=Path(r'C:\Users\WINDOWS 11\AppData\Local\hermes\cache\scratch')/('chrome_shot_'+uuid.uuid4().hex[:8])
p=subprocess.Popen([CHROME,'--headless=new','--disable-gpu','--no-first-run',
  f'--remote-debugging-port={port}',f'--user-data-dir={str(profile)}','about:blank'],
  stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def send(ws,m,**kw):
    send.n=getattr(send,'n',0)+1; i=send.n
    ws.send(json.dumps({'id':i,'method':m,'params':kw}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==i: return r
try:
    tabs=None
    for _ in range(60):
        try: tabs=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json',timeout=1));break
        except Exception: time.sleep(.2)
    with connect(tabs[0]['webSocketDebuggerUrl'],max_size=20_000_000) as ws:
        send(ws,'Page.enable'); send(ws,'Page.navigate',url=HTML.as_uri()); time.sleep(2)
        r=send(ws,'Page.captureScreenshot',format='png',captureBeyondViewport=False)
        OUT.write_bytes(base64.b64decode(r['result']['data']))
finally: p.terminate()
print('PNG',OUT.stat().st_size)
