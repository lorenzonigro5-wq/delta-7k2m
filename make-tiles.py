# Taglia le immagini grandi della mappa in riquadri da 512 px, cosi' il telefono tiene in memoria solo quelli visibili.
# Da rilanciare dopo aver cambiato rilievo.jpg, curve100.png, curve500.png, gruppi.png, pianura.png o hs/: python3 make-tiles.py && python3 make-offline.py
import os,shutil
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
X0,Y0=1082,718  # angolo delle immagini intere, in riquadri da 256 a zoom 11
YH=717          # hs/ comincia un riquadro piu' a nord
BG={'carta':(200,214,216),'notte':(7,9,11)}
def salva(im,p,jpg):
  os.makedirs(os.path.dirname(p),exist_ok=True)
  if jpg:im.convert('RGB').save(p,quality=88,optimize=True)
  elif im.getchannel('A').getextrema()[1]:im.save(p,optimize=True)
def generale(a):
  m,src,out,jpg,livelli=a;im=Image.open(f'{m}/{src}');im=im.convert('RGB' if jpg else 'RGBa')
  for z in livelli:  # a zoom z un riquadro da 256 punti e' un'immagine da 512
    s=2**(z-9)*2816/im.width;w,h=round(im.width*s),round(im.height*s);l=im if s==1 else im.resize((w,h),Image.LANCZOS)
    ox,oy=round(X0*256/2**(11-z)*2),round(Y0*256/2**(11-z)*2)
    for ty in range(oy//512,(oy+h-1)//512+1):
      for tx in range(ox//512,(ox+w-1)//512+1):
        t=Image.new(l.mode,(512,512),BG[m] if jpg else 0);t.paste(l,(ox-tx*512,oy-ty*512))
        salva(t if jpg else t.convert('RGBA'),f'{m}/t/{out}/{z}_{tx}_{ty}.{"jpg" if jpg else "png"}',jpg)
def dettaglio(m):
  # blocchi da 2048 px: a zoom 12 ogni riquadro da 512 punti e' un'immagine da 512
  big=Image.new('RGB',(6*2048,5*2048),BG[m])
  for f in os.listdir(f'{m}/hs'):
    x,y=map(int,f[:-4].split('_'));big.paste(Image.open(f'{m}/hs/{f}').convert('RGB'),(x*2048,y*2048))
  ox,oy=X0*512,YH*512;W,H=22*512,19*512
  for ty in range(oy//512,(oy+H)//512):
    for tx in range(ox//512,(ox+W)//512):
      t=Image.new('RGB',(512,512),BG[m]);t.paste(big,(ox-tx*512,oy-ty*512));salva(t,f'{m}/t/hs/12_{tx}_{ty}.jpg',True)
if __name__=='__main__':
  J=[]
  for m in('carta','notte'):
    shutil.rmtree(f'{m}/t',ignore_errors=True)
    J+=[(m,'rilievo.jpg','ril',True,(9,)),(m,'curve500.png','c500',False,(7,8,9)),(m,'curve100.png','c100',False,(9,)),(m,'gruppi.png','gr',False,(8,)),(m,'pianura.png','pi',False,(8,))]
    im=Image.open(f'{m}/rilievo.jpg').convert('RGB');im.resize((2112,1728),Image.LANCZOS).save(f'{m}/rilievo-s.jpg',quality=90,optimize=True)
  with ProcessPoolExecutor(3) as ex:
    a=[ex.submit(generale,j) for j in J]+[ex.submit(dettaglio,m) for m in('carta','notte')]
    for r in a:r.result()
