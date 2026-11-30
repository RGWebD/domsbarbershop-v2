"""Photo pipeline for Dom's Barbershop v2: blur customer faces, crops, duotones, webp 800/1600."""
from PIL import Image, ImageFilter, ImageDraw, ImageOps
from pathlib import Path
S=Path('/workspace/lead-wayh'); O=Path(__file__).parent/'assets/img'; O.mkdir(parents=True,exist_ok=True)
def blur(im,cx,cy,rx,ry,r=26,f=22):
    b=im.filter(ImageFilter.GaussianBlur(r)); m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=255); m=m.filter(ImageFilter.GaussianBlur(f)); im.paste(b,(0,0),m); return im
def save(k,im):
    im=im.convert('RGB')
    for w in (800,1600):
        c=im.copy()
        if c.width>w: c=c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
        c.save(O/f'{k}-{w}.webp',quality=80,method=6)
    print(k,im.size)
def duo(im,dark=(18,28,52),light=(244,236,222)):
    g=ImageOps.autocontrast(im.convert('L'),cutoff=1); return ImageOps.colorize(g,dark,light)
L=lambda n:Image.open(S/f'{n}.jpg').convert('RGB')
shop=L('g02'); save('shop',shop)
save('dom',L('w05'))
save('chair',L('w03'))
w01=blur(L('w01'),705,622,58,68); save('young',w01)
w02=blur(L('w02'),560,860,60,95); save('elder',w02)
bench=L('g06'); save('bench',bench)
g03=L('g03'); front=g03.crop((230,0,g03.width,g03.height)); save('front',front)
save('door',L('g04'))
save('cut1',L('g08')); save('cut2',L('g10'))
save('card',L('g01'))
# detail crops
save('pole',bench.crop((420,130,1185,735)))
save('sign',g03.crop((40,10,530,245)))
save('window',g03.crop((1440,520,1900,975)))
save('floor',w01.crop((0,1250,1536,2048)))
save('stations',shop.crop((0,150,1250,1125)))
# duotones for bands
save('shopduo',duo(shop)); save('frontduo',duo(front,(60,14,16),(240,226,206)))
