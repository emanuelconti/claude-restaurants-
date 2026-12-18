"""Drops the rules of the old Tailwind stylesheet that can never apply to this page.

The page carries the whole stylesheet of the original site (about 300 KB). Most of it styles classes this page never
uses, and every rule costs time when a phone parses the page and computes its styles, before the first paint.
A rule goes only when one of its class names appears nowhere in the page: not in the markup, not in any script.
Scripts here never build class names from pieces (checked by qa/purge.js), so a class that is not written
anywhere can never be on an element. Rules without class names (tags, *, :root, @font-face, @property) all stay.
Keyframes stay when an animation or a script names them.

    purge_page(html) -> html with the first <style> block purged.   qa/purge.js checks the result in a browser.
"""
import html as _html
import re,sys
def split_top(css):
    """yield (prelude, block or None) for each top-level item"""
    i,n=0,len(css); out=[]
    while i<n:
        while i<n and css[i] in ' \n\t': i+=1
        if i>=n: break
        j=i; q=None
        while j<n:
            c=css[j]
            if q:
                if c=='\\': j+=2; continue
                if c==q: q=None
            elif c=='\\': j+=2; continue
            elif c in '"\'': q=c
            elif c in '{;': break
            j+=1
        pre=css[i:j].strip()
        if j>=n: out.append((pre,None)); break
        if css[j]==';': out.append((pre,None)); i=j+1; continue
        # block
        d=0; k=j; q=None
        while k<n:
            c=css[k]
            if q:
                if c=='\\': k+=2; continue
                if c==q: q=None
            elif c=='\\': k+=2; continue
            elif c in '"\'': q=c
            elif c=='{': d+=1
            elif c=='}':
                d-=1
                if d==0: break
            k+=1
        out.append((pre,css[j+1:k])); i=k+1
    return out
FUNCS=(':not(',':where(',':is(',':has(',':matches(',':-webkit-any(',':-moz-any(')
def strip_not(sel):
    """drops :not(), :where(), :is(), :has() and their lists: names inside them are alternatives or negations,
    so they never decide that a rule can go (keeping a rule too many is always safe)"""
    out=''; i=0
    while i<len(sel):
        fn=next((f for f in FUNCS if sel.startswith(f,i)),None)
        if fn:
            d=0; j=i+len(fn)-1
            while j<len(sel):
                if sel[j]=='\\': j+=2; continue
                if sel[j]=='(': d+=1
                elif sel[j]==')':
                    d-=1
                    if d==0: break
                j+=1
            i=j+1; continue
        if sel[i]=='\\': out+=sel[i:i+2]; i+=2; continue
        out+=sel[i]; i+=1
    return out
CLS=re.compile(r'\.((?:\\.|[A-Za-z0-9_\-\u00a0-\uffff])+)')
def tokens(sel):
    return [re.sub(r'\\(.)',r'\1',m) for m in CLS.findall(strip_not(sel))]
def split_sel(pre):
    parts=[];d=0;cur='';i=0
    while i<len(pre):
        c=pre[i]
        if c=='\\': cur+=pre[i:i+2]; i+=2; continue
        if c in '([': d+=1
        elif c in ')]': d-=1
        if c==',' and d==0: parts.append(cur); cur=''
        else: cur+=c
        i+=1
    parts.append(cur); return [p.strip() for p in parts if p.strip()]
GROUP=('@media','@supports','@layer','@container','@scope','@starting-style','@document')
stats={'kept':0,'dropped':0}
DROPPED=[]  # selectors of the dropped rules, for qa/purge.js
def purge(css,has):
    out=[]
    for pre,blk in split_top(css):
        if blk is None: out.append(pre+';'); continue
        if pre.startswith('@'):
            if pre.startswith(GROUP):
                inner=purge(blk,has)
                if inner.strip() or pre.startswith('@layer') and not inner: 
                    if inner.strip(): out.append(pre+'{'+inner+'}')
                continue
            out.append(pre+'{'+blk+'}'); continue
        sels=split_sel(pre)
        keep=[s for s in sels if all(has(t) for t in tokens(s))]
        if keep: out.append(','.join(keep)+'{'+blk+'}'); stats['kept']+=1
        else: stats['dropped']+=1; DROPPED.extend(sels)
    return ''.join(out)
def prune_keyframes(css,corpus):
    # drop @keyframes whose name is not referenced in any animation in the css or the corpus
    body=re.sub(r'@keyframes\s+[A-Za-z0-9_-]+\s*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}','',css)
    def rep(m):
        name=m.group(1)
        if re.search(r'(?<![A-Za-z0-9_-])'+re.escape(name)+r'(?![A-Za-z0-9_-])',body) or name in corpus: return m.group(0)
        return ''
    return re.sub(r'@keyframes\s+([A-Za-z0-9_-]+)\s*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}',rep,css)

def purge_page(html):
    a = html.index('<style>') + 7; b = html.index('</style>', a)
    corpus = re.sub(r'<style[^>]*>.*?</style>', '', html, flags=re.S)
    corpus = corpus + _html.unescape(corpus)  # class names written with entities in the markup
    css = prune_keyframes(purge(html[a:b], lambda t: t in corpus), corpus)
    return html[:a] + css + html[b:]
