"""Home page content, Arabic and English."""
from shared import wa, WA, WA_GROUP, FB, IG, TT, YT, PLATFORM, BOOKS, BOOKS_SOCIAL, brand_icon, stroke_icon

PERSONAL = {
    "ar": [("whatsapp", WA, "مستر باسم على واتساب", "01156176205"),
           ("facebook", FB, "مستر باسم على فيسبوك", "@mrbasemhreaz"),
           ("instagram", IG, "مستر باسم على إنستجرام", "@mr.basemhreaz"),
           ("tiktok", TT, "مستر باسم على تيك توك", "@mr.basemhreaz"),
           ("youtube", YT, "مستر باسم على يوتيوب", "@EnglishSavantEG")],
    "en": [("whatsapp", WA, "Mr. Basem on WhatsApp", "01156176205"),
           ("facebook", FB, "Mr. Basem on Facebook", "@mrbasemhreaz"),
           ("instagram", IG, "Mr. Basem on Instagram", "@mr.basemhreaz"),
           ("tiktok", TT, "Mr. Basem on TikTok", "@mrbasemhreaz"),
           ("youtube", YT, "Mr. Basem on YouTube", "@EnglishSavantEG")],
}

GROUP_TILE = {
    "ar": ("whatsapp", WA_GROUP, "جروب الواتساب", "تحديثات الحصص والكتب"),
    "en": ("whatsapp", WA_GROUP, "WhatsApp group", "Lesson and book updates"),
}

# The books brand name stays in Latin inside the Arabic label.
BOOKS_LABELS = {
    "ar": {"facebook": "<span lang=\"en\" dir=\"ltr\">English Savant Books</span><br>على فيسبوك",
           "instagram": "<span lang=\"en\" dir=\"ltr\">English Savant Books</span><br>على إنستجرام"},
    "en": {"facebook": "English Savant Books<br>on Facebook",
           "instagram": "English Savant Books<br>on Instagram"},
}


def tiles(lang):
    """One contact row: his own accounts, the WhatsApp group, then the books
    brand's accounts. A books tile appears only once it has a link."""
    rows = list(PERSONAL[lang]) + [GROUP_TILE[lang]]
    for name, (url, handle) in BOOKS_SOCIAL.items():
        if url:
            rows.append((name, url, BOOKS_LABELS[lang][name], handle))
    out = []
    for name, url, label, handle in rows:
        handle_html = f'<span class="tile-handle" lang="en" dir="ltr">{handle}</span>' if handle else ""
        lang_attr = "" if any(0x600 <= ord(ch) <= 0x6FF for ch in label) else ' lang="en" dir="ltr"'
        out.append(
            f'<a class="tile" href="{url}" target="_blank" rel="noopener">'
            f'<span class="tile-ico">{brand_icon(name)}</span>'
            f'<span class="tile-name"{lang_attr}>{label}</span>'
            f'{handle_html}</a>')
    return "\n      ".join(out)


