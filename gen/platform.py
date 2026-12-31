"""Platform page content."""
from shared import wa, WA, stroke_icon

FEATURES = {
    "ar": [
        ("monitor", "مناهج مصر والسعودية",
         "شرح ومراجعة واختبار لكل وحدة، من KG١ لإعدادي على المنهج المصري، وقسم لمناهج السعودية."),
        ("book", "تأسيس من الصفر",
         "من أول حرف وصوته لحد أول جملة، بنفس ترتيب كتب التأسيس، خطوة بخطوة."),
        ("test", "اختبارات وتدريبات",
         "أسئلة جاهزة بتصحيح في وقتها، وشرح للإجابة الصح عشان تعرف ليه هي صح."),
        ("chat", "مساعد التعلّم",
         "اكتب سؤالك وخد شرح على مقاس مستواك، في أي وقت."),
        ("library", "المكتبة",
         "المذكرات وورق التدريب مترتبين حسب المرحلة، وتوصلهم من مكان واحد."),
        ("video", "مكتبة الفيديو",
         "شرح الوحدات على فيديو، تشوفه وقت ما تحب وترجع له تاني."),
    ],
    "en": [
        ("monitor", "Egypt and Saudi curricula",
         "A lesson, revision and a test for every unit, KG1 to prep 3 on the Egyptian curriculum, plus a Saudi curriculum section."),
        ("book", "A start from zero",
         "From the first letter and its sound to the first sentence, in the same order as the foundation books."),
        ("test", "Tests and practice",
         "Ready questions marked as you go, with an explanation of the right answer so you know why it is right."),
        ("chat", "Learning assistant",
         "Type your question and get an explanation at your level, any time."),
        ("library", "The library",
         "Notes and practice sheets arranged by stage, all reachable from one place."),
        ("video", "Video library",
         "Every unit explained on video, to watch when it suits you and come back to."),
    ],
}

STEPS = {
    "ar": [("١", "اختار مرحلتك", "من KG١ لإعدادي، أو التأسيس من الصفر، أو مسار الكبار."),
           ("٢", "ذاكر واتدرّب", "شرح الوحدة، وبعده تدريب بتصحيح فوري وشرح للإجابة."),
           ("٣", "راجع نتيجتك", "شوف اللي اتحسن واللي محتاج مراجعة. ولوحة الشرف بتظهر بعد اعتماد النتائج.")],
    "en": [("1", "Pick your stage", "KG1 to prep 3, the foundation path from zero, or the adults path."),
           ("2", "Study and practise", "The unit explained, then practice marked as you go, with the answer explained."),
           ("3", "Check your result", "See what improved and what needs another pass. The honour board shows results once they are approved.")],
}


def features(lang):
    out = []
    for icon, title, text in FEATURES[lang]:
        out.append(f'<article class="feature"><span class="feature-ico">{stroke_icon(icon)}</span>'
                   f'<h3>{title}</h3><p>{text}</p></article>')
    return "\n      ".join(out)


def steps(lang):
    out = []
    for n, title, text in STEPS[lang]:
        out.append(f'<article class="step"><span class="n">{n}</span><h3>{title}</h3><p>{text}</p></article>')
    return "\n      ".join(out)


