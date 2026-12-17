"""Books page content."""
from shared import wa, WA, BOOKS

BOOKS_AR = [
    ("LEVEL 1", "تأسيس الحروف", "Letters · الحروف من A لـ Z",
     ["كل حرف من A لـ Z في ٤ صفحات: تعلّم بالصور، تتبّع، كتابة، وأنشطة.",
      "٤ وحدات، وفي آخر كل وحدة مراجعة وامتحان.",
      "شرح عربي بسيط جنب كل مطلوب، والكلمات إنجليزي.",
      "شهادة في آخر الكتاب."],
     "من ٣ لـ ٤ سنين · ١٢٠ صفحة · B5", "cover-l1-420.webp", "book-l1.html"),
    ("LEVEL 2", "تأسيس الأصوات", "Phonics · أصوات وكلمات",
     ["٣٨ صوت: الحركات القصيرة والطويلة، والأصوات المزدوجة، والتركيبات في أول الكلمة وآخرها.",
      "لكل صوت: جدول دمج، صفحة كلمات، تتبّع، كتابة، وصفحتين تدريبات.",
      "مراجعة بعد كل مجموعة أصوات.",
      "من غير نموذج إجابة، عشان الكتاب يفضل مع الطفل."],
     "من ٤ لـ ٥ سنين · ٢٥٤ صفحة · B5", "cover-l2-420.webp", "book-l2.html"),
    ("LEVEL 3", "تأسيس الجمل", "My First Sentences · من الكلمة للجملة",
     ["من الكلمة للجملة: جمل قصيرة الأول، وبعدها فكرة كاملة.",
      "المضارع البسيط خطوة بخطوة: الإثبات، وبعده النفي البسيط.",
      "هدف واحد في كل وحدة، وترجمة عربي جنب كل جملة.",
      "تدريبات على كل قاعدة، ومراجعة بعد كل ٣ وحدات."],
     "من ٥ لـ ٦ سنين · ١٧٦ صفحة · B5", "cover-l3-420.webp", "book-l3.html"),
]

BOOKS_EN = [
    ("LEVEL 1", "Letters", "ABC Foundation · letters A to Z",
     ["Every letter from A to Z, four pages each: learn with pictures, trace, write, and activities.",
      "Four units, each closing with a review and an exam.",
      "Simple Arabic instructions beside each task, with the words in English.",
      "A certificate at the end of the book."],
     "Ages 3-4 · 120 pages · B5", "cover-l1-420.webp", "book-l1.html"),
    ("LEVEL 2", "Phonics", "Phonics · sounds and words",
     ["38 sounds: short and long vowels, digraphs, and blends at the start and end of words.",
      "For every sound: a blending table, a words page, tracing, writing, and two practice pages.",
      "A review after each set of sounds.",
      "No answer key inside, so the book stays with the child."],
     "Ages 4-5 · 254 pages · B5", "cover-l2-420.webp", "book-l2.html"),
    ("LEVEL 3", "Sentences", "My First Sentences · from word to sentence",
     ["From a word to a sentence: short sentences first, then a full idea.",
      "Present simple step by step: the affirmative, then simple negation.",
      "One goal per unit, with an Arabic translation beside every sentence.",
      "Practice on every rule, and a review after every three units."],
     "Ages 5-6 · 176 pages · B5", "cover-l3-420.webp", "book-l3.html"),
]


def cards(rows, lang):
    out = []
    for label, title, sub, bullets, meta, cover, link in rows:
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        detail = "تفاصيل الكتاب" if lang == "ar" else "Book details"
        out.append(f"""<article class="book">
        <div class="book-media"><img src="/assets/{cover}" alt="{title}" width="186" height="264" loading="lazy" decoding="async"></div>
        <div class="book-body">
          <span class="book-label" lang="en" dir="ltr">{label}</span>
          <h2>{title}</h2>
          <p class="sub">{sub}</p>
          <ul>{lis}</ul>
          <p class="meta">{meta}</p>
          <a class="link" href="{BOOKS}{link}">{detail}</a>
        </div>
      </article>""")
    return "\n      ".join(out)


