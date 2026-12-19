"""Shared shell for the Mr. Basem Hreaz hub site."""
import json, os, re

BASE = "https://basemhreaz-cloud.github.io"

def wa(text=""):
    """WhatsApp link with a prefilled message, so the chat never opens empty."""
    from urllib.parse import quote
    return WA + ("?text=" + quote(text) if text else "")

CTA_WA = {
    "ar": "السلام عليكم مستر باسم، عايز أعرف تفاصيل الحصص والكتب.",
    "en": "Hello Mr. Basem, I would like to know about the lessons and the books.",
}
FOOT_WA = {
    "ar": "السلام عليكم مستر باسم، جايب من موقع ENGLISH SAVANT.",
    "en": "Hello Mr. Basem, I am coming from the ENGLISH SAVANT website.",
}
BOOKS = BASE + "/foundation-books/"
WA = "https://wa.me/201156176205"
WA_GROUP = "https://chat.whatsapp.com/D1CvIcqPdeSCn4QCreC4QY"
FB = "https://www.facebook.com/mrbasemhreaz"
IG = "https://www.instagram.com/mr.basemhreaz/"
TT = "https://www.tiktok.com/@mr.basemhreaz"
YT = "https://www.youtube.com/@EnglishSavantEG"
SOCIAL = [("whatsapp", WA), ("facebook", FB), ("instagram", IG), ("tiktok", TT), ("youtube", YT)]

# Social accounts for the books brand, shown as tiles in the contact row next
# to his own. Each entry is (profile url, handle under the icon). A tile only
# appears once its url is filled in.
BOOKS_SOCIAL = {
    # the Page has no username yet, so its tile shows no handle line
    "facebook": ("https://www.facebook.com/profile.php?id=61597220315074", ""),
    "instagram": ("https://www.instagram.com/englishsavantbooks/", "@englishsavantbooks"),
}

PAGES = {
    "home":     {"ar": "/hub/",            "en": "/en/",                "file_ar": "index.html",    "file_en": "en/index.html"},
    "books":    {"ar": "/books.html",     "en": "/en/books.html",      "file_ar": "books.html",    "file_en": "en/books.html"},
    "platform": {"ar": "/platform.html",  "en": "/en/platform.html",   "file_ar": "platform.html", "file_en": "en/platform.html"},
    "notes":    {"ar": "/notes.html",                                            "file_ar": "notes.html"},
    "explain":  {"ar": "/explanation.html",                                      "file_ar": "explanation.html"},
    "kg":       {"ar": "/kg.html",                                               "file_ar": "kg.html"},
    "phonics":  {"ar": "/phonics.html",                                          "file_ar": "phonics.html"},
    "book_guide": {"ar": "/foundation-book-guide.html",                            "file_ar": "foundation-book-guide.html"},
    # intent pages: reached from the Arabic footer (FOOTER_MORE_AR), not the menu
    "who":       {"ar": "/mister-basem.html",          "file_ar": "mister-basem.html"},
    "who_full":  {"ar": "/mister-basem-hreaz.html",    "file_ar": "mister-basem-hreaz.html"},
    "teacher":   {"ar": "/english-teacher.html",       "file_ar": "english-teacher.html"},
    "explainer": {"ar": "/english-explanation.html",   "file_ar": "english-explanation.html"},
    "foundation":{"ar": "/foundation-english.html",    "file_ar": "foundation-english.html"},
    "primary":   {"ar": "/primary-english.html",       "file_ar": "primary-english.html"},
    "practice":  {"ar": "/primary-practice.html",      "file_ar": "primary-practice.html"},
    "lesson":    {"ar": "/lesson-explanation.html",    "file_ar": "lesson-explanation.html"},
    "his_books": {"ar": "/mr-basem-books.html", "file_ar": "mr-basem-books.html"},
    # ملخص انجليزي cluster: one page per grade, only grades with real material
    # purchase-intent cluster: prices and buying
    "buy_prices": {"ar": "/books-prices.html",   "file_ar": "books-prices.html"},
    "buy_sale":   {"ar": "/books-for-sale.html", "file_ar": "books-for-sale.html"},
    "les_g1": {"ar": "/lessons-english-g1.html", "file_ar": "lessons-english-g1.html"},
    "les_g2": {"ar": "/lessons-english-g2.html", "file_ar": "lessons-english-g2.html"},
    "les_g3": {"ar": "/lessons-english-g3.html", "file_ar": "lessons-english-g3.html"},
    "les_g4": {"ar": "/lessons-english-g4.html", "file_ar": "lessons-english-g4.html"},
    "les_g5": {"ar": "/lessons-english-g5.html", "file_ar": "lessons-english-g5.html"},
    "les_g6": {"ar": "/lessons-english-g6.html", "file_ar": "lessons-english-g6.html"},
    "sum_g1":    {"ar": "/summary-english-g1.html",    "file_ar": "summary-english-g1.html"},
    "sum_g2":    {"ar": "/summary-english-g2.html",    "file_ar": "summary-english-g2.html"},
    "sum_g3":    {"ar": "/summary-english-g3.html",    "file_ar": "summary-english-g3.html"},
    "sum_g4":    {"ar": "/summary-english-g4.html",    "file_ar": "summary-english-g4.html"},
    "sum_g5":    {"ar": "/summary-english-g5.html",    "file_ar": "summary-english-g5.html"},
    "sum_g6":    {"ar": "/summary-english-g6.html",    "file_ar": "summary-english-g6.html"},
}

