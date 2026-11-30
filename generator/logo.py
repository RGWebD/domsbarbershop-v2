"""Recreated Dom's Barbershop wordmark (from the business card) + traced clipper graphic + favicons."""
import vtracer, re, io
from PIL import Image, ImageFilter, ImageOps
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
from pathlib import Path
B=Path(__file__).parent/'assets/brand'; B.mkdir(parents=True,exist_ok=True)
# 1) clipper trace
card=Image.open('/workspace/lead-wayh/g01.jpg').convert('L')
cl=card.crop((880,80,1400,550)); cl=cl.resize((cl.width*3,cl.height*3),Image.LANCZOS).filter(ImageFilter.MedianFilter(5))
bw=cl.point(lambda v:0 if v<110 else 255).convert('RGB'); bw.save('/tmp/clip_bw.png')
svg=vtracer.convert_raw_image_to_svg(open('/tmp/clip_bw.png','rb').read(),img_format='png',colormode='binary',filter_speckle=12,corner_threshold=60,path_precision=1)
paths=re.findall(r'<path d="([^"]+)"[^>]*transform="translate\(([-\d.]+),([-\d.]+)\)"',svg)
CW,CH=cl.size
clip=''.join(f'<path d="{d}" transform="translate({x},{y})"/>' for d,x,y in paths)
open(B/'clipper.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}" fill="currentColor">{clip}</svg>')
# 2) wordmark glyph paths
def text_path(fontfile,txt,size,x0=0,y0=0,track=0):
    f=TTFont(fontfile); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm; s=size/upm
    out=[];x=x0
    for ch in txt:
        g=cmap.get(ord(ch)); 
        if g is None: continue
        pen=SVGPathPen(gs); tp=TransformPen(pen,(s,0,0,-s,x,y0)); gs[g].draw(tp); out.append(pen.getCommands())
        x+=gs[g].width*s+track
    return ' '.join(out), x-track-x0
AL='fonts/AlfaSlabOne-Regular.ttf'
d1,w1=text_path(AL,"DOM'S",200,0,190,6)
# BARBERSHOP in a serif-ish face: use Alfa at small size with tracking for consistency
d2,w2=text_path(AL,"BARBERSHOP",50,0,0,14)
W=int(max(w1,w2))+4
ys=list(range(128,200,15)); bands=[(0,ys[0])]+[(y+4,ys[i+1] if i+1<len(ys) else 230) for i,y in enumerate(ys)]
stripes=''.join(f'<rect x="-5" y="{a}" width="{W+10}" height="{b-a}"/>' for a,b in bands)
def wordmark(col='#8F2420',sub='#1b1b1b',bg=None,name='wordmark'):
    off=(W-w2)/2
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 0 {W+4} 270" role="img" aria-label="Dom's Barbershop">{f'<rect x="-2" width="{W+4}" height="270" fill="{bg}"/>' if bg else ''}
<defs><clipPath id="m{name}">{stripes}</clipPath></defs>
<path d="{d1}" fill="{col}" clip-path="url(#m{name})"/><rect x="0" y="212" width="{W}" height="3" fill="{sub}"/><path d="{d2}" transform="translate({off},262)" fill="{sub}"/></svg>'''
    open(B/f'{name}.svg','w').write(s); return s
wordmark('#8F2420','#1b1b1b',None,'wordmark')
wordmark('#E04A3F','#F4EDE0',None,'wordmark-light')
wordmark('#8F2420','#1b1b1b','#F4EDE0','wordmark-card')
# 3) favicon: striped D on cream disc with pole-red ring
dD,wD=text_path(AL,"D",330,0,0)
fav=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs><clipPath id="c"><circle cx="256" cy="256" r="240"/></clipPath>
<pattern id="p" width="80" height="80" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="80" height="80" fill="#F4EDE0"/><rect width="26" height="80" fill="#C8282E"/><rect x="40" width="26" height="80" fill="#1B2A4A"/></pattern></defs>
<circle cx="256" cy="256" r="250" fill="url(#p)"/><circle cx="256" cy="256" r="196" fill="#F4EDE0" stroke="#141414" stroke-width="10"/>
<path d="{dD}" transform="translate({256-wD/2},372)" fill="#8F2420"/></svg>'''
open(B/'favicon.svg','w').write(fav)
for n in (16,32,180,512):
    cairosvg.svg2png(bytestring=fav.encode(),write_to=str(B/f'favicon-{n}.png'),output_width=n,output_height=n)
Image.open(B/'favicon-512.png').save(B/'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
cairosvg.svg2png(url=str(B/'wordmark-card.svg'),write_to=str(B/'logo.png'),output_width=900)
cairosvg.svg2png(url=str(B/'wordmark.svg'),write_to='/workspace/domsbarbershop-v2-work/logo_prev1.png',output_width=900,background_color='#F4EDE0')
cairosvg.svg2png(url=str(B/'clipper.svg'),write_to='/workspace/domsbarbershop-v2-work/clip_prev1.png',output_width=400,background_color='#fff')
print(W,len(clip))
