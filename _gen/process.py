from PIL import Image, ImageFilter, ImageDraw
W='/workspace/keithstern-work/'
M={ # out name: (src, maxw, note)
 'sign656':('g/g07.jpg',1800),'warehouse':('g/g04.jpg',1080),'warehouse2':('g/g16.jpg',640),
 'job-gray':('g/g01.jpg',1800),'job-wreath':('g/g02.jpg',1800),'job-gutters':('g/g03.jpg',1800),
 'bundles':('g/g05.jpg',1800),'porch-a':('g/g08.jpg',1800),'porch-b':('g/g09.jpg',1800),'porch-c':('g/g10.jpg',1800),
 'crew':('g/g14.jpg',1800),'dumptruck':('s/dump_truck-201960.jpg',1600),'keith':('s/keith_stern-201957.jpg',423),
}
for k,(s,mw) in M.items():
  im=Image.open(W+s).convert('RGB')
  if im.width>mw: im=im.resize((mw,round(im.height*mw/im.width)),Image.LANCZOS)
  im.save(f'site/assets/img/{k}.webp',quality=80,method=6)
  sm=im.copy(); sm.thumbnail((720,720)); sm.save(f'site/assets/img/{k}-sm.webp',quality=78,method=6)
  print(k,im.size)