NAV = {
    "ar": [("home", "الرئيسية"), ("platform", "المنصة"), ("books", "الكتب")],
    "en": [("home", "Home"), ("platform", "Platform"), ("books", "Books")],
}

# Footer-only links on Arabic pages. The header menu keeps NAV as it is; these
# five pages used to be reachable from nowhere at all, which left them out of
# the crawl graph even though they are the pages that answer the searches.
FOOTER_MORE_AR = [("foundation", "تأسيس من الصفر"), ("his_books", "كتب مستر باسم"),
                  ("teacher", "مدرس إنجليزي"), ("lesson", "شرح الدروس"),
                  ("practice", "تدريبات ابتدائي"), ("who_full", "مستر باسم حريز"),
                  ("phonics", "فونكس للأطفال")]

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

HEAD_JS = """<script>document.documentElement.className+=' js';window.__rvT=setTimeout(function(){document.documentElement.classList.add('reveal-fallback');},1200);</script>"""

INTRO_JS = """<script>
(function(){
  var d=document,b=d.body;
  if(!b) return;
  try{ if(sessionStorage.getItem('es-intro-seen')) return; sessionStorage.setItem('es-intro-seen','1'); }catch(e){ return; }
  if(!window.matchMedia||window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var el=d.createElement('div');
  el.className='intro'; el.setAttribute('aria-hidden','true');
  el.innerHTML='<div class="intro-in"><img class="intro-badge" src="/assets/mark.webp" alt="" width="240" height="118" decoding="async"><img class="intro-mark" src="/assets/logo-ar-black.webp" alt="" width="470" height="480" decoding="async"><span class="intro-bar"><i></i></span></div>';
  b.appendChild(el);
  var t0=Date.now(),done=false;
  function go(){
    if(done) return; done=true;
    var wait=Math.max(0,430-(Date.now()-t0));
    setTimeout(function(){
      el.classList.add('is-done');
      setTimeout(function(){ if(el.parentNode) el.parentNode.removeChild(el); },520);
    },wait);
  }
  if(d.readyState==='complete') go();
  else window.addEventListener('load',go,{once:true});
  setTimeout(go,1200);
})();
</script>"""