AR = {
    "title": "منصة انجليزي أونلاين: شرح انجليزي واختبارات انجليزي لكل صف | مستر باسم حريز",
    "desc": "منصة انجليزي اونلاين لمستر باسم حريز: شرح انجليزي لكل وحدة على منهج كي جي والابتدائي والإعدادي، اختبارات انجليزي بتصحيح فوري، وتأسيس من الصفر.",
    "h1": "منصة انجليزي اونلاين — شرح واختبارات",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><span>منصة انجليزي اونلاين</span></nav>
  <div class="page-head">
    <h1>منصة انجليزي اونلاين — شرح واختبارات</h1>
    <p class="lead">المنصة شغالة على الموبايل والكمبيوتر: شرح ومراجعة واختبار لكل وحدة، بتصحيح فوري. افتحها من غير ما تنزّل حاجة، وفيها جزء مفتوح تجربه قبل الكود، ولو حابب تبدأ بالكتب المطبوعة فيه <a href="/books.html">صفحة الكتب</a>، أو كلّمني على <a href="https://wa.me/201156176205" target="_blank" rel="noopener">واتساب<span class="sr-only"> (يفتح في تبويب جديد)</span></a>.</p>
    <p class="lead">تعلّم إنجليزي أونلاين مع مستر باسم حريز: من KG١ لإعدادي على المنهج المصري، تأسيس من الصفر، ومسار للكبار. شرح واضح، تدريب بتصحيح فوري، واختبارات تعرف منها مستواك.</p>
    <div class="page-actions">
      <a class="btn btn-peach" href="/platform/?s=signin">ادخل المنصة</a>
      <a class="btn btn-ghost" href="/platform/level-test/">اختبار تحديد المستوى — مجاني</a>
      <a class="btn btn-ghost" href="/books.html">كتب التأسيس</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">جوه المنصة</span>
      <h2>إيه اللي هتلاقيه؟</h2>
    </div>
    <div class="features">
      {features('ar')}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">لكل صف</span>
      <h2>اللي جواه على المنصة، صف صف</h2>
      <p class="lead">كل صف ليه وحداته وأسئلته. الأرقام اللي تحت هي عدد الوحدات المفتوحة على المنصة دلوقتي، والملخصات اللي جنبها بتراجع منها قبل الامتحان.</p>
    </div>
    <div class="table-wrap">
    <table class="tbl">
      <thead><tr><th>الصف</th><th>اللي جواه</th><th>الوحدات</th><th>الملخص</th></tr></thead>
      <tbody>
        <tr><td data-label="الصف"><b>كي جي</b></td><td data-label="اللي جواه">حروف وأصوات وكلمات أولى، وتمهيد قبل القراءة</td><td data-label="الوحدات">مسار تأسيس</td><td data-label="الملخص"><a class="link" href="/kg.html">صفحة الكي جي</a></td></tr>
        <tr><td data-label="الصف"><b>أولى ابتدائي</b></td><td data-label="اللي جواه">شرح كل وحدة وتمارين عليها، والقراءة من الحروف</td><td data-label="الوحدات">١٢</td><td data-label="الملخص"><a class="link" href="/summary-english-g1.html">ملخص أولى</a></td></tr>
        <tr><td data-label="الصف"><b>تانية ابتدائي</b></td><td data-label="اللي جواه">شرح وتمارين، والقراءة والجمع وأصوات الحروف</td><td data-label="الوحدات">١٢</td><td data-label="الملخص"><a class="link" href="/summary-english-g2.html">ملخص تانية</a></td></tr>
        <tr><td data-label="الصف"><b>تالتة ابتدائي</b></td><td data-label="اللي جواه">شرح وتمارين، والماضي البسيط والقراءة</td><td data-label="الوحدات">١٢</td><td data-label="الملخص"><a class="link" href="/summary-english-g3.html">ملخص تالتة</a></td></tr>
        <tr><td data-label="الصف"><b>رابعة ابتدائي</b></td><td data-label="اللي جواه">شرح وتمارين، والقواعد من المضارع للصفات</td><td data-label="الوحدات">٦</td><td data-label="الملخص"><a class="link" href="/summary-english-g4.html">ملخص رابعة</a></td></tr>
        <tr><td data-label="الصف"><b>خامسة ابتدائي</b></td><td data-label="اللي جواه">شرح وتمارين، وقواعد المقارنة والأفعال المساعدة</td><td data-label="الوحدات">٥</td><td data-label="الملخص"><a class="link" href="/summary-english-g5.html">ملخص خامسة</a></td></tr>
        <tr><td data-label="الصف"><b>سادسة ابتدائي</b></td><td data-label="اللي جواه">شرح وتمارين، والمضارع التام والشرط الأول</td><td data-label="الوحدات">٥</td><td data-label="الملخص"><a class="link" href="/summary-english-g6.html">ملخص سادسة</a></td></tr>
        <tr><td data-label="الصف"><b>إعدادي وثانوي</b></td><td data-label="اللي جواه">قواعد وقراءة وكتابة، وأسئلة على شكل الامتحان</td><td data-label="الوحدات">بالمنهج</td><td data-label="الملخص"><a class="link" href="/explanation.html">شرح من الأول</a></td></tr>
      </tbody>
    </table>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">طريقة الشغل</span>
      <h2>بتشتغل إزاي؟</h2>
      <p class="lead">تلات خطوات، وكل خطوة بتكمّل اللي قبلها.</p>
    </div>
    <div class="steps">
      {steps('ar')}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">قبل ما تبدأ</span>
      <h2>المنصة على موبايلك</h2>
      <p>المنصة بتفتح من المتصفح على أي موبايل أو تابلت، من غير ما تنزّل حاجة، ومحتاجة نت. الفيديوهات بتحتاج نت أحسن، فخليها على واي فاي لو تقدر.</p>
      <p>ولو حابب تبدأ من الكتاب المطبوع بدل الشاشة، سلسلة التأسيس موجودة في صفحة الكتب، والاتنين بيمشوا بنفس الترتيب.</p>
    </div>
    <div class="panel">
      <h3>تبدأ منين؟</h3>
      <ul class="facts">
        <li><span>تأسيس</span><strong>ابدأ بكتاب الحروف، وبعده الأصوات، وبعده الجمل.</strong></li>
        <li><span>ابتدائي</span><strong>اختار صفك من أولى لـ سادسة ابتدائي، وامشي على وحدات المنهج.</strong></li>
        <li><span>إعدادي</span><strong>قواعد وقراءة وكتابة، وأسئلة على شكل الامتحان.</strong></li>
        <li><span>كبار</span><strong>مسار بيبدأ من الأساس وبسرعة تناسبك.</strong></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الدخول</span><h2>إزاي الطالب يدخل</h2></div>
    <ol>
      <li>افتح <a href="/">الصفحة الرئيسية</a>، وادخل على حسابك لو عندك واحد.</li>
      <li>لو أول مرة، اختار صفك من داخل المنصة، وابدأ من أول وحدة في المنهج.</li>
      <li>كل وحدة فيها الشرح والأسئلة، والتصحيح فوري، فتعرف غلطك قبل ما تقفل.</li>
      <li>مش عارف تبدأ منين؟ ابعت على واتساب وحدد الصف والمستوى، وهنقولك نقطة البداية.</li>
    </ol>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <div class="next-link">
      <a class="btn btn-ghost" href="{wa('عايز أعرف أكتر عن المنصة، ومش عارف أبدأ منين.')}" target="_blank" rel="noopener">مش عارف تبدأ منين؟ كلّمني<span class="sr-only"> (يفتح في تبويب جديد)</span></a>
    </div>
  </div>
</section>
""",
}

EN = {
    "title": "English for kids online: KG and primary lessons | Mr. Basem Hreaz",
    "desc": "English for kids online with Mr. Basem Hreaz: KG to prep on the Egyptian curriculum, a start-from-zero foundation, practice marked as you go, and a video library.",
    "h1": "The learning platform",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span class="sep">/</span><span>Platform</span></nav>
  <div class="page-head">
    <h1>The learning platform</h1>
    <p class="lead">The platform works on your phone and on your computer: an explanation, revision and a test for every unit, with instant marking.</p>
    <p class="lead">Learn English online with Mr. Basem Hreaz: KG1 to prep 3 on the Egyptian curriculum, a foundation path from zero, and a path for adults. Clear lessons, practice marked as you go, and tests that tell you where you stand.</p>
    <div class="page-actions">
      <a class="btn btn-peach" href="/platform/?s=signin">Open the platform</a>
      <a class="btn btn-ghost" href="/platform/level-test/?lang=en">Free level test</a>
      <a class="btn btn-ghost" href="/en/books.html">Foundation books</a>
    </div>
    <p class="lead">Questions? <a href="https://wa.me/201156176205" target="_blank" rel="noopener">Message me on WhatsApp<span class="sr-only"> (opens in a new tab)</span></a>.</p>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">Inside</span>
      <h2>What you will find</h2>
    </div>
    <div class="features">
      {features('en')}
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">How it works</span>
      <h2>Three steps</h2>
      <p class="lead">Each step builds on the one before it.</p>
    </div>
    <div class="steps">
      {steps('en')}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">Before you start</span>
      <h2>On your phone</h2>
      <p>The platform opens in the browser on any phone or tablet, with nothing to install, and needs an internet connection. Videos need a better connection, so use Wi-Fi where you can.</p>
      <p>If you would rather start from a printed book than a screen, the foundation series is on the books page, and both follow the same order.</p>
    </div>
    <div class="panel">
      <h3>Where to begin</h3>
      <ul class="facts">
        <li><span>Foundation</span><strong>Start with the letters book, then sounds, then sentences.</strong></li>
        <li><span>Primary</span><strong>Pick your class, KG1 to 6, and follow the units of your curriculum.</strong></li>
        <li><span>Preparatory</span><strong>Grammar, reading and writing, with questions in the exam style.</strong></li>
        <li><span>Adults</span><strong>A path that starts at the base, at a speed that suits you.</strong></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec sec--tight">
  <div class="wrap">
    <div class="next-link">
      <a class="btn btn-ghost" href="{wa('I would like to know more about the platform, and I am not sure where to start.')}" target="_blank" rel="noopener">Not sure where to start? Message me<span class="sr-only"> (opens in a new tab)</span></a>
    </div>
  </div>
</section>
""",
}

PLATFORM_PAGE = {"ar": AR, "en": EN}
