# Rigenera offline.json dopo aver cambiato i dati: python3 make-offline.py
import os,json,hashlib
L=[]
for r,d,fs in os.walk('.'):
  if '.git' in r:continue
  for f in fs:
    p=os.path.join(r,f)[2:];top=p.split('/')[0]
    if p in('sw.js','offline.json','robots.txt','.nojekyll','manifest.webmanifest','make-offline.py'):continue
    if '/' not in p and p.endswith(('.png','.jpg','.html')) and p not in('quota.png','icon-192.png','icon-512.png','apple-touch-icon.png','favicon.png'):continue
    if top in('carta','notte'):
      if p.endswith('index.html'):continue
    elif '/' in p and top not in('sen','vc','lib','dem'):continue
    L.append(p)
L=sorted(L)+['carta/','notte/'];h=hashlib.md5()
for p in L:
  if not p.endswith('/'):h.update(p.encode());h.update(open(p,'rb').read())
H={p:(hashlib.md5(open(p,'rb').read()).hexdigest()[:8] if not p.endswith('/') else 'p') for p in L}
json.dump({'v':h.hexdigest()[:10],'b':sum(os.path.getsize(p) for p in L if not p.endswith('/')),'f':L,'h':H},open('offline.json','w'))