MOTION_JS = """<script>
(function(){
  var root=document.documentElement;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(window.__rvT) clearTimeout(window.__rvT);
  var items=[].slice.call(document.querySelectorAll('.rv, .faq details'));
  var fired=false;
  if(reduce||!('IntersectionObserver' in window)){
    root.classList.add('reveal-fallback');
  } else {
    items.forEach(function(el){
      var p=el.parentNode;
      if(p&&p.children&&p.children.length>1){
        var i=[].indexOf.call(p.children,el);
        if(i>0) el.style.setProperty('--d',Math.min(i,6)*70+'ms');
      }
    });
    var io=new IntersectionObserver(function(list){
      for(var i=0;i<list.length;i++){
        fired=true;
        if(list[i].isIntersecting){ list[i].target.classList.add('is-in'); io.unobserve(list[i].target); }
      }
    },{rootMargin:'0px 0px -6% 0px',threshold:0.06});
    items.forEach(function(el){ io.observe(el); });
    setTimeout(function(){ if(!fired) root.classList.add('reveal-fallback'); },2500);
  }
  var frame=document.querySelector('.hero-frame');
  if(frame&&!reduce&&window.matchMedia&&window.matchMedia('(min-width:861px)').matches){
    root.setAttribute('data-parallax','on');
    var pic=frame.querySelector('picture'), tick=false;
    var upd=function(){
      tick=false;
      var r=frame.getBoundingClientRect();
      if(r.bottom<-200||r.top>window.innerHeight+200) return;
      var p=(r.top+r.height/2-window.innerHeight/2)/Math.max(1,window.innerHeight);
      var y=Math.max(-13,Math.min(13,-p*20)).toFixed(1);
      var tr='translate3d(0,'+y+'px,0) scale(1.035)';
      if(pic) pic.style.transform=tr;
    };
    var onScroll=function(){ if(!tick){ tick=true; requestAnimationFrame(upd); } };
    window.addEventListener('scroll',onScroll,{passive:true});
    window.addEventListener('resize',onScroll,{passive:true});
    upd();
  }
})();
</script>"""

STROKE = {
    "monitor": '<rect x="2.8" y="4.2" width="18.4" height="12" rx="2.6"/><path d="M8.5 20h7M12 16.4V20"/>',
    "book": '<path d="M4.9 4.7c0-1.2 1-2.2 2.2-2.2h12v17.7H7.1c-1.2 0-2.2 1-2.2 2.2z"/><path d="M4.9 4.7v17.7"/>',
    "chat": '<path d="M20.4 12.3c0 3.9-3.8 7-8.4 7-1 0-2-.15-2.9-.42L4.2 20.4l1.6-3.7a6.6 6.6 0 0 1-2-4.4c0-3.9 3.7-7 8.3-7s8.3 3.1 8.3 7z"/>',
    "test": '<rect x="4.6" y="3.4" width="14.8" height="17.2" rx="2.4"/><path d="M8.4 9h7.2M8.4 13h7.2M8.4 17h4.2"/>',
    "library": '<rect x="3.4" y="4.6" width="5.2" height="14.8" rx="1.4"/><rect x="10.1" y="4.6" width="5.2" height="14.8" rx="1.4"/><rect x="16.8" y="4.6" width="3.8" height="14.8" rx="1.4"/>',
    "trophy": '<path d="M8 4h8v4.4a4 4 0 0 1-8 0z"/><path d="M8 5.5H5.4V7a3.4 3.4 0 0 0 3 3.3M16 5.5h2.6V7a3.4 3.4 0 0 1-3 3.3"/><path d="M12 12.6v4.4M8.6 20.2h6.8"/>',
    "video": '<rect x="2.8" y="4.6" width="18.4" height="14.8" rx="2.6"/><path d="M10.2 9.4l4.6 2.6-4.6 2.6z"/>',
    "arrow": '<path d="M4.6 12h14M12.4 6.2l6 5.8-6 5.8"/>',
}


def brand_icon(name):
    """Inline the official brand glyph from the simple-icons file, coloured by CSS."""
    p = os.path.join(ASSETS, name + ".svg")
    d = re.search(r'<path d="([^"]+)"', open(p, encoding="utf-8").read()).group(1)
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="%s"/></svg>' % d


