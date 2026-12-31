"""Books page content — the five printed A4 levels."""
from shared import wa, WA, BOOKS

STORE = BOOKS + "foundation.html"

BOOKS_AR = [
    ("LEVEL 1", "حروف اللغة الإنجليزية", "Letters A-Z",
     ["كل حرف من A لـ Z: شكله، صوته، وإزاي يتكتب.",
      "تتبّع وكتابة وأنشطة لكل حرف.",
      "مراجعة بعد كل مجموعة حروف، وامتحانات في آخر الكتاب."],
     "مقاس A4", "foundation-book-letters.webp", "foundation.html", "100"),
    ("LEVEL 2", "أصوات الحروف القصيرة", "Short Vowels",
     ["الحركات القصيرة a e i o u، واحدة واحدة.",
      "الدمج بين الحروف وتكوين كلمات من تلات حروف.",
      "كلمات محفوظة لكل صوت، مع صور وتمارين."],
     "مقاس A4", "foundation-book-short-vowels.webp", "foundation.html", "120"),
    ("LEVEL 3", "الأصوات الطويلة والتراكيب", "Long Vowels & Digraphs",
     ["المدود الطويلة والتراكيب زي ee و oa و ai.",
      "sh و ch و th، والدمج بينها وبين الحركات.",
      "قراءة كلمات أطول وجمل قصيرة."],
     "مقاس A4", "foundation-book-long-vowels.webp", "foundation.html", "120"),
    ("LEVEL 4", "من الكلمة للجملة", "My First Sentences",
     ["الطفل يكوّن جملة كاملة من الكلمات اللي اتعلمها.",
      "المضارع البسيط خطوة خطوة: الإثبات، وبعده النفي.",
      "تدريبات على كل قاعدة، ومعاها صور."],
     "مقاس A4", "foundation-book-sentences.webp", "foundation.html", "100"),
    ("LEVEL 5", "قواعد الإنجليزي من الأول", "Grammar from the Start",
     ["قواعد الأساسيات مرتبة، وحدة ورا وحدة.",
      "شرح بالعربي وأمثلة بالإنجليزي.",
      "تدريب على كل قاعدة قبل اللي بعدها."],
     "مقاس A4", "foundation-book-grammar.webp", "foundation.html", "100"),
]

BOOKS_EN = [
    ("LEVEL 1", "English letters", "Letters A-Z",
     ["Every letter from A to Z: shape, sound, handwriting.",
      "Tracing, writing and activities for each letter.",
      "A review after each letter group, exams at the end."],
     "A4 format", "foundation-book-letters.webp", "foundation.html", "100"),
    ("LEVEL 2", "Short vowel sounds", "Short Vowels",
     ["The short vowels a e i o u, one by one.",
      "Blending letters into short words.",
      "Words to memorise for each sound, with pictures and exercises."],
     "A4 format", "foundation-book-short-vowels.webp", "foundation.html", "120"),
    ("LEVEL 3", "Long vowels and digraphs", "Long Vowels & Digraphs",
     ["Long vowels and digraphs such as ee, oa, ai.",
      "sh, ch, th and blending them with vowels.",
      "Reading longer words and short sentences."],
     "A4 format", "foundation-book-long-vowels.webp", "foundation.html", "120"),
    ("LEVEL 4", "From word to sentence", "My First Sentences",
     ["The child builds a full sentence from the words learned.",
      "The simple present, step by step: affirmative, then negative.",
      "Practice on every rule, with pictures."],
     "A4 format", "foundation-book-sentences.webp", "foundation.html", "100"),
    ("LEVEL 5", "Grammar from the start", "Grammar from the Start",
     ["The grammar basics, unit by unit.",
      "Explained in Arabic with English examples.",
      "Practice on each rule before the next."],
     "A4 format", "foundation-book-grammar.webp", "foundation.html", "100"),
]


SHIP_AR = "الشحن مجاني عند طلب أكتر من ٣ كتب أو المجموعة الكاملة."
SHIP_EN = "Free shipping on orders of more than 3 books or the full set."


