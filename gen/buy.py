"""صفحات الشراء — the pages that own the buying queries.

Prices and levels come from BOOKS_AR in books.py, so a price change lands in one
place. No page counts anywhere, and shipping is the one line Basem set.
"""
from shared import wa, BOOKS
from books import BOOKS_AR

SHIP = "الشحن مجاني عند طلب أكتر من ٣ كتب أو المجموعة الكاملة"
STORE = "https://basemhreaz-cloud.github.io/foundation-books/foundation.html"

WHO = {
    "1": "الطفل اللي لسه مايعرفش شكل الحروف ولا أصواتها",
    "2": "الطفل اللي عارف الحروف وبيقف عند أول كلمة جديدة",
    "3": "الطفل اللي بيقرا كلمات قصيرة وعايز يقرا كلام أطول",
    "4": "الطفل اللي بيقرا كلمات بس لسه ما بيكوّنش جملة",
    "5": "الطفل اللي بيكوّن جمل وعايز يفهم القواعد ورا بعضها",
}


def _faq_html(faq):
    return "\n".join(f'      <details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)


def _order(level, title, price):
    return wa(f"عايز أطلب المستوى {level} — {title}، {price} جنيه. " + SHIP)


def _cover_strip():
    """The five covers under the price table: the reader sees what the price buys."""
    out = []
    for label, title, sub, bullets, meta, cover, link, price in BOOKS_AR:
        out.append(f"""      <article class="book">
        <div class="book-media"><img src="/assets/{cover}" alt="غلاف {title} — كتاب إنجليزي للتأسيس" width="186" height="262" loading="lazy" decoding="async"></div>
        <div class="book-body">
          <span class="book-label" lang="en" dir="ltr">{label}</span>
          <h3>{title}</h3>
          <p class="meta">{price} ج.م · {meta}</p>
        </div>
      </article>""")
    return "\n".join(out)


def _price_rows(with_who=True):
    out = []
    for label, title, sub, bullets, meta, cover, link, price in BOOKS_AR:
        n = label[-1]
        who = f'<td data-label="بيناسب مين">{WHO[n]}</td>' if with_who else ""
        out.append(f"""      <tr>
        <td data-label="المستوى"><b>{n}</b></td>
        <td data-label="الكتاب">{title} <span class="sub" lang="en" dir="ltr">{sub}</span></td>
        {who}
        <td data-label="السعر"><b>{price} ج.م</b></td>
        <td data-label="الطلب"><a class="link" href="{_order(n, title, price)}" target="_blank" rel="noopener">اطلب {n}</a></td>
      </tr>""")
    return "\n".join(out)


FAQ_PRICES = [
    ("اسعار كتب التأسيس كام؟", "كل مستوى وسعره في الجدول اللي فوق، ونفس السعر في صفحة الكتب وفي المتجر. "
                          "السعر بالجنيه المصري، ومفيش أي رسوم مخفية."),
    ("الشحن بكام وكام يوم؟", SHIP + ". أقل من كده، الشحن بيتحدد على واتساب حسب المحافظة ووقت الوصول."),
    ("فيه كتاب انجليزي مطبوع ولا PDF بس؟", "مطبوع. الكتب بتوصل بالبريد أو بالمندوب، ومفيش نسخة PDF بتتبعت."),
    ("ينفع أطلب كتاب واحد بس؟", "أيوه، أي مستوى لوحده. بس لو هتاخد ٣ مستويات أو أكتر الشحن يبقى مجاني."),
    ("أطلب كتب التأسيس منين؟", "دوس «اطلب» جنب المستوى، هي فتتح واتساب برسالة فيها المستوى والسعر. "
                   "ابعت العنوان، وهنأكد الطلب والشحن."),
]

FAQ_SALE = [
    ("كتب التأسيس بتاعتكم إيه؟", "سلسلة إنجليزي مطبوعة من خمس كتب مقاس A4، من الحروف للقواعد، "
                            "الشرح بالعربي والكلمات والجمل بالإنجليزي."),
    ("بتبيعوا كتب مدارس أو كتب خارجية زي المعاصر؟", "لأ. دي سلسلة تأسيس من إعداد مستر باسم حريز، مش كتب خارجية "
                                          "لمنهج المدرسة، ومش بتبدّل كتاب المدرسة."),
    ("الكتب بتوصل إزاي ولكل المحافظات؟", "بالشحن لكل المحافظات، أو استلام بالمندوب. " + SHIP + "، وأقل من كده "
                          "الشحن بيتحدد على واتساب حسب المحافظة."),
    ("أشوف عيّنة من الكتاب قبل ما أشتري؟", "أيوه، في صفحة الكتب عيّنات من جوه كل مستوى، وفي المتجر نفس العيّنات."),
    ("كتب تأسيس انجليزي للكبار تنفع؟", "أيوه. المستوى الأول والثاني بيبدأوا من الحروف والأصوات، وبيستخدموا مع الكبار "
                     "اللي عايزين يبدأوا من الأول."),
]


def _common_tail(others, faq_html):
    links = "".join(f'<a class="btn btn-ghost" href="{u}">{t}</a>' for u, t in others)
    return f"""<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الطلب</span><h2>إزاي تطلب</h2></div>
    <ol>
      <li>اختار المستوى من الجدول، أو خد المجموعة كلها بالترتيب.</li>
      <li>دوس «اطلب»، وابعت الرسالة على واتساب زي ما هي.</li>
      <li>ابعت العنوان والمحافظة، وهنأكد السعر والشحن ووقت الوصول.</li>
    </ol>
    <p><a class="btn btn-primary" href="{wa('عايز أطلب كتب التأسيس. ممكن أعرف المتاح والأسعار والشحن؟')}" target="_blank" rel="noopener">اطلب على واتساب</a></p>
    <p>{links}</p>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">أسئلة</span><h2>أسئلة بتتكرر</h2></div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>
"""


PRICES_PAGE = {"ar": {
    "answer": "اسعار كتب التأسيس عند مستر باسم حريز: المستوى الأول ١٠٠ جنيه، والثاني ١٢٠، والثالث ١٢٠، والرابع ١٠٠، والخامس ١٠٠ جنيه، وكل كتاب مطبوع مقاس A4. الشحن مجاني عند طلب أكتر من ٣ كتب أو المجموعة الكاملة، والطلب على واتساب.",
    "title": "اسعار كتب التأسيس ٢٠٢٦ — سعر كل مستوى وطلب الكتاب | مستر باسم حريز",
    "desc": "اسعار كتب التأسيس ٢٠٢٦ من مستر باسم حريز: سعر كتاب التأسيس لكل مستوى (١٠٠ و١٢٠ جنيه)، "
            "خمس كتب مطبوعة مقاس A4، والشحن مجاني عند طلب أكتر من ٣ كتب أو المجموعة الكاملة.",
    "h1": "اسعار كتب التأسيس",
    "faq": FAQ_PRICES,
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><a href="/books.html">الكتب</a><span class="sep">/</span><span>اسعار كتب التأسيس</span></nav>
  <div class="page-head">
    <h1>اسعار كتب التأسيس</h1>
    <p class="answer">اسعار كتب التأسيس عند مستر باسم حريز: المستوى الأول ١٠٠ جنيه، والثاني ١٢٠، والثالث ١٢٠، والرابع ١٠٠، والخامس ١٠٠ جنيه، وكل كتاب مطبوع مقاس A4. الشحن مجاني عند طلب أكتر من ٣ كتب أو المجموعة الكاملة، والطلب على واتساب.</p>
    <p class="lead">خمس كتب مطبوعة مقاس A4، كل كتاب مستوى، وسعر كل مستوى مكتوب في الجدول تحت. الشرح بالعربي والكلمات والجمل بالإنجليزي، والطلب على واتساب.</p>
    <p class="lead">{SHIP}.</p>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الأسعار</span><h2>سعر كل مستوى، وبيناسب مين</h2></div>
    <div class="table-wrap">
    <table class="tbl">
      <thead><tr><th>المستوى</th><th>الكتاب</th><th>بيناسب مين</th><th>السعر</th><th>الطلب</th></tr></thead>
      <tbody>
{_price_rows()}
      </tbody>
    </table>
    </div>
    <p class="sub">الأسعار بالجنيه المصري. {SHIP}.</p>
    <div class="books" style="margin-top:18px">
{_cover_strip()}
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">قبل ما تختار</span><h2>إيه اللي جوه كل مستوى</h2></div>
    <ul>
      <li><b>المستوى ١:</b> الحروف من A لـ Z، شكلها وصوتها وكتابتها.</li>
      <li><b>المستوى ٢:</b> الحركات القصيرة، ودمج الحروف في كلمات قصيرة.</li>
      <li><b>المستوى ٣:</b> المدود والتراكيب زي ee و sh و ch، وقراءة كلمات أطول.</li>
      <li><b>المستوى ٤:</b> تكوين الجمل، والمضارع البسيط خطوة خطوة.</li>
      <li><b>المستوى ٥:</b> القواعد مرتبة، وحدة ورا وحدة، بتدريب على كل قاعدة.</li>
    </ul>
    <p><a class="link" href="/foundation-book-guide.html">تفاصيل كل مستوى بالصور</a> · <a class="link" href="/books.html">صفحة الكتب</a></p>
  </div>
</section>

""" + _common_tail([("/books.html", "صفحة الكتب"), ("/foundation-book-guide.html", "دليل الخمس كتب"), (STORE, "المتجر")], _faq_html(FAQ_PRICES)),
}}

SALE_PAGE = {"ar": {
    "answer": "كتب انجليزي للبيع من مستر باسم حريز: خمس كتب مطبوعة مقاس A4 للتأسيس، من الحروف للقواعد، بسعر ١٠٠ إلى ١٢٠ جنيه للمستوى. الكتب بتتباع بالكتاب أو بالمجموعة، الشحن مجاني مع أكتر من ٣ كتب، والطلب على واتساب.",
    "title": "كتب انجليزي للبيع — خمس كتب مطبوعة للتأسيس | مستر باسم حريز",
    "desc": "كتب انجليزي للبيع من مستر باسم حريز: خمس كتب مطبوعة مقاس A4 للتأسيس من الحروف للقواعد، "
            "سعر كل مستوى مكتوب، والطلب على واتساب.",
    "h1": "كتب انجليزي للبيع",
    "faq": FAQ_SALE,
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><a href="/books.html">الكتب</a><span class="sep">/</span><span>كتب انجليزي للبيع</span></nav>
  <div class="page-head">
    <h1>كتب انجليزي للبيع</h1>
    <p class="answer">كتب انجليزي للبيع من مستر باسم حريز: خمس كتب مطبوعة مقاس A4 للتأسيس، من الحروف للقواعد، بسعر ١٠٠ إلى ١٢٠ جنيه للمستوى. الكتب بتتباع بالكتاب أو بالمجموعة، الشحن مجاني مع أكتر من ٣ كتب، والطلب على واتساب.</p>
    <p class="lead">سلسلة إنجليزي مطبوعة من خمس كتب مقاس A4، من الحروف للقواعد، والشرح بالعربي. الكتب بتتباع بالكتاب أو بالمجموعة، والسعر مكتوب على كل مستوى.</p>
    <p class="lead">{SHIP}.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{wa('عايز أطلب كتب التأسيس. ممكن أعرف المتاح والأسعار؟')}" target="_blank" rel="noopener">اطلب على واتساب</a>
      <a class="btn btn-ghost" href="/books-prices.html">الأسعار بالتفصيل</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الكتب</span><h2>الخمس كتب، وكل واحد لمين</h2></div>
    <div class="table-wrap">
    <table class="tbl">
      <thead><tr><th>المستوى</th><th>الكتاب</th><th>بيناسب مين</th><th>السعر</th><th>الطلب</th></tr></thead>
      <tbody>
{_price_rows()}
      </tbody>
    </table>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">قبل ما تشتري</span><h2>إيه اللي بيميز السلسلة</h2></div>
    <ul>
      <li>مطبوعة مقاس A4، مش PDF، فالطفل بيكتب فيها ويرجع لها.</li>
      <li>الشرح بالمصري والكلمات والجمل بالإنجليزي، فالطفل يفهم ويقرا في نفس الوقت.</li>
      <li>كل مستوى بيبني على اللي قبله، ومفيش قفز في المستوى.</li>
      <li>عيّنات من جوه كل كتاب موجودة على الموقع قبل ما تطلب.</li>
    </ul>
    <p><a class="link" href="/books.html">صفحة الكتب والعيّنات</a> · <a class="link" href="/foundation-book-guide.html">دليل الخمس كتب</a> · <a class="link" href="{STORE}">المتجر</a></p>
  </div>
</section>

""" + _common_tail([("/books-prices.html", "اسعار كتب التأسيس"), ("/books.html", "صفحة الكتب"), (STORE, "المتجر")], _faq_html(FAQ_SALE)),
}}