AR = {
    "title": "مستر باسم حريز | مدرس إنجليزي وتأسيس من الصفر — ENGLISH SAVANT",
    "desc": "باسم حريز (مستر باسم) مدرس لغة إنجليزية وصاحب ENGLISH SAVANT. تأسيس إنجليزي من أول حرف، شرح مناهج المدرسة من KG لإعدادي، وكتب تأسيس مطبوعة، والحجز على واتساب.",
    "h1": "مستر باسم حريز",
    "faq": [
        ("مين مستر باسم حريز؟",
         "مدرس لغة إنجليزية وصاحب ENGLISH SAVANT. بيشرح تأسيس وابتدائي وإعدادي على المنهج المصري، وكمان للكبار اللي بيبدأوا من الصفر."),
        ("من أي سن يبدأ الطفل؟",
         "من ٣ سنين يبدأ بكتاب الحروف. ولو الطفل أكبر ومش عارف الحروف، بيبدأ من نفس الكتاب برضه."),
        ("إيه الفرق بين المستويات التلاتة؟",
         "الحروف: من A لـ Z خطوة خطوة. الأصوات: الطفل يقرأ الكلمة لوحده. الجمل: يحوّل الكلمات لجمل صح."),
        ("أبدأ إنجليزي من الصفر إزاي؟",
         "ابدأ بكتاب الحروف، وبعده الأصوات، وبعده الجمل. ولو عايز شرح مع مدرس، افتح المنصة أو كلّمني على واتساب."),
        ("الكتب بتوصل فين؟",
         "السعر وتفاصيل التوصيل بتبعتلك على واتساب قبل ما نأكد الطلب."),
        ("الحصص بتبقى فين وامتى؟",
         "الحصص والمجموعات في الشرقية. المواعيد بتتظبط على واتساب حسب المجموعة."),
        ("فيه أونلاين ولا لأ؟",
         "أيوه، المنصة فيها شرح ومراجعة واختبار لكل وحدة، وبتفتح من المتصفح على أي موبايل."),
        ("الامتحانات والشهادة؟",
         "في آخر كل وحدة امتحان، وفي آخر الكتاب شهادة. وعلى المنصة اختبارات بتصحيح فوري."),
        ("إزاي أطلب أو أسأل؟",
         "كلّمني على واتساب وقول لي سن الطالب وهدفه، وأنا أقولك تبدأ منين."),
        ("المنصة بتشتغل على الموبايل؟",
         "أيوه، من المتصفح على أي موبايل أو تابلت، ومحتاجة نت."),
    ],
    "body": f"""<main id="main">
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-media">
      <div class="hero-frame">
        <picture>
          <source media="(max-width:860px)" srcset="/assets/portrait-4x5-520.webp 520w, /assets/portrait-4x5-760.webp 760w" sizes="(max-width:560px) calc(100vw - 58px), 434px">
          <img class="portrait" src="/assets/portrait-4x5-760.webp" srcset="/assets/portrait-4x5-520.webp 520w, /assets/portrait-4x5-760.webp 760w" sizes="(max-width:560px) calc(100vw - 58px), 434px" width="760" height="950" alt="مستر باسم حريز، مدرس لغة إنجليزية وصاحب ENGLISH SAVANT" fetchpriority="high" decoding="async">
        </picture>
      </div>
      <div class="hero-media-foot">
        <img class="badge" src="/assets/mark.webp" alt="ENGLISH SAVANT" width="240" height="118">
        <img class="mark" src="/assets/logo-ar-black.webp" alt="مستر باسم حريز" width="470" height="480">
      </div>
      <p class="cap">مدرس لغة إنجليزية · تأسيس وابتدائي وإعدادي</p>
    </div>
    
    <div class="hero-copy">
      <span class="eyebrow">ENGLISH SAVANT · منذ ٢٠٢٢</span>
      <h1>مستر باسم حريز</h1>
      <p class="hero-role">مدرس لغة إنجليزية · صاحب ENGLISH SAVANT</p>
      <p class="lead">تعلّم إنجليزي بفهم وثقة: تأسيس من أول حرف، شرح لمناهج المدرسة، وكتب مطبوعة تعلّم الطالب ليه الإجابة صح.</p>
      <div class="hero-actions">
        <a class="btn btn-peach" href="/platform.html">ابدأ التعلّم</a>
        <a class="btn btn-ghost" href="/books.html">كتب التأسيس</a>
      </div>
      <p class="hero-note">حصص ومجموعات في الشرقية · ومحتوى أونلاين من أي مكان</p>
    </div>
  </div>
</section>

<section class="sec" id="start">
  <div class="wrap">
    <div class="doors">
      <a class="door door--lead" href="/platform.html">
        <span class="door-ico">{stroke_icon('monitor')}</span>
        <h2>اتعلّم معايا</h2>
        <p>المنصة التعليمية: شرح ومراجعة للمناهج المصرية، تأسيس من الصفر، اختبارات تفاعلية ومكتبة فيديو.</p>
        <span class="door-link">افتح المنصة</span>
      </a>
      <a class="door" href="/books.html">
        <span class="door-ico">{stroke_icon('book')}</span>
        <h2>كتب التأسيس</h2>
        <p>سلسلة مطبوعة من ٣ كتب: الحروف، بعدها الأصوات، بعدها الجمل. الطلب على واتساب.</p>
        <span class="door-link">شوف الكتب</span>
      </a>
      <a class="door" href="{wa('السلام عليكم مستر باسم، عايز أسأل عن الحصص أو الكتب.')}" target="_blank" rel="noopener">
        <span class="door-ico">{brand_icon('whatsapp')}</span>
        <h2>كلّمني على واتساب</h2>
        <p>احجز حصتك أو اسأل عن الكتب والمواعيد. الرد على واتساب <span dir="ltr">01156176205</span>.</p>
        <span class="door-link">افتح واتساب</span>
      </a>
    </div>
  </div>
</section>

<section class="sec sec--paper" id="about">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">نبذة</span>
      <h2>مين مستر باسم حريز؟</h2>
      <p>أنا باسم حريز، مدرس لغة إنجليزية. بدأت ENGLISH SAVANT سنة ٢٠٢٢ بفكرة واحدة: الطالب يستحق حصة تبني الفهم من الأساس، وتخليه يستخدم اللغة بنفسه بدل ما يحفظها.</p>
      <p>بدرّس التأسيس والمرحلة الابتدائية والإعدادية على المنهج المصري، وكمان الكبار اللي بيبدأوا من الصفر. هدف الحصة إن الطالب يفهم ليه الإجابة صح، ويقدر يوصلها لوحده بعد كده.</p>
      <p>وعشان التعلّم ميقفش عند الحصة، الشرح والتدريبات موجودين على منصة أونلاين، والتأسيس بقى سلسلة كتب مطبوعة.</p>
    </div>
    <div class="panel">
      <h3>باختصار</h3>
      <ul class="facts">
        <li><span>الاسم</span><strong>مستر باسم حريز · Mr. Basem Hreaz</strong></li>
        <li><span>الشغل</span><strong>مدرس لغة إنجليزية</strong></li>
        <li><span>المراحل</span><strong>تأسيس · ابتدائي · إعدادي · كبار</strong></li>
        <li><span>المنهج</span><strong>المناهج المصرية</strong></li>
        <li><span>المكان</span><strong>قراجة، كفر صقر، الشرقية</strong></li>
        <li><span>البراند</span><strong lang="en" dir="ltr">ENGLISH SAVANT</strong></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec" id="paths">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">البداية</span>
      <h2>تعلّم إنجليزي: تبدأ إزاي؟</h2>
      <p class="lead">اختار الطريق اللي يشبه مستواك، وكل طريق بيوديك للمكان الصح.</p>
    </div>
    <div class="paths">
      <article class="path">
        <span class="path-n">١</span>
        <h3>من الصفر: تأسيس</h3>
        <p>لو لسه في أول الطريق: الحروف وصوتها وأول كلمات، وبعدها الأصوات، وبعدها الجمل — بالترتيب ده.</p>
        <a class="link" href="/books.html">كتب التأسيس</a>
      </article>
      <article class="path">
        <span class="path-n">٢</span>
        <h3>منهج المدرسة</h3>
        <p>لو معاك منهج وعايز تثبته: شرح ومراجعة واختبار لكل وحدة، من KG١ لإعدادي، على المنصة.</p>
        <a class="link" href="/platform.html">افتح المنصة</a>
      </article>
      <article class="path">
        <span class="path-n">٣</span>
        <h3>كبار ومبتدئين</h3>
        <p>لو بتبدأ إنجليزي لأول مرة أو بعد سنين، فيه مسار بيبدأ من الأساس وبسرعة تناسبك.</p>
        <a class="link" href="/platform.html">مسار الكبار</a>
      </article>
    </div>
  </div>
</section>

<section class="sec sec--paper" id="contact">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">تواصل</span>
      <h2>كلّمني أو تابعني</h2>
      <p class="lead">كل الحسابات دي رسمية: حسابات مستر باسم، وحسابات كتب English Savant Books.</p>
    </div>
    <div class="contact-grid">
      {tiles('ar')}
    </div>
    <a class="group-cta" href="{WA_GROUP}" target="_blank" rel="noopener">
      <span class="group-ico">{brand_icon('whatsapp')}</span>
      <span class="group-txt"><strong>انضم لجروب الواتساب</strong><span>تحديثات الحصص والكتب والمواعيد بتوصل على الجروب.</span></span>
      <span class="group-go">افتح الجروب</span>
    </a>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">أسئلة سريعة</span>
      <h2>أسئلة بتتكرر</h2>
    </div>
    <div class="faq">
      <details><summary>مين مستر باسم حريز؟</summary><p>مدرس لغة إنجليزية وصاحب ENGLISH SAVANT. بيشرح تأسيس وابتدائي وإعدادي على المنهج المصري، وكمان للكبار اللي بيبدأوا من الصفر.</p></details>
      <details><summary>من أي سن يبدأ الطفل؟</summary><p>من ٣ سنين يبدأ بكتاب الحروف. ولو الطفل أكبر ومش عارف الحروف، بيبدأ من نفس الكتاب برضه.</p></details>
      <details><summary>إيه الفرق بين المستويات التلاتة؟</summary><p>الحروف: من A لـ Z خطوة خطوة. الأصوات: الطفل يقرأ الكلمة لوحده. الجمل: يحوّل الكلمات لجمل صح.</p></details>
      <details><summary>أبدأ إنجليزي من الصفر إزاي؟</summary><p>ابدأ بكتاب الحروف، وبعده الأصوات، وبعده الجمل. ولو عايز شرح مع مدرس، افتح المنصة أو كلّمني على واتساب.</p></details>
      <details><summary>الكتب بتوصل فين؟</summary><p>السعر وتفاصيل التوصيل بتبعتلك على واتساب قبل ما نأكد الطلب.</p></details>
      <details><summary>الحصص بتبقى فين وامتى؟</summary><p>الحصص والمجموعات في الشرقية. المواعيد بتتظبط على واتساب حسب المجموعة.</p></details>
      <details><summary>فيه أونلاين ولا لأ؟</summary><p>أيوه، المنصة فيها شرح ومراجعة واختبار لكل وحدة، وبتفتح من المتصفح على أي موبايل.</p></details>
      <details><summary>الامتحانات والشهادة؟</summary><p>في آخر كل وحدة امتحان، وفي آخر الكتاب شهادة. وعلى المنصة اختبارات بتصحيح فوري.</p></details>
      <details><summary>إزاي أطلب أو أسأل؟</summary><p>كلّمني على واتساب وقول لي سن الطالب وهدفه، وأنا أقولك تبدأ منين.</p></details>
      <details><summary>المنصة بتشتغل على الموبايل؟</summary><p>أيوه، من المتصفح على أي موبايل أو تابلت، ومحتاجة نت.</p></details>
    </div>
  </div>
</section>
""",
}

