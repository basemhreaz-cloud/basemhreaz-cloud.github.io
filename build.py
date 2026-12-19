"""Build the Mr. Basem Hreaz hub site."""
import os, sys, re, datetime, glob, json, html, hashlib, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/gen")

from shared import BASE, PAGES, ld, person_org, web_page, breadcrumb, head, header, footer, cta_band, BOOKS, wa, EXTRA_HEAD, FB, IG, TT, YT
from home import HOME
from books import BOOKS_PAGE, BOOKS_AR, BOOKS_EN
from platform import PLATFORM_PAGE
from notes import NOTES, EXPLAIN, KG, PHONICS
from book_guide import BOOK_GUIDE, FOUNDATION_BOOKS
from guides import GUIDES
from buy import PRICES_PAGE, SALE_PAGE
from summaries import LESSONS_PAGES
from summaries import SUMMARY_G1, SUMMARY_G2, SUMMARY_G3, SUMMARY_G4, SUMMARY_G5, SUMMARY_G6

CONTENT = {"home": HOME, "books": BOOKS_PAGE, "platform": PLATFORM_PAGE,
           "notes": NOTES, "explain": EXPLAIN, "kg": KG, "phonics": PHONICS,
           "book_guide": BOOK_GUIDE}
CONTENT.update(GUIDES)
CONTENT.update({"buy_prices": PRICES_PAGE, "buy_sale": SALE_PAGE})
CONTENT.update({f"les_g{g}": LESSONS_PAGES[f"g{g}"] for g in range(1, 7)})
CONTENT.update({"sum_g1": SUMMARY_G1, "sum_g2": SUMMARY_G2, "sum_g3": SUMMARY_G3,
                "sum_g4": SUMMARY_G4, "sum_g5": SUMMARY_G5, "sum_g6": SUMMARY_G6})
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-08"

# cards and section heads that fade/slide in on scroll (see style.css)
RV_TOKENS = {"sec-head", "door", "tile", "path", "panel", "book", "feature", "step", "cta-band", "group-cta"}



def _charset():
    """Every character the site can render: built pages plus the copy sources."""
    chars = set()
    for pat in ("*.html", "en/*.html", "gen/*.py", "build.py"):
        for f in glob.glob(os.path.join(OUT, pat)):
            txt = open(f, encoding="utf-8").read()
            txt = re.sub(r"<script.*?</script>", " ", txt, flags=re.S)
            txt = re.sub(r"<style.*?</style>", " ", txt, flags=re.S)
            txt = re.sub(r"<[^>]+>", " ", txt)
            chars |= set(html.unescape(txt))
    chars = {c for c in chars if ord(c) > 31}
    chars |= {chr(i) for i in range(32, 127)}
    return "".join(sorted(chars))


