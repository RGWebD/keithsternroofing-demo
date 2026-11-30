from PIL import Image, ImageDraw, ImageFont
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#1d4ea6"/><rect x="3.5" y="3.5" width="57" height="57" rx="5" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M9 30 L32 13 L55 30" fill="none" stroke="#fff" stroke-width="5"/><text x="32" y="53" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="22" fill="#fff">KS</text></svg>'''
open('site/assets/favicon.svg','w').write(svg)
import cairosvg
for s,n in [(32,'favicon-32.png'),(180,'apple-touch-icon.png'),(512,'icon-512.png')]:
  cairosvg.svg2png(bytestring=svg.encode(),write_to='site/assets/'+n,output_width=s,output_height=s)
im=Image.open('/workspace/keithstern-work/g/g07.jpg').convert('RGB').resize((1200,900)).crop((0,135,1200,765))
d=ImageDraw.Draw(im,'RGBA'); d.rectangle((0,430,1200,630),fill=(12,35,80,225))
try:
  f1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',54); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',30)
except: f1=f2=ImageFont.load_default()
d.text((50,455),"Keith Stern Roofing",font=f1,fill='white'); d.text((50,535),"Orange Park, FL  ·  (904) 272-0244  ·  Free estimates",font=f2,fill=(200,215,240))
im.save('site/assets/og.jpg',quality=85)
print('ok')