EN = {
    "title": "Mr. Basem Hreaz | English teacher and foundation English",
    "desc": "Mr. Basem Hreaz, English teacher in Egypt and founder of ENGLISH SAVANT: foundation English from the first letter, school English from KG to prep, printed books.",
    "h1": "Mr. Basem Hreaz",
    "faq": [
        ("Who is Mr. Basem Hreaz?",
         "An English teacher and the founder of ENGLISH SAVANT. He teaches foundation, primary and preparatory English on the Egyptian curriculum, and adults starting from zero."),
        ("What age can a child start?",
         "From 3 years old with the Letters book. An older child who does not know the letters starts from the same book."),
        ("What is the difference between the three levels?",
         "Letters takes A to Z step by step. Sounds gets the child reading words alone. Sentences turns words into correct sentences."),
        ("How do I start English from zero?",
         "Start with the Letters book, then Sounds, then Sentences. If you want a teacher alongside, open the platform or message me on WhatsApp."),
        ("Where do the books ship?",
         "Price and delivery details come to you on WhatsApp before the order is confirmed."),
        ("Where and when are the lessons?",
         "Lessons and groups are in Sharqia. Times are arranged on WhatsApp depending on the group."),
        ("Is there anything online?",
         "Yes. The platform has lessons, revision and a test for every unit, and opens in the browser on any phone."),
        ("Exams and certificates?",
         "Every unit ends with a test, and each book ends with a certificate. The platform marks tests instantly."),
        ("How do I order or ask?",
         "Message me on WhatsApp with the student's age and goal, and I will tell you where to start."),
        ("Does the platform work on a phone?",
         "Yes. It opens in the browser on any phone or tablet, and needs internet."),
    ],
    "body": f"""<main id="main">
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-media">
      <div class="hero-frame">
        <picture>
          <source media="(max-width:860px)" srcset="/assets/portrait-4x5-520.webp 520w, /assets/portrait-4x5-760.webp 760w" sizes="92vw">
          <img class="portrait" src="/assets/portrait-4x5-760.webp" srcset="/assets/portrait-4x5-520.webp 520w, /assets/portrait-4x5-760.webp 760w" sizes="(max-width:860px) 92vw, 430px" width="760" height="950" alt="Mr. Basem Hreaz, English teacher and founder of ENGLISH SAVANT" fetchpriority="high" decoding="async">
        </picture>
      </div>
      <div class="hero-media-foot">
        <img class="badge" src="/assets/mark.webp" alt="ENGLISH SAVANT" width="240" height="118">
        <img class="mark" src="/assets/logo-ar-black.webp" alt="Mr. Basem Hreaz" width="470" height="480">
      </div>
      <p class="cap">English teacher · foundation, primary and preparatory</p>
    </div>
    
    <div class="hero-copy">
      <span class="eyebrow">ENGLISH SAVANT · EST 2022</span>
      <h1>Mr. Basem Hreaz</h1>
      <p class="hero-role">English teacher · founder of ENGLISH SAVANT</p>
      <p class="lead">Learn English with understanding and confidence: a real foundation from the first letter, the school curriculum explained, and printed books that teach why an answer is right.</p>
      <div class="hero-actions">
        <a class="btn btn-peach" href="/en/platform.html">Start learning</a>
        <a class="btn btn-ghost" href="/en/books.html">Foundation books</a>
      </div>
      <p class="hero-note">Lessons and groups in Sharqia, Egypt · and online from anywhere</p>
    </div>
  </div>
</section>

<section class="sec" id="start">
  <div class="wrap">
    <div class="doors">
      <a class="door door--lead" href="/en/platform.html">
        <span class="door-ico">{stroke_icon('monitor')}</span>
        <h2>Learn with me</h2>
        <p>The learning platform: lessons and revision for the Egyptian curriculum, a start-from-zero path, practice tests and a video library.</p>
        <span class="door-link">Open the platform</span>
      </a>
      <a class="door" href="/en/books.html">
        <span class="door-ico">{stroke_icon('book')}</span>
        <h2>Foundation books</h2>
        <p>A printed series in three books: letters, then sounds, then sentences. Ordered on WhatsApp.</p>
        <span class="door-link">See the books</span>
      </a>
      <a class="door" href="{wa('السلام عليكم مستر باسم، عايز أسأل عن الحصص أو الكتب.')}" target="_blank" rel="noopener">
        <span class="door-ico">{brand_icon('whatsapp')}</span>
        <h2>Message me on WhatsApp</h2>
        <p>Book a lesson, or ask about the books and the times. Replies on WhatsApp <span dir="ltr">01156176205</span>.</p>
        <span class="door-link">Open WhatsApp</span>
      </a>
    </div>
  </div>
</section>

<section class="sec sec--paper" id="about">
  <div class="wrap about-grid">
    <div class="about-copy">
      <span class="kicker">About</span>
      <h2>Who is Mr. Basem Hreaz?</h2>
      <p>I am Basem Hreaz, an English teacher. I started ENGLISH SAVANT in 2022 around one idea: a student deserves a lesson that builds understanding from the base and gets them using the language themselves, instead of memorising it.</p>
      <p>I teach foundation, primary and preparatory English on the Egyptian curriculum, and adults who are starting from zero. The goal of a lesson is that a student understands why an answer is right, and can reach it alone next time.</p>
      <p>Learning should not stop at the lesson, so the explanations and practice also live on an online platform, and the foundation path became a printed series of books.</p>
    </div>
    <div class="panel">
      <h3>At a glance</h3>
      <ul class="facts">
        <li><span>Name</span><strong>Mr. Basem Hreaz</strong></li>
        <li><span>Role</span><strong>English teacher</strong></li>
        <li><span>Stages</span><strong>Foundation · primary · preparatory · adults</strong></li>
        <li><span>Curriculum</span><strong>Egyptian national curriculum</strong></li>
        <li><span>Based in</span><strong>Qaraga, Kafr Saqr, Sharqia, Egypt</strong></li>
        <li><span>Brand</span><strong>ENGLISH SAVANT</strong></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec" id="paths">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">Starting out</span>
      <h2>Learn English: where do you start?</h2>
      <p class="lead">Pick the path that matches your level. Each one takes you straight to the right place.</p>
    </div>
    <div class="paths">
      <article class="path">
        <span class="path-n">1</span>
        <h3>From zero: foundation</h3>
        <p>If you are at the very beginning: the letters, their sounds and your first words, then sounds, then sentences, in that order.</p>
        <a class="link" href="/en/books.html">Foundation books</a>
      </article>
      <article class="path">
        <span class="path-n">2</span>
        <h3>Your school curriculum</h3>
        <p>If you have a school book to keep up with: a lesson, revision and a test for every unit, KG1 to prep 3, on the platform.</p>
        <a class="link" href="/en/platform.html">Open the platform</a>
      </article>
      <article class="path">
        <span class="path-n">3</span>
        <h3>Adults and beginners</h3>
        <p>Starting English for the first time, or after years away: a path that begins at the base, at a speed that suits you.</p>
        <a class="link" href="/en/platform.html">The adults path</a>
      </article>
    </div>
  </div>
</section>

<section class="sec sec--paper" id="contact">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">Contact</span>
      <h2>Message me or follow</h2>
      <p class="lead">All of these accounts are official: Mr. Basem's own, and the English Savant Books accounts.</p>
    </div>
    <div class="contact-grid">
      {tiles('en')}
    </div>
    <a class="group-cta" href="{WA_GROUP}" target="_blank" rel="noopener">
      <span class="group-ico">{brand_icon('whatsapp')}</span>
      <span class="group-txt"><strong>Join the WhatsApp group</strong><span>Lesson updates, new books and dates land in the group.</span></span>
      <span class="group-go">Open the group</span>
    </a>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="sec-head">
      <span class="kicker">Quick answers</span>
      <h2>Common questions</h2>
    </div>
    <div class="faq">
      <details><summary>Who is Mr. Basem Hreaz?</summary><p>An English teacher and the founder of ENGLISH SAVANT. He teaches foundation, primary and preparatory English on the Egyptian curriculum, and adults starting from zero.</p></details>
      <details><summary>What age can a child start?</summary><p>From 3 years old with the Letters book. An older child who does not know the letters starts from the same book.</p></details>
      <details><summary>What is the difference between the three levels?</summary><p>Letters takes A to Z step by step. Sounds gets the child reading words alone. Sentences turns words into correct sentences.</p></details>
      <details><summary>How do I start English from zero?</summary><p>Start with the Letters book, then Sounds, then Sentences. If you want a teacher alongside, open the platform or message me on WhatsApp.</p></details>
      <details><summary>Where do the books ship?</summary><p>Price and delivery details come to you on WhatsApp before the order is confirmed.</p></details>
      <details><summary>Where and when are the lessons?</summary><p>Lessons and groups are in Sharqia. Times are arranged on WhatsApp depending on the group.</p></details>
      <details><summary>Is there anything online?</summary><p>Yes. The platform has lessons, revision and a test for every unit, and opens in the browser on any phone.</p></details>
      <details><summary>Exams and certificates?</summary><p>Every unit ends with a test, and each book ends with a certificate. The platform marks tests instantly.</p></details>
      <details><summary>How do I order or ask?</summary><p>Message me on WhatsApp with the student's age and goal, and I will tell you where to start.</p></details>
      <details><summary>Does the platform work on a phone?</summary><p>Yes. It opens in the browser on any phone or tablet, and needs internet.</p></details>
    </div>
  </div>
</section>
""",
}

HOME = {"ar": AR, "en": EN}
