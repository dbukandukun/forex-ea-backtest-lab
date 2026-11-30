"""Build AUDIT_LENGKAP.html + AUDIT_LENGKAP.pdf via Chrome CDP (no pandoc)."""
from pathlib import Path
import base64, io, json, re, subprocess, time, uuid, urllib.request
import markdown
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from websockets.sync.client import connect

BASE=Path(r'D:\forex project 2\FREE_EA_TEST')
SRC=BASE/'AUDIT_LENGKAP_2026-11-30.md'
HTML=BASE/'AUDIT_LENGKAP.html'
PDF=BASE/'AUDIT_LENGKAP.pdf'
RAW=BASE/'AUDIT_LENGKAP.raw.pdf'
CHROME=r'C:\Program Files\Google\Chrome\Application\chrome.exe'

raw=SRC.read_text(encoding='utf-8')
raw=re.sub(r'^(\s*)- \[ \] ',lambda m:m.group(1)+'- \u2610 ',raw,flags=re.M)
raw=re.sub(r'^(\s*)- \[x\] ',lambda m:m.group(1)+'- \u2611 ',raw,flags=re.M)
body=markdown.markdown(raw,extensions=['tables','fenced_code','attr_list','sane_lists','toc'])
# protect <pre> before autolinking URLs
stash=[]
body=re.sub(r'<pre>.*?</pre>',lambda m:stash.append(m.group(0)) or f'\x00P{len(stash)-1}\x00',body,flags=re.S)
body=re.sub(r'(?<!href=")(?<!">)(?<![=])\b(https?://[^\s<>"\']+?)(?=[\s<]|$)',
            lambda m:f'<a href="{m.group(1)}">{m.group(1)}</a>',body)
for i,b in enumerate(stash): body=body.replace(f'\x00P{i}\x00',b)

html=f'''<!doctype html><html lang="id"><head><meta charset="utf-8">
<title>Audit Lengkap EA Gold — 2026-11-30</title>
<style>
@page {{ size:A4; margin:16mm 14mm 18mm 14mm; }}
body {{ font-family:"Segoe UI",Arial,sans-serif; font-size:10pt; color:#1b1f24; line-height:1.45; }}
h1,h2,h3 {{ color:#123; page-break-after:avoid; }}
h1 {{ font-size:20pt; border-bottom:3px solid #2b6cb0; padding-bottom:6px; }}
h2 {{ font-size:14pt; border-bottom:1px solid #cbd5e0; margin-top:18px; }}
table {{ width:100%; border-collapse:collapse; font-size:8.2pt; margin:10px 0; }}
th,td {{ border:1px solid #b8c2cc; padding:4px 6px; text-align:left; }}
th {{ background:#edf2f7; font-weight:600; }}
tr {{ page-break-inside:avoid; }}
thead {{ display:table-header-group; }}
pre {{ background:#f5f7fa; border:1px solid #dde3ea; padding:8px; white-space:pre-wrap; overflow-wrap:anywhere; page-break-inside:avoid; }}
code {{ font-family:Consolas,monospace; }}
a {{ color:#2b6cb0; overflow-wrap:anywhere; }}
.pagebreak {{ page-break-before:always; }}
.linktable {{ table-layout:fixed; }}
.cards {{ display:flex; gap:10px; flex-wrap:wrap; margin:14px 0; }}
.card {{ flex:1 1 150px; border:1px solid #cbd5e0; border-radius:6px; padding:8px 10px; background:#f8fafc; }}
.card b {{ display:block; font-size:15pt; color:#2b6cb0; }}
</style></head><body>
<div class="cards">
<div class="card"><b>1,26</b>PF terbaik seimbang</div>
<div class="card"><b>17,0%</b>DD terendah (M3)</div>
<div class="card"><b>110,7</b>Trade/bln NYAO</div>
<div class="card"><b>0/29</b>Lolos target lama</div>
</div>
{body}
</body></html>'''
HTML.write_text(html,encoding='utf-8')
print('HTML',HTML.stat().st_size)

# Chrome CDP
port=9333
profile=Path(r'C:\Users\WINDOWS 11\AppData\Local\hermes\cache\scratch')/('chrome_pdf_'+uuid.uuid4().hex[:8])
args=[CHROME,'--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check',
      f'--remote-debugging-port={port}',f'--user-data-dir={str(profile)}','about:blank']
proc=subprocess.Popen(args,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    tabs=None
    for _ in range(80):
        try:
            tabs=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json',timeout=1)); break
        except Exception: time.sleep(0.25)
    if not tabs: raise RuntimeError('CDP not ready')
    ws_url=tabs[0]['webSocketDebuggerUrl']
    counter=[0]
    def send(ws,method,**params):
        counter[0]+=1; mid=counter[0]
        ws.send(json.dumps({'id':mid,'method':method,'params':params}))
        while True:
            msg=json.loads(ws.recv())
            if msg.get('id')==mid: return msg
    with connect(ws_url,max_size=20_000_000) as ws:
        send(ws,'Page.enable')
        send(ws,'Page.navigate',url=HTML.as_uri()); time.sleep(2.5)
        res=send(ws,'Page.printToPDF',printBackground=True,displayHeaderFooter=False,
                 paperWidth=8.27,paperHeight=11.69,marginTop=0.63,marginBottom=0.72,
                 marginLeft=0.55,marginRight=0.55,preferCSSPageSize=False,scale=1.0,
                 transferMode='ReturnAsBase64')
        data=base64.b64decode(res['result']['data'])
finally:
    proc.terminate()
RAW.write_bytes(data)
print('RAW PDF',RAW.stat().st_size)

# stamp footer
reader=PdfReader(RAW); n=len(reader.pages)
buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=A4)
W,H=A4
for i in range(n):
    c.setFont('Helvetica',8); c.setFillColorRGB(0.2,0.2,0.2)
    c.drawString(40,20,'AUDIT LENGKAP EA GOLD — 2026-11-30')
    c.drawRightString(W-40,20,f'Hal. {i+1} / {n}')
    c.showPage()
c.save(); stamp=PdfReader(buf)
w=PdfWriter(clone_from=str(RAW))
for i,pg in enumerate(w.pages): pg.merge_page(stamp.pages[i])
with PDF.open('wb') as f: w.write(f)
print('PDF',PDF.stat().st_size,'PAGES',n)

# verify
doc=PdfReader(PDF)
keys=['Ringkasan eksekutif','GoldScalper default','NYAO_DEFAULT','BAKOME','Opus','Verdict','Bug harness']
text='\n'.join(p.extract_text() for p in doc.pages)
missing=[k for k in keys if k not in text]
print('MISSING KEYS',missing)
bad=[]
for i,pg in enumerate(doc.pages,1):
    t=pg.extract_text()
    ok=t.count(f'Hal. {i} / {n}')==1 and not re.search(r'\b\d+ / \d+\b',t.replace(f'Hal. {i} / {n}',''))
    if not ok: bad.append((i,t[-200:]))
print('BAD FOOTERS',bad[:5],'COUNT',len(bad))