def stroke_icon(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % STROKE[name])


def font_url(name):
    """Preload URL for a font file, cache-busted with its content hash."""
    import json as _json
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    try:
        with open(os.path.join(root, "fonts", "versions.json"), encoding="utf-8") as f:
            v = _json.load(f).get(name)
    except Exception:
        v = None
    return "/fonts/" + name + (("?v=" + v) if v else "")


EXTRA_HEAD = {
    # The hero note wraps to two lines and the flex bullet centred on the row,
    # so it hung between them like a stray dot. Pin it to the first line.
    "home": """<style>
/* The hero note wraps to two lines and the flex bullet centred on the row,
   so it hung between them like a stray dot. Pin it to the first line. */
.hero-note{align-items:flex-start}
.hero-note::before{margin-top:.55em}
</style>
""",
    # The unit rows on this page wrap to two lines. The flex arrow was centred on
    # the whole row, so it hung between the lines; align it to the first line.
    "primary": """<style>
/* The unit rows on this page wrap to two lines. The flex arrow was centred on
   the whole row, so it hung between the lines; align it to the first line. */
.link{align-items:flex-start}
.link::after{margin-top:3px}
</style>
""",
}


def head(lang, page, title, desc, jsonld, extra=""):
    p = PAGES[page]
    canon = BASE + p.get("canon", p[lang])
    ar_url = BASE + p.get("canon", p["ar"])
    en_url = (BASE + p["en"]) if "en" in p else None
    alts = f'<link rel="alternate" hreflang="ar" href="{ar_url}">\n'
    if en_url:
        alts += f'<link rel="alternate" hreflang="en" href="{en_url}">\n'
    alts += f'<link rel="alternate" hreflang="x-default" href="{ar_url}">\n' 
    css = "/style.css" if lang == "ar" else "/style.css"
    og_locale = "ar_EG" if lang == "ar" else "en_US"
    alt = "العربية" if lang == "en" else "English"
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="Mr. Basem Hreaz">
<meta name="theme-color" content="#fff3e8">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="ENGLISH SAVANT">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/assets/og-portrait-1200x630.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{'مستر باسم حريز، مدرس إنجليزي' if lang == 'ar' else 'Mr. Basem Hreaz, English teacher'}">
<meta name="twitter:image" content="{BASE}/assets/og-portrait-1200x630.jpg">
<meta name="twitter:image:alt" content="{'مستر باسم حريز، مدرس إنجليزي' if lang == 'ar' else 'Mr. Basem Hreaz, English teacher'}">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'ar' else 'ar_EG'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon-96.png" sizes="96x96">
<link rel="icon" href="/favicon-64.png" sizes="64x64">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="{font_url('es-ibm-plex-sans-arabic-400.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{font_url('es-ibm-plex-sans-arabic-700.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}">
<script type="application/ld+json">
{jsonld}
</script>
{HEAD_JS}
{extra}</head>
<body>
{INTRO_JS}
<a class="skip" href="#main">{'تخطَّ إلى المحتوى' if lang == 'ar' else 'Skip to content'}</a>
"""


def header(lang, page):
    other = PAGES[page].get("en" if lang == "ar" else "ar") or PAGES["home"]["en" if lang == "ar" else "ar"]
    other_lang = "en" if lang == "ar" else "ar"
    label = "EN" if lang == "ar" else "العربية"
    aria = "Switch to English" if lang == "ar" else "التبديل إلى العربية"
    sub = "English with a Genius Mindset" if lang == "ar" else "English with a Genius Mindset"
    items = []
    for key, text in NAV[lang]:
        cur = ' aria-current="page"' if key == page else ""
        items.append(f'<li><a href="{PAGES[key][lang]}"{cur}><span>{text}</span><svg class="menu-arrow" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>')
    inline_items = []
    for key, text in NAV[lang]:
        cur = ' aria-current="page"' if key == page else ""
        inline_items.append('<li><a href="%s"%s>%s</a></li>' % (PAGES[key][lang], cur, text))
    inline_items = "".join(inline_items)
    nav_label = "قائمة الموقع" if lang == "ar" else "Site menu"
    menu_word = "القائمة" if lang == "ar" else "Menu"
    nav_aria = "التنقل" if lang == "ar" else "Navigation"
    return f"""<header class="topbar">
  <div class="wrap">
    <div class="bar">
      <a class="brand" href="{PAGES['home'][lang]}" aria-label="ENGLISH SAVANT — {'مستر باسم حريز' if lang == 'ar' else 'Mr. Basem Hreaz'}">
        <img class="badge" src="/assets/mark.webp" alt="ENGLISH SAVANT" width="240" height="118">
        <span class="brand-txt" lang="en" dir="ltr"><span class="brand-name">ENGLISH SAVANT</span><span class="brand-sub">{sub}</span></span>
        <img class="mark" src="/assets/logo-ar-black.webp" alt="{'مستر باسم حريز' if lang == 'ar' else 'Mr. Basem Hreaz'}" width="470" height="480">
      </a>
      <nav class="topnav" aria-label="{nav_aria}">
        <ul class="nav-inline">{inline_items}</ul>
        <a class="lang-btn" href="{other}" hreflang="{other_lang}" lang="{other_lang}" aria-label="{aria}">{label}</a>
        <button class="menu-btn" type="button" id="menu-btn" aria-label="{'القائمة' if lang == 'ar' else 'Menu'}" aria-expanded="false" aria-controls="site-menu" aria-haspopup="dialog">
          <span class="menu-ico" aria-hidden="true"><span></span><span></span><span></span></span>
          <span class="menu-txt">{menu_word}</span>
        </button>
      </nav>
    </div>
  </div>
  <div class="menu-scrim" id="menu-scrim" hidden></div>
  <div class="menu-panel" id="site-menu" role="dialog" aria-modal="true" aria-label="{nav_label}" hidden>
    <p class="menu-head">{nav_label}<button type="button" class="menu-close" id="menu-close" aria-label="{'إغلاق' if lang == 'ar' else 'Close'}"><span aria-hidden="true">✕</span></button></p>
    <ul class="menu-list">{''.join(items)}</ul>
  </div>