def cards(rows, lang):
    out = []
    for label, title, sub, bullets, meta, cover, link, price in rows:
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        detail = "تفاصيل الكتاب" if lang == "ar" else "Book details"
        alt = (f"غلاف كتاب إنجليزي للتأسيس — المستوى {label[-1]}: {title}" if lang == "ar"
               else f"Foundation English book cover — level {label[-1]}: {title}")
        order = (f"عايز أطلب المستوى {label[-1]} — {title}، {price} جنيه. " + SHIP_AR
                 if lang == "ar" else
                 f"I would like to order level {label[-1]} — {title}, EGP {price}. " + SHIP_EN)
        order_label = "اطلب على واتساب" if lang == "ar" else "Order on WhatsApp"
        out.append(f"""<article class="book">
        <div class="book-media"><img src="/assets/{cover}" alt="{alt}" width="186" height="262" loading="lazy" decoding="async"></div>
        <div class="book-body">
          <span class="book-label" lang="en" dir="ltr">{label}</span>
          <h2>{title}</h2>
          <p class="sub">{sub}</p>
          <ul>{lis}</ul>
          <p class="meta">{meta}</p>
          <p style="font-size:18px;font-weight:700;margin-top:12px">{price} ج.م</p>
          <a class="btn btn-ghost btn-sm" href="{wa(order)}" target="_blank" rel="noopener">{order_label}</a>
          <a class="link" href="{BOOKS}{link}">{detail}</a>
        </div>
      </article>""")
    return "\n      ".join(out)