def subset_fonts():
    """Subset the webfonts to the characters the site uses, and cache-bust their URLs."""
    src, dst = os.path.join(OUT, "fonts-src"), os.path.join(OUT, "fonts")
    if not os.path.isdir(src):
        print("no fonts-src, fonts left alone")
        return
    try:
        import fontTools.subset  # noqa: F401
    except Exception:
        print("fontTools missing, fonts left alone")
        return
    tfile = os.path.join(OUT, ".charset.txt")
    with open(tfile, "w", encoding="utf-8") as f:
        f.write(_charset())
    versions, failed = {}, []
    for name in sorted(os.listdir(src)):
        if not name.endswith(".woff2"):
            continue
        out = os.path.join(dst, name)
        r = subprocess.run([sys.executable, "-m", "fontTools.subset", os.path.join(src, name),
                            "--output-file=" + out, "--flavor=woff2", "--layout-features=*",
                            "--text-file=" + tfile], capture_output=True)
        if r.returncode:
            print("subset failed", name, r.stderr.decode()[:200])
            failed.append(name)
            continue
        with open(out, "rb") as f:
            versions[name] = hashlib.md5(f.read()).hexdigest()[:8]
    if failed or not versions:
        # A partial run is worse than none: it would record versions for a few
        # fonts and rewrite the stylesheet with the rest stripped. Leave the
        # recorded versions and style.css exactly as they are.
        print("subset incomplete (%d failed), fonts left alone" % len(failed))
        return
    with open(os.path.join(dst, "versions.json"), "w", encoding="utf-8") as f:
        json.dump(versions, f, indent=1)

    def fix(m):
        name = m.group(1)
        v = versions.get(name)
        return "url('fonts/%s%s')" % (name, ("?v=" + v) if v else "")

    css_path = os.path.join(OUT, "style.css")
    css = open(css_path, encoding="utf-8").read()
    css = re.sub(r"url\('fonts/([^'?]+\.woff2)(?:\?v=[0-9a-f]+)?'\)", fix, css)
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css)
    total = sum(os.path.getsize(os.path.join(dst, k)) for k in versions)
    print("fonts subset: %d faces, %d KB total" % (len(versions), total // 1024))


def _css_version():
    import hashlib
    with open(os.path.join(OUT, "style.css"), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def finalize(html, lang="ar"):
    """Versioned asset URLs and a screen-reader cue on new-tab links."""
    v = _css_version()
    html = html.replace('href="/style.css"', 'href="/style.css?v=%s"' % v)
    cue = ' (يفتح في تبويب جديد)' if lang == "ar" else ' (opens in a new tab)'
    def add(m):
        inner = m.group(2)
        # Only real external links get the cue: a nested <a> would make the
        # outer anchor swallow the inner one and break the card.
        if 'sr-only' in inner or '<a' in inner or 'href="http' not in m.group(1):
            return m.group(0)
        return m.group(1) + inner + '<span class="sr-only">%s</span></a>' % cue
    html = re.sub(r'(<a\b[^>]*target="_blank"[^>]*>)(.*?)</a>', add, html, flags=re.S)
    return html


def check_fonts():
    """Stop the build if the font versions went missing."""
    path = os.path.join(OUT, "fonts", "versions.json")
    try:
        with open(path, encoding="utf-8") as f:
            versions = json.load(f)
    except Exception as e:
        raise SystemExit("fonts/versions.json is unreadable (%s). Building now would send every "
                         "font without a cache-buster." % e)
    if not versions:
        raise SystemExit("fonts/versions.json is empty. The font tool is missing or failed, and "
                         "every font link would go out without a cache-buster. Restore it with "
                         "git checkout -- fonts/versions.json, or install the font tool.")
    return "fonts: %d versions" % len(versions)


def check_font_links():
    """No page may ship a font URL without its cache-buster."""
    bad = []
    for pat in ("*.html", "en/*.html"):
        for f in glob.glob(os.path.join(OUT, pat)):
            txt = open(f, encoding="utf-8").read()
            for m in re.finditer(r'/fonts/[^"\']+?\.woff2(?!\?v=)', txt):
                bad.append(os.path.basename(f))
    if bad:
        raise SystemExit("font links without a cache-buster in %d places (%s). Refusing to leave "
                         "a build that quietly drops the font versions."
                         % (len(bad), ", ".join(sorted(set(bad))[:4])))
    return "font links: every one cache-busted"


def add_reveals(html):
    # <!--norv-->...<!--/norv--> keeps hand-written markup exactly as it is:
    # the markers are stripped and nothing inside gets the reveal class.
    kept = []

    def keep(m):
        kept.append(m.group(1))
        return "\x00%d\x00" % (len(kept) - 1)

    html = re.sub(r"<!--norv-->(.*?)<!--/norv-->", keep, html, flags=re.S)

    def fix(m):
        cls = m.group(1)
        toks = cls.split()
        if "rv" not in toks and any(t in RV_TOKENS for t in toks):
            return 'class="%s rv"' % cls
        return m.group(0)
    html = re.sub(r'class="([^"]*)"', fix, html)
    return re.sub("\\x00(\\d+)\\x00", lambda m: kept[int(m.group(1))], html)

CTA = {
    "ar": ("جاهز تبدأ؟",
           "ابعت لي على واتساب وقول لي مرحلة الطالب وهدفه، وأنا أقولك نقطة البداية المناسبة.",
           "كلّم مستر على واتساب"),
    "en": ("Ready to start?",
           "Message me on WhatsApp with the student's stage and goal, and I will tell you the right place to begin.",
           "Message Mr. Basem"),
}

ORG = {
    "ar": "مستر باسم حريز — ENGLISH SAVANT",
    "en": "Mr. Basem Hreaz — ENGLISH SAVANT",
}


DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def books_list(lang):
    rows = BOOKS_AR if lang == "ar" else BOOKS_EN
    items = []
    for i, r in enumerate(rows, 1):
        book = {
            "@type": "Book",
            "name": r[1],
            "alternateName": r[2],
            "url": BOOKS + r[6],
            "image": BASE + "/assets/" + r[5],
            "offers": {"@type": "Offer",
                       "price": r[7],
                       "priceCurrency": "EGP",
                       "availability": "https://schema.org/InStock",
                       "url": BOOKS + r[6]},
            "bookFormat": "https://schema.org/Paperback",
            "inLanguage": "ar" if lang == "ar" else "en",
            "author": {"@id": BASE + "/#person"},
            "publisher": {"@id": BASE + "/#organization"},
        }
        items.append({"@type": "ListItem", "position": i, "item": book})
    return {"@type": "ItemList",
            "@id": BASE + PAGES["books"][lang] + "#books",
            "numberOfItems": len(items),
            "itemListElement": items}


def foundation_books_list():
    """Book schema for the five printed levels, as the store states them."""
    items = []
    for i, b in enumerate(FOUNDATION_BOOKS, 1):
        img, label, ar, en, price = b[0], b[1], b[2], b[3], b[7]
        items.append({"@type": "ListItem", "position": i, "item": {
            "@type": "Book",
            "name": ar,
            "alternateName": en,
            "bookFormat": "https://schema.org/Paperback",
            "inLanguage": "ar",
            "image": BASE + "/assets/" + img,
            "url": BOOKS + "foundation.html",
            "offers": {"@type": "Offer",
                       "price": price,
                       "priceCurrency": "EGP",
                       "availability": "https://schema.org/InStock",
                       "url": BOOKS + "foundation.html"},
            "author": {"@id": BASE + "/#person"},
            "publisher": {"@id": BASE + "/#organization"},
        }})
    return {"@type": "ItemList",
            "@id": BASE + "/foundation-book-guide.html#books",
            "numberOfItems": len(items),
            "itemListElement": items}


REL_TEXT = {
    "ar": {
        "head": "اقرأ كمان",
        "title": "صفحات تخص تأسيس الإنجليزي",
        "items": [
            ("/foundation-book-guide.html", "كتاب إنجليزي للتأسيس", "الخمس كتب بالترتيب: صفحات كل مستوى، ومين يناسبه، وإزاي تطلب."),
            ("/books.html", "كتب تأسيس إنجليزي", "خمس كتب مطبوعة مقاس A4، من الحروف للقواعد."),
            ("/notes.html", "مذكرة تأسيس إنجليزي", "الترتيب الكامل من أول حرف لحد الجملة."),
            ("/explanation.html", "شرح إنجليزي للأطفال", "طريقة الشرح خطوة بخطوة بالعربي."),
            ("/kg.html", "إنجليزي كي جي", "KG1 وKG2: الحروف وأصواتها وكلمات بسيطة."),
            ("/platform.html", "المنصة", "شرح وتدريب واختبارات أونلاين بتصحيح فوري."),
            ("/kutub-taasis-english.html", "دليل اختيار كتاب التأسيس", "إزاي تعرف مستوى طفلك قبل ما تشتري، وأي كتاب يبدأ منه."),
        ],
    },
    "en": {
        "head": "Keep going",
        "title": "More on the English foundation",
        "items": [
            ("/en/books.html", "Foundation books", "Three printed levels: letters, then sounds, then sentences."),
            ("/en/platform.html", "The platform", "Lessons, practice and tests online, marked as you go."),

        ],
    },
}


def related(lang, page):
    t = REL_TEXT[lang]
    own = PAGES[page].get(lang)
    lis = "".join(
        f'\n      <li><a class="link" href="{href}">{name}</a> — {desc}</li>'
        for href, name, desc in t["items"] if href != own)
    return f"""<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">{t['head']}</span><h2>{t['title']}</h2></div>
    <ul>{lis}
    </ul>
  </div>
</section>
"""


def graph(lang, page, name, desc, faq=None, answer=None):
    person, org = person_org()
    if lang == "en":
        person["name"] = "Basem Hreaz"
        person["description"] = ("Egyptian English teacher and founder of ENGLISH SAVANT: foundation, primary and "
                                 "preparatory English on the Egyptian curriculum, and adults starting from zero.")
        person["address"]["addressLocality"] = "Qaraga, Kafr Saqr"
        person["address"]["addressRegion"] = "Sharqia"
        org["description"] = "A learning platform and foundation books for English, by Mr. Basem Hreaz."
        org["alternateName"] = ["English Savant"]
        org["address"]["addressLocality"] = "Qaraga, Kafr Saqr"
        org["address"]["addressRegion"] = "Sharqia"
    website = {
        "@type": "WebSite",
        "@id": BASE + "/#website",
        "url": BASE + "/",
        "name": ORG[lang],
        "alternateName": ORG["ar" if lang == "en" else "en"],
        "inLanguage": ["ar", "en"],
        "publisher": {"@id": BASE + "/#organization"},
    }
    page_node = web_page(lang, page, name, desc)
    if answer:
        page_node["abstract"] = answer
        page_node["speakable"] = {"@type": "SpeakableSpecification", "cssSelector": [".answer"]}
    nodes = [person, org, website, page_node]
    if page != "home":
        nodes.append(breadcrumb(lang, page, name))
    if page == "books":
        nodes.append(books_list(lang))
    if page == "book_guide":
        nodes.append(foundation_books_list())
    if faq:
        nodes.append({
            "@type": "FAQPage",
            "@id": BASE + PAGES[page][lang] + "#faq",
            "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
        })
    return ld({"@context": "https://schema.org", "@graph": nodes})


# Pages that moved: they are kept only as a one-line hop to the real page.
REDIRECTS = {
    "who": "/mister-basem-hreaz.html",
    "explainer": "/explanation.html",
    # the books page now carries the whole series, so this one only points at it
    "his_books": "/books.html",
}

# index.html is hand-written. The build never writes it, and the lock below
# stops a silent regeneration from replacing it.
NOT_GENERATED = {"index.html"}


def redirect_stub(target):
    title = "الصفحة اتنقلت | مستر باسم حريز"
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{BASE}{target}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace('{target}'+location.search+location.hash);</script>
</head>
<body>
<p><a href="{target}">دوس هنا لو ما اتنقلتش لوحدها</a></p>
</body>
</html>
"""


def lock_index():
    """Refuse to go on if the hand-written index.html changed under us."""
    lock = os.path.join(OUT, "index.lock")
    path = os.path.join(OUT, "index.html")
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if not os.path.exists(lock):
        open(lock, "w").write(sha + "  index.html\n")
        return "index.lock written"
    want = open(lock).read().split()[0]
    if sha != want:
        raise SystemExit(
            "index.html changed and it is not generated. If the change is intended, "
            "run: python3 -c \"import hashlib;open('index.lock','w').write("
            "hashlib.sha256(open('index.html','rb').read()).hexdigest()+'  index.html\\n')\"")
    return "index.html matches its lock"


def build_page(lang, page):
    if page in REDIRECTS:
        path = os.path.join(OUT, PAGES[page]["file_" + lang])
        with open(path, "w", encoding="utf-8") as f:
            f.write(redirect_stub(REDIRECTS[page]))
        return path, os.path.getsize(path)
    c = CONTENT[page][lang]
    body = c["body"] + related(lang, page) + cta_band(lang, *CTA[lang]) + "</main>\n"
    html = (head(lang, page, c["title"], c["desc"], graph(lang, page, c["h1"], c["desc"], c.get("faq"), c.get("answer")),
                  extra=EXTRA_HEAD.get(page, ""))
            + header(lang, page) + body + footer(lang, page))
    html = add_reveals(html)
    path = os.path.join(OUT, PAGES[page]["file_" + lang])
    if os.path.basename(path) in NOT_GENERATED:
        print(f"{os.path.basename(path):24} {'left out (hand-written)':>7}")
        return path, 0
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    html = finalize(html, "ar" if "/en/" not in path else "en")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path, len(html.encode())


def sitemap():
    """URL sitemap, built by scanning the .html files on disk.

    generate-sitemap.py skips pages that carry noindex or only redirect, and
    drops duplicates, so a page that must not be indexed never lands here and a
    newly added page is never forgotten. The --check pass afterwards fails the
    build if the file on disk is not exactly what the scan says, so nothing else
    can quietly write a different sitemap.
    """
    gen = os.path.join(OUT, "generate-sitemap.py")
    r = subprocess.run([sys.executable, gen], cwd=OUT, capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode != 0:
        sys.exit("sitemap.xml could not be generated")
    chk = subprocess.run([sys.executable, gen, "--check"], cwd=OUT, capture_output=True, text=True)
    print(chk.stdout.strip() or chk.stderr.strip())
    if chk.returncode != 0:
        sys.exit("sitemap.xml is stale right after generation - something else wrote it")


def image_sitemap():
    """Image sitemap: his portrait on every page, the hero stills and the book covers."""
    OG = BASE + "/assets/og-portrait-1200x630.jpg"

    def entry(loc, title, caption):
        return (f"\n    <image:image>\n      <image:loc>{loc}</image:loc>"
                f"\n      <image:title>{title}</image:title>"
                f"\n      <image:caption>{caption}</image:caption>\n    </image:image>")

    portrait = entry(OG, "مستر باسم حريز، مدرس إنجليزي",
                     "صورة مستر باسم حريز، مدرس لغة إنجليزية وصاحب ENGLISH SAVANT")
    hero = (entry(BASE + "/assets/portrait-4x5-760.webp", "مستر باسم حريز",
                  "مستر باسم حريز، الصورة الرسمية على موقع ENGLISH SAVANT")
            + entry(BASE + "/assets/portrait-square-760.webp", "مستر باسم حريز",
                    "صورة مربعة لمستر باسم حريز، مدرس إنجليزي"))
    covers = (entry(BASE + "/assets/cover-l1-420.webp", "كتاب تأسيس الحروف",
                    "المستوى الأول: الحروف من A لـ Z")
              + entry(BASE + "/assets/cover-l2-420.webp", "كتاب تأسيس الأصوات",
                      "المستوى الثاني: الأصوات والكلمات")
              + entry(BASE + "/assets/cover-l3-420.webp", "كتاب تأسيس الجمل",
                      "المستوى الثالث: من الكلمة للجملة"))
    pages = [("/", portrait + hero), ("/en/", portrait + hero),
             ("/books.html", covers), ("/en/books.html", covers),
             ("/platform.html", portrait), ("/en/platform.html", portrait),
             ("/notes.html", portrait), ("/explanation.html", portrait), ("/kg.html", portrait)]
    for page in GUIDES:
        pages.append((PAGES[page]["ar"], portrait))
    # Every page in the URL sitemap that actually carries his portrait gets an
    # image entry too. The hand-picked list above only covered some of them; the
    # portrait sits on all of them, and the image sitemap is how search engines
    # learn about it. Read the sitemap we just wrote, then look for the file.
    seen = {u for u, _ in pages}
    sm = os.path.join(OUT, "sitemap.xml")
    if os.path.exists(sm):
        with open(sm, encoding="utf-8") as fh:
            for full in re.findall(r"<loc>([^<]+)</loc>", fh.read()):
                if not full.startswith(BASE):
                    continue
                u = full[len(BASE):] or "/"
                if u in seen:
                    continue
                rel = ("index.html" if u == "/"
                       else (u.lstrip("/") + "index.html" if u.endswith("/") else u.lstrip("/")))
                path = os.path.join(OUT, rel)
                if not os.path.exists(path):
                    continue
                with open(path, encoding="utf-8", errors="ignore") as fh:
                    page_html = fh.read()
                if "portrait-4x5-520.webp" in page_html or "portrait-4x5-760.webp" in page_html:
                    pages.append((u, portrait))
                    seen.add(u)
    rows = "".join(f'  <url>\n    <loc>{BASE + u}</loc>{imgs}\n  </url>' for u, imgs in pages)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
           + rows + "\n</urlset>\n")
    with open(os.path.join(OUT, "image-sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


def llms():
    """llms.txt: a short, machine-readable map of the site for AI assistants.

    Plain markdown, one file, the facts a model needs to answer a question about
    the books without guessing: who writes them, what they are, the prices, the
    ordering route, and where the canonical pages are.
    """
    books = []
    for label, title, sub, bullets, meta, cover, link, price in BOOKS_AR:
        books.append(f"- {title} ({sub}) — level {label[-1]} — {price} EGP — {BOOKS}{link}")
    txt = f"""# مستر باسم حريز — ENGLISH SAVANT

> English-language foundation books and a learning platform for Egyptian
> students, written by مستر باسم حريز (Mr. Basem Hreaz) and published under the
> name ENGLISH SAVANT. Everything is in Egyptian Arabic with English words and
> sentences; the printed books are A4.

## Who
- مستر باسم حريز — Egyptian English teacher, founder of ENGLISH SAVANT.
- Based in Sharqia, Egypt. Teaches foundation, primary and preparatory English on
  the Egyptian curriculum, and adults starting from zero.
- Entity page: {BASE}/mister-basem-hreaz.html

## The books
Five printed A4 books, one level each, taken in order: letters, short vowels,
long vowels and digraphs, sentences, then grammar. Prices are per level in
Egyptian pounds, and shipping is free on orders of more than three books or the
full set.

{chr(10).join(books)}

- Books page with samples: {BASE}/books.html
- Prices: {BASE}/books-prices.html
- Buying: {BASE}/books-for-sale.html
- Every level in detail: {BASE}/foundation-book-guide.html
- Store: {BASE}/foundation-books/foundation.html

## The platform
- {BASE}/platform.html — explanation, practice and instant marking per unit.
- Summaries per grade: {BASE}/summary-english-g1.html … {BASE}/summary-english-g6.html

## Ordering
- WhatsApp: https://wa.me/201156176205 — state the level and the price.
- Prices are also on every book card; the store and the site show the same numbers.

## Accounts
- YouTube: {YT}
- Facebook: {FB}
- Instagram: {IG}
- TikTok: {TT}
"""
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(txt)


def robots():
    # /admin stays out of the index. The legacy trees (old/, index-prev*,
    # english-savant/) carry <meta name="robots" content="noindex"> instead, so
    # they are NOT disallowed here: a Disallow would stop the crawler reading
    # the noindex and the page would stay listed.
    txt = ("User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /admin\n\n"
           f"Sitemap: {BASE}/sitemap.xml\n"
           f"Sitemap: {BASE}/image-sitemap.xml\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(txt)


NOTFOUND_JS = """<!-- no automatic redirect: a soft redirect hides the page from the visitor and
Google treats it as a soft 404. The page stays a real 404 and helps from here. -->
"""


def notfound():
    h = head("ar", "home", "الصفحة مش موجودة | مستر باسم حريز",
             "الصفحة دي مش موجودة على موقع مستر باسم حريز، ويمكن تكون من صفحات المنصة القديمة اللي اتشالت. من هنا توصل للمنصة، أو للصفحة الرئيسية، أو تكتب لمستر على واتساب.",
             ld({"@context": "https://schema.org",
                                                    "@type": "WebPage", "name": "404"}),
             extra=NOTFOUND_JS)
    h = h.replace('<meta name="robots" content="index,follow,max-image-preview:large">',
                  '<meta name="robots" content="noindex,follow">')
    # a 404 that declares a canonical is a contradiction: "I am the home page" and
    # "I do not exist" at once. noindex is the whole signal a 404 needs.
    h = re.sub(r'<link rel="canonical"[^>]*>\n?', '', h)
    body = """<main id="main">
<section class="sec">
  <div class="wrap nf">
    <img src="/assets/logo-ar-black.webp" alt="مستر باسم حريز" width="98" height="100">
    <h1>الصفحة مش موجودة</h1>
    <p class="lead">يمكن اللينك قديم، أو الصفحة دي كانت على المنصة القديمة واتشالت لما المنصة اتجددت. من هنا توصل لكل حاجة:</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="/platform.html">المنصة</a>
      <a class="btn btn-ghost" href="/hub/">الصفحة الرئيسية</a>
    </div>
    <p class="nf-more">أو ابدأ من: <a href="/books.html">كتب التأسيس</a> · <a href="/notes.html">مذكرة تأسيس إنجليزي</a> · <a href="/explanation.html">شرح إنجليزي للأطفال</a> · <a href="/kg.html">إنجليزي كي جي</a> · <a href="WALINK" target="_blank" rel="noopener">كلّم مستر على واتساب</a></p>
  </div>
</section>
</main>
"""
    body = body.replace("WALINK", wa("السلام عليكم مستر باسم، وصلت لصفحة مش موجودة وعايز أسأل."))
    page404 = finalize(h + header("ar", "home") + body + footer("ar", "home"), "ar")
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(page404)


def stamp_css():
    """One cache token for style.css across every page, taken from the file itself.

    Pages come from three places: this build, other generators, and hand-written
    files. A token written only at generation time drifts on the files this build
    never writes, so the last pass over the tree sets them all from the same hash.
    """
    v = _css_version()
    pat = re.compile(r'(/style\.css)\?v=[0-9a-f]{8}')
    bare = re.compile(r'(/style\.css)(?![?\w])')
    seen, changed = 0, 0
    for dirpath, dirnames, names in os.walk(OUT):
        dirnames[:] = [d for d in dirnames if d not in (".git", "platform", "admin", "node_modules")]
        for name in names:
            if not name.endswith(".html"):
                continue
            p = os.path.join(dirpath, name)
            s = open(p, encoding="utf-8").read()
            if "/style.css" not in s:
                continue
            seen += 1
            s2 = pat.sub(lambda m: "/style.css?v=" + v, s)
            s2 = bare.sub(lambda m: "/style.css?v=" + v, s2)
            if s2 != s:
                open(p, "w", encoding="utf-8").write(s2)
                changed += 1
    lock = os.path.join(OUT, "index.lock")
    if os.path.exists(lock):
        open(lock, "w").write(hashlib.sha256(open(os.path.join(OUT, "index.html"), "rb").read()).hexdigest() + "  index.html\n")
    print("css stamp: %d pages carry style.css, %d rewritten, token %s" % (seen, changed, v))
    return v


if __name__ == "__main__":
    print(lock_index())
    subset_fonts()
    print(check_fonts())
    for page in ("home", "books", "platform"):
        for lang in ("ar", "en"):
            p, n = build_page(lang, page)
            print(f"{p.replace(OUT + '/', ''):24} {n:>7} bytes")
    for page in ("notes", "explain", "kg", "phonics", "book_guide", "buy_prices", "buy_sale", "les_g1", "les_g2", "les_g3", "les_g4", "les_g5", "les_g6", "sum_g1", "sum_g2", "sum_g3", "sum_g4", "sum_g5", "sum_g6"):
        p, n = build_page("ar", page)
        print(f"{p.replace(OUT + '/', ''):24} {n:>7} bytes")
    for page in GUIDES:
        p, n = build_page("ar", page)
        print(f"{p.replace(OUT + '/', ''):24} {n:>7} bytes")
    sitemap()
    image_sitemap()
    robots()
    llms()
    notfound()
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print(check_font_links())
    stamp_css()
    print("sitemap.xml, image-sitemap.xml, robots.txt, 404.html, .nojekyll written")