</header>
"""


def cta_band(lang, heading, text, button):
    return f"""  <section class="sec">
    <div class="wrap">
      <div class="cta-band">
        <div class="cta-marks">
          <img class="mark" src="/assets/logo-ar-white.webp" alt="" width="470" height="480" loading="lazy" decoding="async">
          <img class="badge" src="/assets/mark.webp" alt="ENGLISH SAVANT" width="120" height="59" loading="lazy" decoding="async">
        </div>
        <div>
          <h2>{heading}</h2>
          <p>{text}</p>
        </div>
        <a class="btn btn-peach" href="{wa(CTA_WA[lang])}" target="_blank" rel="noopener">{button}</a>
      </div>
    </div>
  </section>
"""


def footer(lang, page):
    if lang == "ar":
        tag = "English with a Genius Mindset."
        pages_h = "الصفحات"
        contact_h = "التواصل"
        addr = "قراجة، كفر صقر، الشرقية، مصر"
        copy = "© 2026 ENGLISH SAVANT · كل الحقوق محفوظة"
        made = "مستر باسم حريز — مدرس لغة إنجليزية"
        wa_txt = 'واتساب · <span dir="ltr">01156176205</span>'
        group_label = "انضم لجروب الواتساب"
    else:
        tag = "English with a Genius Mindset."
        pages_h = "Pages"
        contact_h = "Contact"
        addr = "Qaraga, Kafr Saqr, Sharqia, Egypt"
        copy = "© 2026 ENGLISH SAVANT · All rights reserved"
        made = "Mr. Basem Hreaz — English teacher"
        wa_txt = 'WhatsApp · <span dir="ltr">01156176205</span>'
        group_label = "Join the WhatsApp group"
    links = "".join(f'<a href="{PAGES[k][lang]}">{t}</a>' for k, t in NAV[lang])
    if lang == "ar":
        links += '<a href="/hub/">الصفحة الرئيسية</a>'
        links += "".join(f'<a href="{PAGES[k]["ar"]}">{t}</a>' for k, t in FOOTER_MORE_AR)
        # كلمة البحث الحقيقية كنص لينك في فوتر كل صفحة عربي
        links += '<a href="/kutub-taasis-english.html">كتاب إنجليزي للتأسيس</a>'
    else:
        links += '<a href="/kutub-taasis-english.html" lang="ar" hreflang="ar">كتاب إنجليزي للتأسيس</a>'
    LBL = {"whatsapp": "WhatsApp", "facebook": "Facebook", "instagram": "Instagram", "tiktok": "TikTok", "youtube": "YouTube"}
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" lang="en">{LBL[n]}</a>'
                  for n, u in SOCIAL if n != "whatsapp")
    return f"""<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <div class="foot-brand">
          <img src="/assets/logo-ar-black.webp" alt="{'مستر باسم حريز' if lang == 'ar' else 'Mr. Basem Hreaz'}" width="470" height="480" loading="lazy" decoding="async">
          <span lang="en"><strong lang="en">ENGLISH SAVANT</strong><span lang="en"><bdi dir="ltr">{tag}</bdi></span></span>
        </div>
        <p>{made}</p>
      </div>
      <div>
        <h2>{pages_h}</h2>
        <div class="foot-links">{links}</div>
      </div>
      <div>
        <h2>{contact_h}</h2>
        <div class="foot-links">
          <a class="foot-group" href="{WA_GROUP}" target="_blank" rel="noopener"><span class="foot-group-ico">{brand_icon('whatsapp')}</span>{group_label}</a>
          <a href="{wa(FOOT_WA[lang])}" target="_blank" rel="noopener">{wa_txt}</a>
          {soc}
          <span class="foot-addr">{addr}</span>
        </div>
      </div>
    </div>
    <div class="foot-copy"><span dir="ltr">{copy}</span></div>
  </div>