AR = {
    "title": "كتب تأسيس إنجليزي B5 للأطفال من ٣ لـ ٦ سنين | مستر باسم حريز",
    "desc": "نسخة B5 المطبوعة من سلسلة تأسيس إنجليزي: ٣ كتب — الحروف، الأصوات، الجمل — من ٣ لـ ٦ سنين. والسلسلة الكاملة خمس كتب A4 من الحروف للقواعد. الطلب على واتساب.",
    "h1": "كتب تأسيس إنجليزي — نسخة B5",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><span>كتب تأسيس إنجليزي للأطفال</span></nav>
  <div class="page-head">
    <h1>كتب تأسيس إنجليزي B5 للأطفال (٣–٦ سنين)</h1>
    <p class="lead">دي نسخة B5 المطبوعة من سلسلة تأسيس إنجليزي: تلات كتب بتوصل الطفل من أول حرف لأول جملة، بالترتيب: الحروف، بعدها الأصوات، بعدها الجمل. للمرحلة الأولى من ٣ لـ ٦ سنين، وكل كتاب بيبني على اللي قبله. والسلسلة الكاملة خمس كتب A4، من الحروف للقواعد.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{BOOKS}" target="_blank" rel="noopener">افتح متجر الكتب</a>
      <a class="btn btn-ghost" href="{wa('عايز أطلب كتب التأسيس (الحروف / الأصوات / الجمل). ممكن السعر وتفاصيل التوصيل؟')}" target="_blank" rel="noopener">اطلب على واتساب</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="books">
      {cards(BOOKS_AR, 'ar')}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">السلسلة الكاملة</span><h2>دي نسخة B5 — والسلسلة الكاملة خمس كتب A4</h2></div>
    <p>التلات كتب اللي فوق هي النسخة المطبوعة بمقاس B5، للمرحلة الأولى من ٣ لـ ٦ سنين. السلسلة الكاملة خمس كتب بمقاس A4، من الحروف للقواعد، وكل مستوى فيه صفحاته وتفاصيله.</p>
    <div class="next-link">
      <a class="btn btn-primary" href="/foundation-book-guide.html">كتاب إنجليزي للتأسيس: الخمس كتب</a>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">لمين السلسلة</span>
      <h2>الكتاب ده لمين؟</h2>
      <p>للأطفال اللي بيبدأوا الحروف من ٣ لـ ٤ سنين، ولأي طالب محتاج تأسيس قبل منهج المدرسة. الكتاب بيمشي خطوة صغيرة في كل صفحة، عشان الطفل ما يتلخبطش، وينفع للمدرسة في البيت.</p>
      <p>ولو الطالب عنده كلمات كتير ومش قادر يوصّلهم في جملة صح، كتاب الجمل بيبدأ من النقطة دي بالظبط.</p>
    </div>
    <div class="panel">
      <h3>إزاي تطلب</h3>
      <ul class="facts">
        <li><span>١</span><strong>اختار الكتاب اللي عايزه من التلاتة.</strong></li>
        <li><span>٢</span><strong>دوس «اطلب على واتساب» وهتفتح رسالة مكتوبة فيها اسم السلسلة، زوّد اسم الكتاب اللي عايزه وابعت.</strong></li>
        <li><span>٣</span><strong>بنرد عليك بالسعر وتفاصيل التوصيل، وبعد موافقتك بنأكد الطلب.</strong></li>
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
    "title": "Foundation English books, B5 edition, ages 3-6 | Mr. Basem Hreaz",
    "desc": "The B5 printed edition of the foundation series: three books, letters then sounds then sentences, for ages 3-6. The full series is five A4 books, letters to grammar. Order on WhatsApp.",
    "h1": "Foundation English books — B5 edition",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span class="sep">/</span><span>Books</span></nav>
  <div class="page-head">
    <h1>Foundation English books — B5 edition</h1>
    <p class="lead">This is the B5 printed edition: three books that take a child from the first letter to the first sentence, in order, for ages 3-6. The full series is five A4 books, from letters to grammar.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{BOOKS}" target="_blank" rel="noopener">Open the books store</a>
      <a class="btn btn-ghost" href="{wa('I would like to order the foundation books (letters / sounds / sentences). Could you send the price and the delivery details?')}" target="_blank" rel="noopener">Order on WhatsApp</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="books">
      {cards(BOOKS_EN, 'en')}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">The full series</span><h2>This is the B5 edition — the full series is five A4 books</h2></div>
    <p>The three books above are the printed B5 edition for ages 3-6. The full series is five A4 books, from letters to grammar, each with its own pages and details.</p>
    <div class="next-link">
      <a class="btn btn-primary" href="/foundation-book-guide.html" hreflang="ar" lang="ar">كتاب إنجليزي للتأسيس — the five-book series (in Arabic)</a>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">Who it is for</span>
      <h2>Who are these books for?</h2>
      <p>Children from 3 to 5 who are starting their letters, and any student who needs a foundation before school work. Every page moves one small step, so nothing gets mixed up, and it works for home teaching too.</p>
      <p>If a student knows plenty of words but cannot put them into a correct sentence, the sentences book starts at exactly that point.</p>
    </div>
    <div class="panel">
      <h3>How to order</h3>
      <ul class="facts">
        <li><span>1</span><strong>Pick the book you want from the three.</strong></li>
        <li><span>2</span><strong>Tap “Order on WhatsApp” and a message opens with the book name.</strong></li>
        <li><span>3</span><strong>We reply with the price and delivery details, and confirm once you agree.</strong></li>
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
