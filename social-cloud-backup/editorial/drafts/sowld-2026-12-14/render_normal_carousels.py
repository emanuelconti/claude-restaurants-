from pathlib import Path
import json, hashlib, math
from PIL import Image,ImageDraw,ImageFont
R=Path('/private/tmp/sowld14-normal');R.mkdir(parents=True,exist_ok=True)
F=Path('/private/tmp/edk/vk3/fonts')
W,H=1080,1350
INK='#15161b';PAPER='#f6f5f1';MUTED='#666870'
def font(n,bold=False):return ImageFont.truetype(str(F/('InterTight-latin.ttf' if bold else 'Inter-latin.ttf')),n)
def lines(d,text,f,width):
 out=[]
 for para in text.split('\n'):
  row=''
  for w in para.split():
   cand=(row+' '+w).strip()
   if d.textlength(cand,font=f)>width and row:out.append(row);row=w
   else:row=cand
  out.append(row)
 return out
def block(d,text,xy,width,size,color=INK,bold=False,max_y=1250):
 f=font(size,bold);xx,yy=xy
 for row in lines(d,text,f,width):
  assert d.textlength(row,font=f)<=width+1,(row,width)
  assert yy+size<=max_y,(text,yy,size,max_y)
  d.text((xx,yy),row,font=f,fill=color,stroke_width=0);yy+=round(size*1.17)
 return yy

DATA=[
 dict(slot=1,title='This robot learned to walk after part of a leg was removed',year='2006',layout='experiment-ledger',sources=['https://meclab.w3.uvm.edu/papers/2006_Science_Bongard.pdf','https://www.uvm.edu/cems/news/robot-heal-thyself-uvm-professor-airs-results-discovery-channel'],slides=[
 ('A shorter leg.\nA new way\nto walk.','One real robot experiment, published in Science in 2006.','THE EXPERIMENT','Bongard / Zykov / Lipson'),
 ('It learned its own body.','A four-legged robot moved its joints and measured how its body tilted.','01 / OBSERVE','A physical machine, not a chat model'),
 ('A model from movement.','The system tested possible body models against the sensor readings.','02 / MODEL','Actions produced evidence'),
 ('Then one leg changed.','Researchers removed the lower part of a leg. Its previous body model no longer matched.','03 / DAMAGE','The original study describes a shortened leg'),
 ('Test again.\nUpdate the model.','New movements helped identify the change. The updated model supported a different forward gait.','04 / ADAPT','Recovery through modelling and experiments'),
 ('It did not grow a new leg.','The robot adapted its behaviour to the body it still had. No biological healing or consciousness was demonstrated.','THE BOUNDARY','A specific lab result, not a claim about every robot'),
 ('Failure can become data.','Save the paper: Bongard, Zykov & Lipson, Science (2006). Sowld explores learning through physical experiments.','KEEP THE SOURCE','Research direction, not a Sowld hardware demo')]),
 dict(slot=2,title='A robot gripped objects with coffee grounds',year='2010',layout='coffee-mechanism',sources=['https://pmc.ncbi.nlm.nih.gov/articles/PMC2973877/'],slides=[
 ('Coffee.\nA balloon.\nA robot hand.','A 2010 research gripper used ground coffee instead of fingers.','THE UNEXPECTED INGREDIENT','Brown et al. / PNAS'),
 ('Start soft.','Loose coffee grains sit inside a flexible rubber bag. The bag can change shape.','01 / BEFORE VACUUM','A real research prototype'),
 ('Let the object shape it.','Pressed onto a target, the soft bag conforms around part of the object.','02 / CONTACT','Different shape, same gripper'),
 ('Pull the air out.','A vacuum compacts the grains. They jam into a much more rigid mass.','03 / GRANULAR JAMMING','The material changes its mechanical response'),
 ('The grip comes from physics.','Friction, suction and geometric interlocking can help hold the object. It does not need a separate motor for every finger.','04 / HOLD','The contribution depends on the object'),
 ('Universal has limits.','Thin disks lying flat and very soft cotton balls could defeat this gripper. Shape and material still matter.','THE IMPORTANT LIMIT','Reported limitations, not a perfect-demo claim'),
 ('Not every robot hand\nneeds fingers.','Save the study: Brown et al., PNAS (2010), doi:10.1073/pnas.1003250107. Sowld explores physical intelligence.','KEEP THE MECHANISM','Sourced research, not a Sowld product')])
]
for item in DATA:
 folder=R/f"carousel-{item['slot']}";folder.mkdir(parents=True,exist_ok=True);imgs=[]
 for idx,(heading,body,stamp,note) in enumerate(item['slides'],1):
  dark=(item['slot']==2 and idx in (1,5,7)) or (item['slot']==1 and idx in (4,7))
  bg=INK if dark else PAPER;fg='white' if dark else INK;sub='#c3c4cb' if dark else MUTED;accent='#a9a2ff' if dark else '#4f46e5'
  im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
  d.text((76,62),'SOWLD / RESEARCH NOTES',font=font(25,True),fill=fg)
  d.text((900,62),f'{idx:02}/07',font=font(24),fill=sub)
  d.line((76,122,1004,122),fill=('#3a3b43' if dark else '#d7d6d1'),width=2)
  if idx==1 and item['slot']==1:
   d.rectangle((76,185,1004,306),fill='#4f46e5')
   d.text((104,190),'2006',font=font(82,True),fill='white')
   y=block(d,heading,(76,400),928,108,fg,True,max_y=920)
   block(d,body,(80,960),890,42,sub,max_y=1160)
  elif idx==1:
   block(d,stamp,(76,206),920,28,accent,True,max_y=310)
   y=block(d,heading,(76,364),928,108,fg,True,max_y=940)
   block(d,body,(80,990),880,42,sub,max_y=1180)
  else:
   block(d,stamp,(76,206),920,29,accent,True,max_y=330)
   y=block(d,heading,(76,388),928,80,fg,True,max_y=780)
   block(d,body,(80,max(790,y+70)),880,43,fg,max_y=1127)
  block(d,note,(80,1172),920,25,sub,max_y=1250)
  d.text((76,1280),f"SOWLD / SOURCE STUDY {item['year']}",font=font(22),fill=sub)
  path=folder/f'slide-{idx:02}.jpg';im.save(path,quality=96,subsampling=0);imgs.append(path)
 sheet=Image.new('RGB',(1080,4*705),'#dededb');sd=ImageDraw.Draw(sheet)
 for i,path in enumerate(imgs):
  x=i%2*540;y=i//2*705;sheet.paste(Image.open(path).resize((540,675),Image.Resampling.LANCZOS),(x,y+30));sd.text((x+10,y+3),f'{i+1:02}',font=font(18),fill=INK)
 sheet.save(folder/'contact-sheet.jpg',quality=96)
 meta={k:v for k,v in item.items() if k!='slides'}
 meta.update(date='2026-12-14',slides=[p.name for p in imgs],rights='Original coded typography with canonical Inter/InterTight fonts. No copied source figure, photograph, research screenshot, Reel still or rendered robot.',engine='Established normal-carousel PIL renderer, adapted for new original text and distinct covers',approval='Pending visual review; outside active queue')
 (folder/'draft.json').write_text(json.dumps(meta,indent=2)+'\n')
 print(folder,flush=True)
