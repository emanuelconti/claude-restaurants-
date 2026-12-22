# Good Message Studio, 24 December 2026, slots 9 to 12: writes the four clipreel specs. Model for Reels of real footage.
import json
F='social-cloud-backup/editorial/real-footage/'
L=lambda x:[x,0,607,1080]; V=[0,0,1080,1920]
def mk(name,slot,fmt,title,hook,hy,shots,say,cta,cy,post,seed,grade='clean',rate='+8%'):
    n=len(say)
    sh=[dict(at=0 if k==0 else f'say:{k+1}-0.03',clip=f'{c}.mp4',**{'from':f},crop=cr,**({'punch':.05} if k else {})) for k,(c,f,cr) in enumerate(shots)]
    S=[dict(text=say[0],show=False,pause=.3)]+[dict(text=t,caps=caps,pause=.32,**({'y':y} if y else {})) for t,caps,y in say[1:-1]]+[dict(text=say[-1],show=False)]
    spec=dict(brand='gms',title=title,voice='en-US-AvaMultilingualNeural',rate=rate,hold=1.3,caps_y=.7,hook=dict(text=hook,to='say:2-0.03',y=hy,size=100),shots=sh,
      texts=[dict(text=cta,at=f'say:{n}',to=99,y=cy,size=92,style='accent')],say=S,music=dict(brand='gms',seed=seed,gain=.35),grade=grade)
    json.dump(spec,open(F+name+'.json','w'),indent=1,ensure_ascii=False)
    ids=', '.join(dict.fromkeys(str(c) for c,_,_ in shots))
    post=dict(date='2026-12-24',slot=slot,title=title,format=fmt,layout='film',points=[],voice=spec['voice'],
      footage=[f'Mixkit clips {ids}, Mixkit Stock Video Free License by the 1080p test of FOOTAGE.md (22 December 2026)'],**post)
    json.dump(post,open(F+name+'.post.json','w'),indent=1,ensure_ascii=False)
U='https://goodmessagestudio.com/'
mk('gms-family',9,14,"3 signs she's family, not just a friend","3 signs she's family,|not just a friend",.68,
 [(12118,3.5,L(620)),(12118,6.0,L(470)),(12119,0.6,L(690)),(12136,4.2,V),(12133,9.2,V)],
 ["Three signs she's family, not just a friend.",("One. You hug before you say hello.",["1. You hug|before hello."],None),
  ("Two. Ten minutes became four hours.",["2. “Ten minutes”|became four hours."],None),("Three. She stayed for dinner. Nobody invited her.",["3. She stayed for dinner.","Nobody invited her."],.57),
  "Send it to her."],"Send it to her.",.72,
 dict(hook="Number three is how you know.",cards=['you-are-not-alone-4'],cta_card='you-are-not-alone-4',cta_title="Send it to her.",body="Her chair is always free. Our You Are Not Alone hoodie says the rest: "+U,ask="Which one is she, 1, 2 or 3?",close="Send it before she rings the bell.",tags="#GoodMessageStudio #BestFriends #ChosenFamily #Singapore #Auckland"),51)
mk('gms-dog',10,1,"Unpopular opinion: they came for your dog.","Unpopular opinion:|they came for your dog.",.05,
 [(42735,4.5,V),(42719,2.2,L(330)),(42715,11.0,L(500)),(42722,6.0,L(400)),(42725,3.4,L(470))],
 ["Unpopular opinion: they came for your dog.",("You opened the door. They looked down.",["You opened the door.","They looked down."],.06),
  ("You asked, how are you? The dog answered.",["You: “How are you?”","The dog answered."],.06),("Best seat in the garden? Not yours.",["Best seat|in the garden?","Not yours."],.06),
  "Tag the real host."],"Tag the real host.",.06,
 dict(hook="You are just the one who opens the door.",cards=['bekind-pink'],cta_card='bekind-pink',cta_title="Tag the real host.",body="Dogs greet everyone like that. Our Be Kind hoodie agrees with them: "+U,ask="What's the name of the real host at your place?",close="Tag them, or their human.",tags="#GoodMessageStudio #DogsOfInstagram #DogPeople #Sydney #Singapore"),52)
mk('gms-song',11,4,"POV: your song came on in public.","POV: your song|came on in public.",.7,
 [(4856,0.6,L(640)),(4861,0.3,L(590)),(4823,1.0,L(620)),(4856,7.9,L(500)),(4850,3.4,L(620)),(4856,10.2,L(530))],
 ["P.O.V.: your song came on in public.",("Stay calm. Stay calm.",["Stay calm.","Stay calm."],None),("Nobody is looking.",["Nobody is looking."],None),
  ("Okay. Everybody is looking.",["Okay.","Everybody is looking."],None),("Worth it.",["Worth it."],.76),"What's your song?"],"What's your song?",.7,
 dict(hook="You had one job: walk normally.",cards=['dwmyh-pink'],cta_card='dwmyh-pink',cta_title="What's your song?",body="Our hoodie has said it all along, Do what makes you happy: "+U,ask="Which song gets you every single time?",close="Send it to whoever danced with you.",tags="#GoodMessageStudio #POV #MainCharacter #Melbourne #KualaLumpur"),53,None)
mk('gms-tree',12,10,"Rate your Christmas tree from 1 to 10.","Rate your|Christmas tree|from 1 to 10.",.06,
 [(44562,1.0,V),(2721,0.6,V),(44568,2.0,V),(44572,5.0,V),(44579,8.0,L(800)),(44562,12.0,V)],
 ["Rate your Christmas tree, from one to ten.",("Minus one if the star is crooked.",["-1 if the star|is crooked."],.72),
  ("Plus one if you moved an ornament twice.",["+1 if you moved|an ornament twice."],.06),("Plus two if somebody helped.",["+2 if somebody helped."],.06),
  ("Ten if nobody cared how it looked.",["10 if nobody cared|how it looked."],.72),"Comment your number."],"Comment your number.",.08,
 dict(hook="Crooked star? That's part of the charm.",cards=['imperfection-is-natural-3'],cta_card='imperfection-is-natural-3',cta_title="Comment your number.",body="Nobody remembers a perfect tree. As our hoodie says, imperfection is natural: "+U,ask="What number is yours tonight?",close="Send it to whoever decorated it.",tags="#GoodMessageStudio #ChristmasEve #ChristmasTree #HongKong #Singapore"),54,)
