import os,re,sys,glob
from html.parser import HTMLParser
ROOT=os.path.dirname(os.path.abspath(__file__))
pages=[p for p in glob.glob(os.path.join(ROOT,'**','*.html'),recursive=True)]
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.stack=[];s.f=[];s.ids={};s.imgs=[];s.links=[];s.h=[];s.a_depth=0;s.blank=[]
    def handle_starttag(s,t,a):
        d=dict(a)
        if t in ('img','br','meta','link','input','hr','source','area','col','embed','param','track','wbr'): pass
        else: s.stack.append(t)
        if t=='a':
            s.a_depth+=1
            if s.a_depth>1: s.f.append('nested <a>')
            s.links.append(d.get('href',''))
            if d.get('target')=='_blank' and 'noopener' not in (d.get('rel') or ''): s.f.append('target=_blank without noopener: '+d.get('href','')[:60])
        if t=='img':
            s.imgs.append((d.get('src',''),d.get('alt'),d.get('width'),d.get('height')))
            if d.get('alt') is None: s.f.append('img without alt: '+d.get('src',''))
            if not d.get('width') or not d.get('height'): s.f.append('img without w/h: '+d.get('src',''))
        if d.get('id'):
            if d['id'] in s.ids: s.f.append('duplicate id: '+d['id'])
            s.ids[d['id']]=1
        if t in ('h1','h2','h3','h4','h5','h6'): s.h.append(int(t[1]))
    def handle_endtag(s,t):
        if t=='a': s.a_depth=max(0,s.a_depth-1)
        if s.stack and t in s.stack:
            while s.stack:
                x=s.stack.pop()
                if x==t: break
for f in sorted(pages):
    if 'google8e482da0b7d6280d' in f: continue
    rel=os.path.relpath(f,ROOT)
    p=P(); src=open(f,encoding='utf-8').read(); p.feed(src)
    issues=list(p.f)
    if p.h.count(1)!=1: issues.append('h1 count=%d'%p.h.count(1))
    for i in range(1,len(p.h)):
        if p.h[i]>p.h[i-1]+1: issues.append('heading jump h%d->h%d'%(p.h[i-1],p.h[i]));break
    for href in p.links:
        if not href or href=='#': issues.append('empty href');break
    for src_,alt,w,h in p.imgs:
        if src_.startswith('/') and not os.path.exists(os.path.join(ROOT,src_.lstrip('/'))):
            issues.append('missing image: '+src_)
    for href in p.links:
        if href.startswith('/') and not href.startswith('//'):
            path=href.split('#')[0].split('?')[0]
            if path.endswith('/'): path+='index.html'
            if path and not os.path.exists(os.path.join(ROOT,path.lstrip('/'))):
                issues.append('dead internal link: '+href)
    # arabic-indic digits in phone-like run
    if re.search(r'[٠-٩]{8,}',src): issues.append('arabic-indic digit run >=8')
    t=re.search(r'<title>(.*?)</title>',src,re.S)
    ti=t.group(1) if t else ''
    if len(ti)>70: issues.append('title %d chars'%len(ti))
    d=re.search(r'<meta name="description" content="(.*?)"',src,re.S)
    de=d.group(1) if d else ''
    if not de: issues.append('no description')
    elif len(de)>165: issues.append('description %d chars'%len(de))
    if issues:
        print('##',rel)
        for i in dict.fromkeys(issues): print('   -',i)
