from pathlib import Path
import json, hashlib, math, os
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parent/'normal-carousels-2026-12-12';R.mkdir(parents=True,exist_ok=True)
F=Path(os.environ.get('VK3','/private/tmp/edk/vk3'))/'fonts'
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
 dict(id='sp-2026-12-12-2',date='2026-12-12',brand='sp',label='SOCIALPERKS',handle='@socialperks.es',accent='#3a2be0',title='Bring a friend. Get rewarded.',original_title='Así un cliente trae a otro',layout='invitation-notes',sources=['https://www.socialperkses.com/'],slides=[
 ('A better plan\nstarts with you.','Bring a friend. Their first visit can earn a gift for each of you.','INVITE / VISIT / RETURN',''),
 ('Send your link.','Share your invitation on an app you already use.','01','Your invitation'),
 ('Your friend comes in.','They visit during the hours the venue has chosen.','02','A real visit'),
 ('Check in at the counter.','The visit is confirmed with a code. Opening a link alone does not count.','03','Verified in person'),
 ('They get a welcome gift.','The venue chooses the gift and its conditions.','04','For the friend'),
 ('Your reward is for next time.','Once your friend visits, you earn a reason to return.','05','For the person who invited'),
 ('Who would you bring?','Save the plan and send your invitation to a friend.','YOUR NEXT PLAN','socialperkses.com')]),
 dict(id='sp-2026-12-13-2',date='2026-12-13',brand='sp',label='SOCIALPERKS',handle='@socialperks.es',accent='#3a2be0',title='From customer to Ambassador',original_title='De cliente a Icon, amigo a amigo',layout='level-ledger',sources=['https://www.socialperkses.com/'],slides=[
 ('From customer\nto Ambassador.','Your next step begins with a friend who really comes in.','1 / 3 / 5 / 10',''),
 ('Fan','1 friend brought in. Your first reward is for a later visit.','1','A first invitation'),
 ('Host','3 friends brought in. Keep turning invitations into real visits.','3','Make another plan'),
 ('Ambassador','5 friends brought in. Become part of the venue’s Ambassador list.','5','A relationship that grows'),
 ('Icon','10 friends brought in. Make your place part of more people’s plans.','10','Friends become visits'),
 ('Real visits count.','The venue sets the gifts and conditions. Every visit is checked at the counter.','THE RULE','Each venue sets its offer'),
 ('Start with one friend.','See how the invitation works. Save this for your next plan together.','YOUR FIRST STEP','socialperkses.com')]),
 dict(id='sin-2026-12-12-2',date='2026-12-12',brand='sin',label='SOWLD ROBOTICS',handle='@sowld_robotics',accent='#4f46e5',title='Robots that build robots',original_title='Robots that build robots',layout='research-timeline',sources=['https://www.nature.com/articles/35023115','https://www.nature.com/articles/435163a','https://www.cambridge.org/core/journals/robotica/article/reprap-the-replicating-rapid-prototyper/5979FD7B0C066CBCE43EEAD869E871AA','https://www.pnas.org/doi/10.1073/pnas.2112672118'],slides=[
 ('Robots that\nbuild robots.','Four research milestones behind a much older idea.','2000 / 2021',''),
 ('Evolve it. Then build it.','Simulations selected simple moving machines. Rapid manufacturing gave them physical form.','2000','Lipson & Pollack / Nature'),
 ('Blocks assemble copies.','Modular machines built copies using spare modules supplied in a lab.','2005','Zykov et al. / Nature'),
 ('A printer makes parts.','RepRap developed an open printer that could produce many of its own plastic parts.','2011','Jones et al. / Robotica'),
 ('Cells gather more cells.','AI-designed shapes helped living cell clusters assemble new moving clusters in lab conditions.','2021','Kriegman et al. / PNAS'),
 ('Different systems.\nOne research question.','What would a machine need to build another machine? Materials, assembly and testing all matter.','A QUESTION TO KEEP','Editorial synthesis'),
 ('Keep the evidence.','Save these four papers. Sowld’s physical-experiment direction is a research thesis, not a finished robot demo.','RESEARCH, WITH SOURCES','@sowld_robotics')])
]
all_bounds=[]
for item in DATA:
 folder=R/item['id'];folder.mkdir(exist_ok=True);imgs=[]
 for idx,(heading,body,stamp,note) in enumerate(item['slides'],1):
  dark=(item['brand']=='sin' and idx in (1,7)) or (item['brand']=='sp' and idx==7)
  bg=INK if dark else PAPER;fg='white' if dark else INK;sub='#c3c4cb' if dark else MUTED;accent='#a9a2ff' if dark else item['accent']
  im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
  d.text((86,64),item['label'],font=font(25,True),fill=fg);d.text((890,66),f'{idx:02}/07',font=font(24),fill=sub)
  d.line((86,126,994,126),fill=('#3a3b43' if dark else '#d7d6d1'),width=2)
  if idx==1 and item['layout']=='level-ledger':
   block(d,heading,(86,196),900,88,fg,True,max_y=600)
   for n,(number,word) in enumerate([('1','Fan'),('3','Host'),('5','Ambassador'),('10','Icon')]):
    xx=86+(n%2)*468;yy=590+(n//2)*220
    d.rounded_rectangle((xx,yy,xx+438,yy+188),radius=18,fill='white',outline='#e0dfda',width=2)
    d.text((xx+28,yy+8),number,font=font(88,True),fill=item['accent']);d.text((xx+32,yy+126),word,font=font(27),fill=INK)
   block(d,body,(86,1084),890,35,sub,max_y=1230)
  elif idx==1:
   block(d,stamp,(86,210),900,30,accent,True,max_y=310)
   y=block(d,heading,(86,340),900,94,fg,True,max_y=850)
   block(d,body,(90,max(840,y+86)),840,42,sub,max_y=1135)
   # Flat editorial marker: no sphere, robot, avatar or Reel frame.
   d.rectangle((86,1144,248,1154),fill=accent)
  else:
   d.text((86,186),stamp,font=font(76 if stamp.isdigit() else 31,True),fill=accent)
   y=block(d,heading,(86,350),900,80,fg,True,max_y=790)
   block(d,body,(90,max(755,y+70)),855,42,fg,max_y=1138)
   if note:block(d,note,(90,1154),875,27,sub,max_y=1235)
  footer=item['handle'] if idx<7 else ('socialperkses.com' if item['brand']=='sp' else 'Sources in caption / @sowld_robotics')
  d.text((86,1270),footer,font=font(24),fill=sub)
  path=folder/f'slide-{idx:02}.jpg';im.save(path,quality=96,subsampling=0);imgs.append(path)
 sheet=Image.new('RGB',(1080,3*477),'#dededb');sd=ImageDraw.Draw(sheet)
 for i,path in enumerate(imgs):
  x=i%3*360;y=i//3*477;sheet.paste(Image.open(path).resize((360,450),Image.Resampling.LANCZOS),(x,y+27));sd.text((x+10,y+3),f'{i+1:02}',font=font(18),fill=INK)
 sheet.save(folder/'contact-sheet.jpg',quality=96)
 meta={k:v for k,v in item.items() if k!='slides'}
 meta.update(status='draft_pending_weekly_comparator_research',approved=False,proposed_language='English',renderer='Original PIL editorial typography using canonical Inter/InterTight fonts',rights='Original coded typography/flat editorial diagrams. No third-party photos, research figures, robot renders or Reel stills copied.',slides=[p.name for p in imgs],facts_checked_at='2026-12-12',review='Pending actual visual review of all seven slides; no active queue change.',topic_preflight='Own metrics insufficient and current-week3-5-account comparison unavailable. Not approved; do not clear editorial hold.',sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in imgs})
 (folder/'draft.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n')
 print(item['id'],len(imgs),flush=True)
print('21 draft slides rendered outside queue; none approved.')