AR = {
    "answer": "كتب تأسيس إنجليزي من مستر باسم حريز هي خمس كتب مطبوعة مقاس A4، كل كتاب مستوى: الحروف، ثم الأصوات القصيرة، ثم الأصوات الطويلة والتراكيب، ثم الجمل، ثم القواعد. الشرح بالعربي والكلمات والجمل بالإنجليزي، وسعر كل مستوى مكتوب على كارت الكتاب، والطلب على واتساب.",
    "title": "كتب تأسيس إنجليزي A4 | خمس كتب من الحروف للقواعد | مستر باسم حريز",
    "desc": "سلسلة تأسيس إنجليزي: خمس كتب مطبوعة مقاس A4، من الحروف للقواعد، الشرح بالعربي والكلمات بالإنجليزي. الطلب على واتساب.",
    "h1": "كتب تأسيس إنجليزي — خمس كتب A4",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><span>كتب تأسيس إنجليزي</span></nav>
  <div class="page-head">
    <h1>كتب تأسيس إنجليزي — خمس كتب A4</h1>
    <p class="answer">كتب تأسيس إنجليزي من مستر باسم حريز هي خمس كتب مطبوعة مقاس A4، كل كتاب مستوى: الحروف، ثم الأصوات القصيرة، ثم الأصوات الطويلة والتراكيب، ثم الجمل، ثم القواعد. الشرح بالعربي والكلمات والجمل بالإنجليزي، وسعر كل مستوى مكتوب على كارت الكتاب، والطلب على واتساب.</p>
    <p class="lead">خمس كتب مطبوعة بمقاس A4، كل كتاب مستوى، والطفل بيمشي فيهم بالترتيب: الحروف، بعدها الأصوات القصيرة، بعدها الأصوات الطويلة والتراكيب، بعدها الجمل، وفي الآخر القواعد. الشرح بالعربي والكلمات والجمل بالإنجليزي.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{BOOKS}" target="_blank" rel="noopener">افتح متجر الكتب</a>
      <a class="btn btn-ghost" href="{wa('عايز أطلب كتب التأسيس (الحروف / الأصوات / الجمل / القواعد). ممكن تفاصيل التوصيل؟')}" target="_blank" rel="noopener">اطلب على واتساب</a>
      <a class="btn btn-ghost" href="/platform/level-test/">مش عارف تبدأ من إيه؟ اختبار المستوى</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="books">
      {cards(BOOKS_AR, 'ar')}
    </div>
    <p class="sub" style="margin-top:14px">الشحن مجاني عند طلب أكتر من ٣ كتب أو المجموعة الكاملة.</p>
    <p style="margin-top:10px"><a class="link" href="/books-prices.html">اسعار الكتب بالتفصيل</a> · <a class="link" href="/books-for-sale.html">كتب انجليزي للبيع</a></p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">التفاصيل</span><h2>إيه اللي جوه كل مستوى؟</h2></div>
    <p>كل مستوى فيه صفحاته وتفاصيله ومين يناسبه، وليه المستوى ده قبل اللي بعده.</p>
    <div class="next-link">
      <a class="btn btn-ghost" href="/foundation-book-guide.html">كتاب إنجليزي للتأسيس — الخمس كتب بالتفصيل</a>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">لمين السلسلة</span>
      <h2>الكتب دي لمين؟</h2>
      <p>للأطفال اللي بيبدأوا الحروف من أول ما يمسكوا القلم، ولأي طالب محتاج تأسيس قبل منهج المدرسة. كل كتاب بيمشي خطوة صغيرة في كل صفحة، عشان الطفل ما يتلخبطش، وينفع للمدرسة في البيت.</p>
      <p>ولو الطالب عنده كلمات كتير ومش قادر يوصّلهم في جملة صح، كتاب الجمل بيبدأ من النقطة دي بالظبط.</p>
    </div>
    <div class="panel">
      <h3>إزاي تطلب</h3>
      <ul class="facts">
        <li><span>١</span><strong>اختار المستوى اللي طفلك محتاجه، أو خد السلسلة كلها.</strong></li>
        <li><span>٢</span><strong>دوس «اطلب على واتساب» وهتفتح رسالة مكتوبة فيها اسم السلسلة، زوّد اسم المستوى اللي عايزه وابعت.</strong></li>
        <li><span>٣</span><strong>السعر مكتوب على كارت كل كتاب، </strong></li>
        <li><span>٤</span><strong>مش عارف تبدأ بأنهي مستوى؟ ابعت سن الطفل وهو بيعرف إيه، ونقولك الكتاب المناسب.</strong></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">بعد الكتاب</span>
      <h2>وبعد التأسيس؟</h2>
      <p class="lead">المنصة فيها شرح ومراجعة واختبارات لكل وحدة على المنهج المصري، من KG١ لإعدادي، وكمان مسار للكبار.</p>
    </div>
    <div class="next-link">
      <a class="btn btn-primary" href="/platform.html">افتح المنصة التعليمية</a>
      <a class="btn btn-ghost" href="/">ارجع للرئيسية</a>
    </div>
  </div>
</section>
""",
}

EN = {
    "title": "Foundation English books, five A4 levels | Mr. Basem Hreaz",
    "desc": "The foundation series: five printed A4 books, from letters to grammar, explained in Arabic with the words in English. Order on WhatsApp.",
    "h1": "Foundation English books — five A4 levels",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span class="sep">/</span><span>Books</span></nav>
  <div class="page-head">
    <h1>Foundation English books — five A4 levels</h1>
    <p class="lead">Five printed A4 books, one level each, taken in order: letters, then short vowels, then long vowels and digraphs, then sentences, and finally grammar. Explained in Arabic with the words and sentences in English.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{BOOKS}" target="_blank" rel="noopener">Open the books store</a>
      <a class="btn btn-ghost" href="{wa('I would like to order the foundation books (letters / sounds / sentences / grammar). Could you send the price and the delivery details?')}" target="_blank" rel="noopener">Order on WhatsApp</a>
      <a class="btn btn-ghost" href="/platform/level-test/?lang=en">Not sure where to start? Free level test</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="books">
      {cards(BOOKS_EN, 'en')}
    </div>
    <p class="sub" style="margin-top:14px">Free shipping on orders of more than 3 books or the full set.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">Details</span><h2>What is inside each level?</h2></div>
    <p>Each level has its own pages, its own content, who it suits, and why it comes before the next one.</p>
    <div class="next-link">
      <a class="btn btn-ghost" href="/foundation-book-guide.html" hreflang="ar" lang="ar">كتاب إنجليزي للتأسيس — every level in detail (in Arabic)</a>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">Who it is for</span>
      <h2>Who are these books for?</h2>
      <p>Children starting their letters, and any student who needs a foundation before school work. Every page moves one small step, so nothing gets mixed up, and it works for home teaching too.</p>
      <p>If a student knows plenty of words but cannot put them into a correct sentence, the sentences book starts at exactly that point.</p>
    </div>
    <div class="panel">
      <h3>How to order</h3>
      <ul class="facts">
        <li><span>1</span><strong>Pick the level your child needs, or take the whole series.</strong></li>
        <li><span>2</span><strong>Tap “Order on WhatsApp” and a message opens with the series name.</strong></li>
        <li><span>3</span><strong>Every card shows its price.</strong></li>
        <li><span>4</span><strong>Not sure which level to start with? Send the child's age and what they already know.</strong></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">After the books</span>
      <h2>What comes next?</h2>
      <p class="lead">The platform has lessons, revision and a test for every unit of the Egyptian curriculum, KG1 to prep 3, plus a path for adults.</p>
    </div>
    <div class="next-link">
      <a class="btn btn-primary" href="/en/platform.html">Open the learning platform</a>
      <a class="btn btn-ghost" href="/en/">Back to home</a>
    </div>
  </div>
</section>
""",
}

BOOKS_PAGE = {"ar": AR, "en": EN}
