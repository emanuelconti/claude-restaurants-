import numpy as np, contourpy
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
W,H=1440,900
xs=np.linspace(0,W,121); ys=np.linspace(0,H,76)
X,Y=np.meshgrid(xs,ys)
rng=np.random.default_rng(7)
f=np.zeros_like(X)
for (cx,cy,a,s) in [(260,230,1.0,300),(1180,660,1.15,340),(820,60,.7,260),(600,820,.55,220),(1400,120,.5,200)]:
    f+=a*np.exp(-((X-cx)**2+(Y-cy)**2)/(2*s*s))
f+=0.12*np.sin(X/150+1.3)*np.cos(Y/170-.4)+0.07*np.sin((X+Y)/95)+0.05*np.cos((X-2*Y)/120+2)
gen=contourpy.contour_generator(X,Y,f)
paths=[]
for lv in np.linspace(f.min()+0.06,f.max()-0.02,14):
    for seg in gen.lines(lv):
        if len(seg)<6: continue
        # light simplification: keep every 2nd point, round
        pts=np.vstack([seg[::2],seg[-1:]]) if len(seg)>12 else seg
        d='M'+' '.join('%d %d'%(round(x),round(y)) for x,y in pts)
        paths.append(d)
svg='<svg class="sx-topo" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><path d="%s"/></svg>'%(W,H,' '.join(paths))
open('parts/topo.svg','w').write(svg); print(len(svg),len(paths))
