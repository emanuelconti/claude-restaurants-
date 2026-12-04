import os,sys
from PIL import Image, ImageDraw
base,brand,date,out=sys.argv[1:5]
d=f'{base}/{brand}/{date}'; rows=[]
for c in sorted(os.listdir(d)):
    if not c.startswith('carousel-'): continue
    fs=sorted(f for f in os.listdir(f'{d}/{c}') if f.startswith('slide-'))
    rows.append([Image.open(f'{d}/{c}/{f}').convert('RGB').resize((216,270)) for f in fs])
w=max(len(r) for r in rows)*220; sheet=Image.new('RGB',(w,len(rows)*274),'white')
for y,r in enumerate(rows):
    for x,im in enumerate(r): sheet.paste(im,(x*220,y*274))
sheet.save(out,quality=85)
