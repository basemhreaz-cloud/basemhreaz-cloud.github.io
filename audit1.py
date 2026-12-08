import re, glob, os, html, json
from html.parser import HTMLParser
from collections import Counter, defaultdict

PAGES = sorted(glob.glob("*.html")) + sorted(glob.glob("en/*.html"))
PAGES = [p for p in PAGES if p != "google8e482da0b7d6280d.html"]

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]; self.heads=[]; self.imgs=[]; self.as_=[]; self.labels=[]
        self.cur_h=None; self.cur_h_txt=""; self.buttons=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if a.get("id"): self.ids.append(a["id"])
        if tag in ("h1","h2","h3","h4","h5","h6"):
            self.cur_h=tag; self.cur_h_txt=""
        if tag=="img": self.imgs.append(a)
        if tag=="a": self.as_.append(a)
        if tag=="button": self.buttons.append(a)
    def handle_endtag(self, tag):
        if tag==self.cur_h:
            self.heads.append((tag, re.sub(r"\s+"," ",self.cur_h_txt).strip()[:70]))
            self.cur_h=None
    def handle_data(self, d):
        if self.cur_h: self.cur_h_txt += d

report=defaultdict(list)
for f in PAGES:
    s=open(f,encoding="utf-8").read()
    a=Audit(); a.feed(s)
    # duplicate ids
    dup=[i for i,c in Counter(a.ids).items() if c>1]
    if dup: report["dup_ids"].append((f,dup))
    # heading structure
    hs=[t for t,_ in a.heads]
    h1=hs.count("h1")
    if h1!=1: report["h1_count"].append((f,h1))
    # skip levels
    order={"h1":1,"h2":2,"h3":3,"h4":4,"h5":5,"h6":6}
    prev=0
    for t,txt in a.heads:
        lvl=order[t]
        if prev and lvl>prev+1: report["heading_skip"].append((f,prev,t,txt))
        prev=lvl
    # empty headings
    for t,txt in a.heads:
        if not txt: report["empty_heading"].append((f,t))
    # images
    for im in a.imgs:
        if "alt" not in im: report["img_no_alt"].append((f, im.get("src","?")[:50]))
        if not im.get("width") or not im.get("height"): report["img_no_dims"].append((f, im.get("src","?")[:50]))
    # anchors
    for an in a.as_:
        if "href" not in an: report["anchor_no_href"].append((f, str(an)[:60]))
        h=an.get("href","")
        if h.startswith("javascript"): report["js_href"].append((f,h[:40]))
        if h=="#": report["hash_href"].append((f,))
        if an.get("target")=="_blank" and "noopener" not in (an.get("rel") or ""): report["blank_noopener"].append((f,h[:40]))
    # meta
    t=re.search(r"<title>(.*?)</title>",s,re.S)
    title=html.unescape(t.group(1)) if t else ""
    d=re.search(r'<meta name="description" content="(.*?)">',s)
    desc=html.unescape(d.group(1)) if d else ""
    if not title: report["no_title"].append((f,))
    elif len(title)>70: report["long_title"].append((f,len(title),title[:80]))
    if not desc: report["no_desc"].append((f,))
    elif not (110<=len(desc)<=175): report["desc_len"].append((f,len(desc)))
    can=re.search(r'<link rel="canonical" href="([^"]+)"',s)
    if not can: report["no_canonical"].append((f,))
    # inline styles / deprecated
    if "style=" in s: report["inline_style"].append((f, s.count("style=")))
    # empty links text
    for an in a.as_:
        pass

for k,v in report.items():
    print(f"\n## {k} ({len(v)})")
    for row in v[:12]: print("  ", row)
