"""Build the Mr. Basem Hreaz hub site."""
import os, sys, re, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/gen")

from shared import BASE, PAGES, ld, person_org, web_page, breadcrumb, head, header, footer, cta_band
from home import HOME
from books import BOOKS_PAGE
from platform import PLATFORM_PAGE
from notes import NOTES, EXPLAIN, KG

CONTENT = {"home": HOME, "books": BOOKS_PAGE, "platform": PLATFORM_PAGE,
           "notes": NOTES, "explain": EXPLAIN, "kg": KG}
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-08"

# cards and section heads that fade/slide in on scroll (see style.css)
RV_TOKENS = {"sec-head", "door", "tile", "path", "panel", "book", "feature", "step", "cta-band", "group-cta"}


def add_reveals(html):
    def fix(m):
        cls = m.group(1)
        toks = cls.split()
        if "rv" not in toks and any(t in RV_TOKENS for t in toks):
            return 'class="%s rv"' % cls
        return m.group(0)
    return re.sub(r'class="([^"]*)"', fix, html)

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


def graph(lang, page, name, desc, faq=None):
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
    nodes = [person, org, website, web_page(lang, page, name, desc), breadcrumb(lang, page, name)]
    if faq:
        nodes.append({
            "@type": "FAQPage",
            "@id": BASE + PAGES[page][lang] + "#faq",
            "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
        })
    return ld({"@context": "https://schema.org", "@graph": nodes})


def build_page(lang, page):
    c = CONTENT[page][lang]
    body = c["body"] + cta_band(lang, *CTA[lang]) + "</main>\n"
    html = (head(lang, page, c["title"], c["desc"], graph(lang, page, c["h1"], c["desc"], c.get("faq")))
            + header(lang, page) + body + footer(lang, page))
    html = add_reveals(html)
    path = os.path.join(OUT, PAGES[page]["file_" + lang])
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path, len(html.encode())


def sitemap():
    rows = []
    for page in ("home", "books", "platform"):
        for lang in ("ar", "en"):
            url = BASE + PAGES[page][lang]
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{l2}" href="{BASE + PAGES[page][l2]}"/>'
                for l2 in ("ar", "en"))
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE + PAGES[page]["ar"]}"/>'
            pri = "1.0" if page == "home" and lang == "ar" else ("0.8" if page != "home" else "0.9")
            rows.append(f'  <url>\n    <loc>{url}</loc>\n    <lastmod>{TODAY}</lastmod>{alts}'
                        f'\n    <changefreq>monthly</changefreq>\n    <priority>{pri}</priority>\n  </url>')
    for page in ("notes", "explain", "kg"):
        rows.append(f'  <url>\n    <loc>{BASE + PAGES[page]["ar"]}</loc>\n    <lastmod>{TODAY}</lastmod>'
                    f'\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


def robots():
    txt = ("User-agent: *\nAllow: /\n\n"
           f"Sitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(txt)


def notfound():
    h = head("ar", "home", "الصفحة مش موجودة | مستر باسم حريز",
             "الصفحة اللي بتدور عليها مش موجودة.", ld({"@context": "https://schema.org",
                                                    "@type": "WebPage", "name": "404"}))
    h = h.replace('<meta name="robots" content="index,follow,max-image-preview:large">',
                  '<meta name="robots" content="noindex,follow">')
    body = """<main id="main">
<section class="sec">
  <div class="wrap" style="max-width:620px;text-align:center;padding:60px 0">
    <img src="/assets/logo-ar-black.png" alt="مستر باسم حريز" width="98" height="100" style="margin:0 auto 24px">
    <h1 style="font-size:clamp(24px,3vw,34px)">الصفحة مش موجودة</h1>
    <p class="lead" style="margin-top:14px;color:var(--ink-2)">يمكن اللينك قديم أو فيه غلطة. من هنا توصل لكل حاجة:</p>
    <div class="page-actions" style="justify-content:center">
      <a class="btn btn-primary" href="/">الرئيسية</a>
      <a class="btn btn-ghost" href="/platform.html">المنصة</a>
      <a class="btn btn-ghost" href="/books.html">الكتب</a>
    </div>
  </div>
</section>
</main>
"""
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(h + header("ar", "home") + body + footer("ar", "home"))


if __name__ == "__main__":
    for page in ("home", "books", "platform"):
        for lang in ("ar", "en"):
            p, n = build_page(lang, page)
            print(f"{p.replace(OUT + '/', ''):24} {n:>7} bytes")
    for page in ("notes", "explain", "kg"):
        p, n = build_page("ar", page)
        print(f"{p.replace(OUT + '/', ''):24} {n:>7} bytes")
    sitemap()
    robots()
    notfound()
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print("sitemap.xml, robots.txt, 404.html, .nojekyll written")
