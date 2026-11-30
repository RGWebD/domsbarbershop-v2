from PIL import Image,ImageDraw,ImageFilter
import cairosvg,io
from pathlib import Path
G=Path(__file__).parent
im=Image.open(G/'assets/img/shop-1600.webp').convert('RGB').resize((1200,675)).crop((0,22,1200,652))
ov=Image.new('RGBA',im.size,(16,24,44,150)); im=Image.alpha_composite(im.convert('RGBA'),ov)
d=ImageDraw.Draw(im); d.rectangle((300,165,900,465),fill=(244,237,224,245))
for i in range(0,1200,40): d.polygon([(i,0),(i+20,0),(i+44,24),(i+24,24)],fill=(200,40,46,255))
lg=Image.open(io.BytesIO(cairosvg.svg2png(url=str(G/'assets/brand/wordmark.svg'),output_width=480))).convert('RGBA')
im.alpha_composite(lg,(360,200)); im.convert('RGB').save(G/'assets/og.jpg',quality=86)
