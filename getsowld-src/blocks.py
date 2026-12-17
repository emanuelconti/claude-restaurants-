import re
VOID={'img','br','input','meta','link','hr','source','wbr','area','base','col','embed','param','track'}
def match_end(s,start):
    """s[start] is '<tag ...>'; return index just after its matching close tag."""
    m=re.match(r'<([a-zA-Z0-9-]+)',s[start:]); tag=m.group(1).lower()
    depth=0; i=start
    tok=re.compile(r'<(/?)([a-zA-Z0-9-]+)([^>]*?)(/?)>|<!--.*?-->',re.S)
    for t in tok.finditer(s,start):
        if t.group(0).startswith('<!--'): continue
        close,name,_,selfc=t.group(1),t.group(2).lower(),t.group(3),t.group(4)
        if name!=tag: continue
        if close: depth-=1
        elif not selfc and name not in VOID: depth+=1
        if depth==0: return t.end()
    raise ValueError('no end for '+tag)