</footer>
<script>
(function(){{
  var btn=document.getElementById('menu-btn'), panel=document.getElementById('site-menu'), scrim=document.getElementById('menu-scrim');
  if(!btn||!panel||!scrim) return;
  var open=false, lastFocus=null;
  var bg=[document.querySelector('main'),document.querySelector('footer'),document.querySelector('.brand'),document.querySelector('.lang-btn')].filter(Boolean);
  function setOpen(v){{
    open=v;
    btn.setAttribute('aria-expanded', v?'true':'false');
    document.documentElement.classList.toggle('menu-open', v);
    bg.forEach(function(el){{ el.inert=v; }});
    if(v){{
      lastFocus=document.activeElement;
      scrim.hidden=false; panel.hidden=false;
      requestAnimationFrame(function(){{ if(!open) return; scrim.classList.add('is-on'); panel.classList.add('is-on'); }});
      var first=panel.querySelector('a')||panel.querySelector('button');
      if(first) setTimeout(function(){{ first.focus(); }}, 70);
    }} else {{
      scrim.classList.remove('is-on'); panel.classList.remove('is-on');
      setTimeout(function(){{ if(!open){{ scrim.hidden=true; panel.hidden=true; }} }}, 280);
      if(lastFocus&&lastFocus.focus) lastFocus.focus();
    }}
  }}
  btn.addEventListener('click', function(){{ setOpen(!open); }});
  var closeBtn=document.getElementById('menu-close');
  if(closeBtn) closeBtn.addEventListener('click', function(){{ setOpen(false); }});
  scrim.addEventListener('click', function(){{ setOpen(false); }});
  panel.addEventListener('click', function(e){{ if(e.target.closest('a')) setOpen(false); }});
  document.addEventListener('keydown', function(e){{
    if(!open) return;
    if(e.key==='Escape'||e.key==='Esc'){{ e.preventDefault(); setOpen(false); return; }}
    if(e.key==='Tab'){{
      var f=panel.querySelectorAll('a,button'); if(!f.length) return;
      var first=f[0], last=f[f.length-1];
      if(!panel.contains(document.activeElement)){{ e.preventDefault(); first.focus(); return; }}
      if(e.shiftKey && document.activeElement===first){{ e.preventDefault(); last.focus(); }}
      else if(!e.shiftKey && document.activeElement===last){{ e.preventDefault(); first.focus(); }}
    }}
  }});
}})();
</script>
{MOTION_JS}
</body>
</html>
"""


def ld(data):
    return json.dumps(data, ensure_ascii=False, indent=1)


def person_org():
    person = {
        "@type": "Person",
        "@id": BASE + "/#person",
        "name": "مستر باسم حريز",
        "alternateName": ["باسم حريز", "Mr. Basem Hreaz", "Basem Hreaz", "مستر باسم", "مستر باسم حرز"],
        "jobTitle": "English teacher",
        "description": "مدرس لغة إنجليزية مصري وصاحب ENGLISH SAVANT: تأسيس وابتدائي وإعدادي على المناهج المصرية، وكمان كبار المبتدئين.",
        "url": BASE + "/",
        "image": {"@type": "ImageObject", "url": BASE + "/assets/og-portrait-1200x630.jpg",
                  "width": 1200, "height": 630,
                  "caption": "مستر باسم حريز، مدرس إنجليزي"},
        "thumbnailUrl": BASE + "/assets/portrait-square-760.webp",
        "areaServed": {"@type": "Country", "name": "Egypt"},
        "worksFor": {"@id": BASE + "/#organization"},
        "knowsLanguage": ["ar", "en"],
        "address": {"@type": "PostalAddress", "addressLocality": "كفر صقر",
                    "addressRegion": "الشرقية", "addressCountry": "EG"},
        "sameAs": [FB, IG, TT, YT],
    }
    org = {
        "@type": "EducationalOrganization",
        "@id": BASE + "/#organization",
        "name": "ENGLISH SAVANT",
        "alternateName": ["English Savant"],
        "slogan": "English with a Genius Mindset",
        "foundingDate": "2022",
        "url": BASE + "/",
        "logo": BASE + "/assets/mark.webp",
        "image": BASE + "/assets/og-portrait-1200x630.jpg",
        "description": "منصة تعليمية وكتب تأسيس لغة إنجليزية من إعداد مستر باسم حريز.",
        "founder": {"@id": BASE + "/#person"},
        "address": {"@type": "PostalAddress", "addressLocality": "كفر صقر",
                    "addressRegion": "الشرقية", "addressCountry": "EG"},
        "areaServed": {"@type": "Country", "name": "Egypt"},
        "sameAs": [FB, IG, TT, YT] + [v[0] for v in BOOKS_SOCIAL.values()],
    }
    return person, org


def web_page(lang, page, name, desc):
    return {
        "@type": "WebPage",
        "@id": BASE + PAGES[page][lang] + "#webpage",
        "url": BASE + PAGES[page][lang],
        "name": name,
        "description": desc,
        "inLanguage": "ar" if lang == "ar" else "en",
        "isPartOf": {"@id": BASE + "/#website"},
    }


def breadcrumb(lang, page, name):
    items = [{"@type": "ListItem", "position": 1,
              "name": "الرئيسية" if lang == "ar" else "Home", "item": BASE + PAGES["home"][lang]}]
    if page != "home":
        items.append({"@type": "ListItem", "position": 2, "name": name,
                      "item": BASE + PAGES[page][lang]})
    return {"@type": "BreadcrumbList", "itemListElement": items}
