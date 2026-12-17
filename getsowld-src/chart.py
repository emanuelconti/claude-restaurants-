import math, json
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
# ---- physics of the illustrative experiment (soft pouch, 220 g) ----
FT_MAX, FN_MAX = 5.5, 12.5
def coast_raw(fn): return fn**0.9 + 0.085*math.sin(1.7*fn) + 0.05*math.sin(3.3*fn+1.0)
A = 4.1/coast_raw(10.8)                       # the coast passes exactly through the slip point (4.1 N, 10.8 N)
def coast(fn): return A*coast_raw(fn)          # measured friction limit: tangential force at slip
MU_PRED = 3.6/10.8                             # model prediction (straight cone)
def pred(fn): return MU_PRED*fn
ROUTE = [(0.05,0.35),(0.12,1.6),(0.3,3.6),(0.62,5.8),(1.15,7.5),(1.9,8.7),(2.7,9.6),(3.35,10.2),(3.8,10.55),(4.1,10.8)]

def cr_path(pts):
    """Catmull-Rom through points -> cubic Bezier path string."""
    d='M%.1f %.1f'%pts[0]
    for i in range(len(pts)-1):
        p0=pts[i-1] if i>0 else pts[i]; p1=pts[i]; p2=pts[i+1]; p3=pts[i+2] if i+2<len(pts) else pts[i+1]
        c1=(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        d+=' C%.1f %.1f %.1f %.1f %.1f %.1f'%(c1+c2+p2)
    return d

def make(W,H,x0,x1,y0,y1,fs,port):
    X=lambda ft: x0+ft/FT_MAX*(x1-x0)
    Y=lambda fn: y1-fn/FN_MAX*(y1-y0)
    o=[]
    o.append('<svg viewBox="0 0 %d %d" class="sxc %s" aria-hidden="true" focusable="false">'%(W,H,'sxc-p' if port else 'sxc-l'))
    o.append('<defs><clipPath id="sxc-clip-%s"><rect x="%d" y="%d" width="%d" height="%d"/></clipPath></defs>'%('p' if port else 'l',x0,y0,x1-x0,y1-y0))
    o.append('<g clip-path="url(#sxc-clip-%s)">'%('p' if port else 'l'))
    # land: the slip region, right of the measured limit
    fns=[i*FN_MAX/56 for i in range(57)]
    land=[(X(coast(f)),Y(f)) for f in fns]
    d='M%.1f %.1f '%(X(0),Y(0))+' '.join('L%d %d'%(round(p[0]),round(p[1])) for p in land)+' L%.1f %.1f L%.1f %.1f Z'%(x1+5,y0-5,x1+5,y1+5)
    o.append('<path class="sxc-land" d="%s"/>'%d)
    # faint grid, like meridians
    for ft in range(1,6): o.append('<path class="sxc-grid" d="M%.1f %d V%d"/>'%(X(ft),y0,y1))
    for fn in range(2,13,2): o.append('<path class="sxc-grid" d="M%d %.1f H%d"/>'%(x0,Y(fn),x1))
    # depth contours: offsets from the coast, sea side (negative) and land side (positive)
    for k,off in enumerate([-3.6,-3.0,-2.45,-1.95,-1.5,-1.1,-0.75,-0.45,-0.22, 0.3,0.7,1.2,1.8]):
        pts=[]
        for f in fns:
            w=0.10*math.sin(1.25*f+2.3*off)+0.06*math.sin(2.7*f-1.7*off+0.6)+0.035*math.sin(5.1*f+off)
            sc=(abs(off)/1.2)**0.8
            ft=coast(f)+off+w*min(1.4,sc)
            pts.append((X(ft),Y(f)))
        dd='M'+' L'.join('%d %d'%(round(p[0]),round(p[1])) for p in pts)
        o.append('<path class="sxc-cont%s" d="%s"/>'%(' sxc-cont-b' if off in (-1.5,-3.0,0.7) else '',dd))
    # two small closed contours in the sea: local friction dips (a seam, a fold)
    for (cf,cn,rx,ry,label) in [(1.05,4.2,0.32,0.75,'SEAM'),(2.25,6.9,0.22,0.5,'FOLD')]:
        for s in (1.0,0.62,0.3):
            pts=[]
            for i in range(37):
                a=i/36*2*math.pi
                r=1+0.13*math.sin(3*a+cf)+0.07*math.sin(5*a+cn)
                pts.append((X(cf+rx*s*r*math.cos(a)),Y(cn+ry*s*r*math.sin(a))))
            o.append('<path class="sxc-cont" d="M%s Z"/>'%' L'.join('%d %d'%(round(p[0]),round(p[1])) for p in pts))
        o.append('<text class="sxc-t" x="%.1f" y="%.1f" text-anchor="middle">%s</text>'%(X(cf),Y(cn+ry*1.0)-fs*0.9,label))
    # the measured limit (coast) and the model prediction (dashed)
    o.append('<path class="sxc-coast" d="M%s"/>'%' L'.join('%d %d'%(round(p[0]),round(p[1])) for p in land))
    o.append('<path class="sxc-pred" d="M%.1f %.1f L%.1f %.1f"/>'%(X(0),Y(0),X(pred(FN_MAX)),Y(FN_MAX)))
    o.append('</g>')
    # frame with ticks, labels inside along the top and left edges (like a chart's coordinates)
    o.append('<rect class="sxc-frame" x="%d" y="%d" width="%d" height="%d"/>'%(x0,y0,x1-x0,y1-y0))
    for ft in range(0,6):
        x=X(ft); o.append('<path class="sxc-tick" d="M%.1f %d v8 M%.1f %d v-8"/>'%(x,y0,x,y1))
        if ft: o.append('<text class="sxc-t" x="%.1f" y="%.1f" text-anchor="middle">%d N</text>'%(x,y0+8+fs*1.25,ft))
    for fn in range(2,13,2):
        y=Y(fn); o.append('<path class="sxc-tick" d="M%d %.1f h8 M%d %.1f h-8"/>'%(x0,y,x1,y))
        if fn<12: o.append('<text class="sxc-t" x="%.1f" y="%.1f">%d N</text>'%(x0+14,y+fs*0.36,fn))
    # axis titles
    o.append('<text class="sxc-t sxc-ax" x="%.1f" y="%.1f" text-anchor="end">TANGENTIAL FORCE →</text>'%(x1-14,y1-fs*1.1))
    o.append('<text class="sxc-t sxc-ax" x="%.1f" y="%.1f">↑ NORMAL FORCE</text>'%(x0+14,y0+8+fs*1.25+fs*1.7))
    # region names, italic serif like sea names on a chart
    if port:
        o.append('<text class="sxc-it" x="%.1f" y="%.1f">Stable grasp</text>'%(X(0.95),Y(9.75)))
        o.append('<text class="sxc-it" x="%.1f" y="%.1f">Slip</text>'%(X(4.05),Y(3.3)))
    else:
        o.append('<text class="sxc-it" x="%.1f" y="%.1f">Stable grasp</text>'%(X(0.55),Y(10.2)))
        o.append('<text class="sxc-it" x="%.1f" y="%.1f">Slip</text>'%(X(3.3),Y(2.6)))
    # line labels, rotated along the lines
    def along(fn_a,fn_b,f,txt,cls,dy):
        xa,ya=X(f(fn_a)),Y(fn_a); xb,yb=X(f(fn_b)),Y(fn_b)
        ang=math.degrees(math.atan2(yb-ya,xb-xa))
        o.append('<text class="sxc-t %s" transform="translate(%.1f %.1f) rotate(%.1f)" dy="%.1f">%s</text>'%(cls,xa,ya,ang,dy,txt))
    along(2.6,3.6,pred,'MODEL PREDICTION','',-fs*0.7)
    along(4.6,5.6,coast,'MEASURED LIMIT','sxc-t-hi',fs*1.25)
    # the planned route (faint, dashed) and the measured route (red, drawn on scroll)
    rp=[(X(a),Y(b)) for a,b in ROUTE]
    d=cr_path(rp)
    o.append('<path class="sxc-plan" d="%s"/>'%d)
    o.append('<path class="sxc-route" d="%s"/>'%d)
    o.append('</svg>')
    marks={'start':(rp[0][0]/W*100,rp[0][1]/H*100),'slip':(rp[-1][0]/W*100,rp[-1][1]/H*100),
           'pred':(X(3.6)/W*100,Y(10.8)/H*100)}
    return ''.join(o),marks

land,ml=make(1200,700,60,1140,40,660,13,False)
port,mp=make(600,860,24,576,40,830,17,True)
open('parts/chart_l.svg','w').write(land); open('parts/chart_p.svg','w').write(port)
json.dump({'l':ml,'p':mp},open('parts/chart_marks.json','w'))
print(len(land),len(port),ml,mp)
