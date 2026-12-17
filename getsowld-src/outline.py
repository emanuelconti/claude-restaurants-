import sys,re
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from html.parser import HTMLParser
s=open('orig.html',encoding='utf-8').read()
L=s.split('\n')
# body markup: line 44 + line 137 (index 43, 136)
VOID={'img','br','input','meta','link','hr','source','path','circle','rect','line','polyline','polygon','ellipse','stop','use'}
class P(HTMLParser):
    def __init__(s,maxd,base):
        super().__init__(convert_charrefs=True); s.d=0; s.maxd=maxd; s.base=base; s.out=[]; s.txt=''
    def handle_starttag(s,tag,attrs):
        a=dict(attrs)
        if s.d<=s.maxd:
            desc=tag
            if 'id' in a: desc+='#'+a['id']
            if 'class' in a: desc+=' .'+a['class'][:70]
            for k in ('aria-label','href','src','aria-labelledby','role','data-city','style'):
                if k in a and a[k]: desc+=' [%s=%s]'%(k,a[k][:50])
            s.out.append('%7d %s%s'%(s.base+s.getpos()[1],'  '*s.d,desc))
        if tag not in VOID and not (tag=='svg' and False): s.d+=1
    def handle_startendtag(s,tag,attrs):
        pass
    def handle_endtag(s,tag):
        if tag not in VOID: s.d-=1
    def handle_data(s,data):
        t=data.strip()
        if t and s.d<=s.maxd+1: s.out.append('%7s %s"%s"'%('','  '*s.d,t[:90]))
line=int(sys.argv[1]); maxd=int(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else None
seg=L[line-1][a:b]
p=P(maxd,a); p.feed(seg)
print('\n'.join(p.out))
