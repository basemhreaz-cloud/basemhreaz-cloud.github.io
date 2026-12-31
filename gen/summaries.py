"""ملخص انجليزي [الصف] — one page per grade that owns the summary query.

Every lesson and grammar point below is read from that grade's own unit pages on
this site, so a summary can never drift from what is actually taught.
Units are (term, number, lessons, grammar, unit page).
"""
from shared import wa

T1, T2 = "الترم الأول", "الترم الثاني"

DATA = {
    "g1": {
        "file": "summary-english-g1.html", "name": "أولى ابتدائي", "long": "الصف الأول الابتدائي",
        "units": [
            (T1, 1, "Greetings · Phonics · Around my Classroom", "الحروف وأصواتها من أول وحدة", "english-g1-u1.html"),
            (T1, 2, "In the Garden · Shapes and Colors", "الألوان والأشكال", "english-g1-u2.html"),
            (T1, 3, "Who's in My Family? · Numbers from 1 to 5", "العيلة والأرقام من ١ لـ ٥", "english-g1-u3.html"),
            (T1, 4, "Head to Toe · My 5 senses", "أعضاء الجسم والحواس", "english-g1-u4.html"),
            (T1, 5, "Welcome to the Farm · Numbers From 6 to 10", "أرقام ٦ لـ ١٠", "english-g1-u5.html"),
            (T1, 6, "Welcome to the Jungle · My Pets", "الحيوانات والحيوانات الأليفة", "english-g1-u6.html"),
            (T2, 1, "Days of the Week · Letters W, Q, V, Z · Meals", "أيام الأسبوع والوجبات", "english-g1-t2-u1.html"),
            (T2, 2, "How Do You Feel? · am / is / are · Numbers 11-20", "am / is / are", "english-g1-t2-u2.html"),
            (T2, 3, "Months of the Year · Short a Rhymes · Seasons", "الشهور والفصول و short a / e", "english-g1-t2-u3.html"),
            (T2, 4, "Rooms in My House · Short i and o Rhymes", "أوضة البيت و short i / o", "english-g1-t2-u4.html"),
            (T2, 5, "Places in My Town · Short u Rhymes · can", "short u و can", "english-g1-t2-u5.html"),
            (T2, 6, "Story Elements · The Story · The Moral", "عناصر القصة", "english-g1-t2-u6.html"),
        ], "others": ["g2"],
    },
    "g2": {
        "file": "summary-english-g2.html", "name": "تانية ابتدائي", "long": "الصف الثاني الابتدائي",
        "units": [
            (T1, 1, "Classroom Greetings · Around the Classroom", "كلمات الفصل والتحية", "english-g2-t1-u1.html"),
            (T1, 2, "Colors and Shapes · Short o and Short u · Numbers", "short o و short u", "english-g2-t1-u2.html"),
            (T1, 3, "Actions in the Classroom · Classroom Routines", "الأفعال والروتين", "english-g2-t1-u3.html"),
            (T1, 4, "My Family · Long o and u · The th Sound", "long o / u و th", "english-g2-t1-u4.html"),
            (T1, 5, "My Home · Home Actions · sh and th · Where Is It?", "sh و th", "english-g2-t1-u5.html"),
            (T1, 6, "غرف البيت · There is / There are · صوت ch", "There is / There are و ch", "english-g2-t1-u6.html"),
            (T2, 1, "In the Park · Long a and i · Keep the Park Clean", "long a و long i", "english-g2-t2-u1.html"),
            (T2, 2, "At the Stationery Shop · There are / There aren't", "There are / There aren't", "english-g2-t2-u2.html"),
            (T2, 3, "Sports and Play · Final Blends -mp, -ft, -lt · Plural -s", "الجمع بـ -s", "english-g2-t2-u3.html"),
            (T2, 4, "Transportation · Long Vowels and Final Blends", "المواصلات والمدود", "english-g2-t2-u4.html"),
            (T2, 5, "At the Pyramids · Final Blends -nd and -sk · The Sphinx", "الأصوات الأخيرة -nd / -sk", "english-g2-t2-u5.html"),
            (T2, 6, "في البيت والطريق · في الجنينة · كلمات القصة", "كلمات القصة وجُملها", "english-g2-t2-u6.html"),
        ], "others": ["g1", "g3"],
    },
    "g3": {
        "file": "summary-english-g3.html", "name": "تالتة ابتدائي", "long": "الصف الثالث الابتدائي",
        "units": [
            (T1, 1, "Hello! · Digraph wh · My Friend · My Day", "صوت wh", "english-g3-t1-u1.html"),
            (T1, 2, "My Family · Jobs · صوت ph", "الوظائف و ph", "english-g3-t1-u2.html"),
            (T1, 3, "Youssef's Busy Day · Laila's Holiday · الماضي البسيط", "الماضي البسيط", "english-g3-t1-u3.html"),
            (T1, 4, "Sara at the Park · Linking Words · Past Simple", "أدوات الربط و Past Simple", "english-g3-t1-u4.html"),
            (T1, 5, "Chores and Teamwork · Hard g · Soft g", "Hard g / Soft g", "english-g3-t1-u5.html"),
            (T1, 6, "Samer's Goal · Mona and Her Bike · I Did It!", "قراءة وقصة", "english-g3-t1-u6.html"),
            (T2, 1, "Safety at Home · Safety in the Street · A Safety Guide", "الأمان في البيت والشارع", "english-g3-t2-u1.html"),
            (T2, 2, "Food for Energy · Healthy Food · Staying Healthy", "الأكل الصحي", "english-g3-t2-u2.html"),
            (T2, 3, "A True Hero · Magic e · Officer Asmaa", "Magic e", "english-g3-t2-u3.html"),
            (T2, 4, "What is Technology? · Using Technology Safely", "التكنولوجيا", "english-g3-t2-u4.html"),
            (T2, 5, "Discovering Habitats · Describing Animals · What Can Animals Do?", "وصف الحيوانات و can", "english-g3-t2-u5.html"),
            (T2, 6, "The Honest Choice", "قصة وقراءة", "english-g3-t2-u6.html"),
        ], "others": ["g2", "g4"],
    },
    "g4": {
        "file": "summary-english-g4.html", "name": "رابعة ابتدائي", "long": "الصف الرابع الابتدائي",
        "units": [
            (T2, 1, "Places in the Environment · City Life and Village Life · A Trip to the Nile · Silent k and l · A Letter from the Mountains", "The Past Simple", "english-g4-t2-u1.html"),
            (T2, 2, "The 3Rs · Go Green · Saving Resources · Saving Our Planet Earth", "Conjunctions", "english-g4-t2-u2.html"),
            (T2, 3, "Sharing with Families · Shopping for a Picnic · A School Picnic · Reem Helps her Mom", "Countable and Uncountable", "english-g4-t2-u3.html"),
            (T2, 4, "A Day with Family and Friends · End-of-Year Party · Zein's Birthday Celebration · Labor Day and Sinai Liberation Day", "Adjectives", "english-g4-t2-u4.html"),
            (T2, 5, "Land of History and Heritage · A Wonderful Vacation in Dahab · A Fun Day in Port Said and Port Fouad · Hello from Dahab!", "Should / Shouldn't، و oi / oy", "english-g4-t2-u5.html"),
            (T2, 6, "القصة من أولها لآخرها: البداية، الوسط، العجوز والطيارة، النهاية والمغزى", "عناصر القصة والكلمات", "english-g4-t2-u6.html"),
        ], "others": ["g3", "g5"],
    },
    "g5": {
        "file": "summary-english-g5.html", "name": "خامسة ابتدائي", "long": "الصف الخامس الابتدائي",
        "units": [
            (T2, 1, "Hobbies Make us Shine! · Hobbies Really Count! · The Hobby Club · Steps to Start a Hobby", "can / could، و -ment / -ship", "english-g5-t2-u1.html"),
            (T2, 2, "Fady's Check-Up · The First Aid Kit at School · Hospital 57-3-57 · Healthy Tip Bookmark", "have to / must / mustn't، و -able / -ible", "english-g5-t2-u2.html"),
            (T2, 3, "Last-Minute Packing · A Special Trip Home · Our School Camping Trip · Email Invitation", "going to، و -ly", "english-g5-t2-u3.html"),
            (T2, 4, "How Animals Help Us · Amazing Helpers · A Day on the Farm · The Farmer's Feathered Friend", "المضارع البسيط والمضارع المستمر", "english-g5-t2-u4.html"),
            (T2, 5, "A Trip to the Planetarium · Sara Sabry: Reaching for the Stars · The Planet Project · A Dream in Space", "المقارنة والتفضيل", "english-g5-t2-u5.html"),
        ], "others": ["g4", "g6"],
    },
    "g6": {
        "file": "summary-english-g6.html", "name": "سادسة ابتدائي", "long": "الصف السادس الابتدائي",
        "units": [
            (T2, 1, "Celebrating Creativity · Every Frame Tells a Story · The Art Exhibition · My Clay Vase and the Grand Egyptian Museum", "أزواج العطف: either…or / neither…nor / both…and", "english-g6-t2-u1.html"),
            (T2, 2, "Wonderful Inventions · The Egyptian Loom · The Story of the First Clock · A visit to the Aswan Dam", "ضمائر الوصل: who / whose / which / that", "english-g6-t2-u2.html"),
            (T2, 3, "Tuna el-Gebel · The Temple of Dakka · Deir el-Medina · Wadi El-Hitan", "المضارع التام (Present Perfect)", "english-g6-t2-u3.html"),
            (T2, 4, "Egypt's New Landscape · Egypt's Industry · Egypt Past and Present · New Alamein City و Luxor Temple", "used to", "english-g6-t2-u4.html"),
            (T2, 5, "Cairo Metro · Egypt's New Monorail and Electric Buses · Eco-friendly Transportation · Smart and Green Transportation", "الشرط الأول (First Conditional)", "english-g6-t2-u5.html"),
        ], "others": ["g5"],
    },
}


def _rows(units):
    out = []
    for term, n, lessons, grammar, link in units:
        out.append(f"""      <tr>
        <td data-label="الترم">{term}</td>
        <td data-label="الوحدة"><b>{n}</b></td>
        <td data-label="الدروس">{lessons}</td>
        <td data-label="القاعدة">{grammar}</td>
        <td data-label="الشرح"><a class="link" href="/{link}">الوحدة كاملة</a></td>
      </tr>""")
    return "\n".join(out)


def _page(key):
    g = DATA[key]
    terms = "الترم الأول والثاني" if len({u[0] for u in g["units"]}) > 1 else "الترم الثاني"
    other_links = "".join(
        f'<a class="btn btn-ghost" href="/{DATA[o]["file"]}">ملخص انجليزي {DATA[o]["name"]}</a>'
        for o in g["others"])
    return {"ar": {
        "title": f"ملخص انجليزي {g['name']} {terms}: الوحدات والقواعد | مستر باسم",
        "desc": f"ملخص انجليزي {g['name']} {terms}: كل وحدة ودروسها والقاعدة اللي فيها، "
                f"بالترتيب وبنفس منهج {g['long']}، مع أسئلة على المنصة بتصحيح فوري.",
        "h1": f"ملخص انجليزي {g['name']} — {terms}",
        "faq": [
            ("الملخص ده هو كتاب المدرسة؟",
             f"لأ. ده ملخص مرتب للي بيتشرح في منهج {g['long']} {terms}، مكتوب بالمصري وبنفس ترتيب الوحدات، "
             "والشرح الكامل لكل وحدة على صفحتها."),
            ("فيه تدريب بعد الملخص؟",
             "أيوه. كل وحدة ليها أسئلة على المنصة بتصحيح فوري، فتقدر تعرف غلطك في نفس اللحظة بدل ما تستنى الامتحان."),
            ("أذاكر الملخص ده الأول ولا الوحدات؟",
             "الملخص للترتيب والمراجعة السريعة قبل الامتحان. أول مرة تذاكر، ذاكر الوحدة من صفحتها، "
             "وبعدين ارجع للملخص يثبّت اللي فهمته."),
            ("الملخص بيغطي القواعد بس ولا الكلمات كمان؟",
             "الاتنين. كل وحدة مكتوب جنبها القاعدة اللي فيها، والدروس اللي جواها كلماتها وقراءتها على صفحة الوحدة."),
        ],
        "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><a href="/primary-english.html">ابتدائي</a><span class="sep">/</span><span>ملخص انجليزي {g['name']}</span></nav>
  <div class="page-head">
    <h1>ملخص انجليزي {g['name']} — {terms}</h1>
    <p class="lead">كل وحدات {g['long']} {terms} في صفحة واحدة: دروس كل وحدة، والقاعدة اللي فيها، وإزاي تراجعها قبل الامتحان. الترتيب هنا هو ترتيب المنهج نفسه.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="/primary-practice.html">اختبر نفسك على المنصة</a>
      <a class="btn btn-ghost" href="/primary-english.html">شرح الابتدائي كله</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الملخص</span><h2>الوحدات، وكل وحدة فيها إيه</h2></div>
    <p>اقرا الصف كله من فوق لتحت. العمود اللي فيه القاعدة هو اللي هتلاقيه في الامتحان: كل وحدة بتبني قاعدة.</p>
    <div class="table-wrap">
    <table class="tbl">
      <thead><tr><th>الترم</th><th>الوحدة</th><th>الدروس</th><th>القاعدة</th><th>الشرح</th></tr></thead>
      <tbody>
{_rows(g['units'])}
      </tbody>
    </table>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">المراجعة</span><h2>إزاي تراجع في آخر الترم</h2></div>
    <ol>
      <li>خد الوحدات بالترتيب اللي فوق. كل وحدة مبنية على اللي قبلها، ولو قفزت، القاعدة اللي بعدها هتبقى غريبة.</li>
      <li>لكل وحدة: افتح صفحتها، اقرا الدروس، وبعدين راجع القاعدة لوحدها في الملخص ده.</li>
      <li>بعد كل وحدة، حل أسئلتها على المنصة. التصحيح فوري، فالغلط بيظهر في نفس اللحظة.</li>
      <li>قبل الامتحان بيومين، اقرا الملخص ده كله من غير ما تفتح الوحدات، ولو حاجة وقفتك ارجع لصفحة الوحدة.</li>
    </ol>
    <p><a class="btn btn-primary" href="/primary-practice.html">تدريبات وامتحانات على المنصة</a></p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">كمان</span><h2>صفحات تانية تفيدك</h2></div>
    <p>{other_links}</p>
    <p><a class="btn btn-ghost" href="/explanation.html">شرح الإنجليزي من الأول</a>
       <a class="btn btn-ghost" href="/lesson-explanation.html">شرح الدرس خطوة خطوة</a>
       <a class="btn btn-ghost" href="/platform.html">منصة انجليزي اونلاين</a>
       <a class="btn btn-ghost" href="/lessons-english-{key}.html">شرح دروس {g['name']}</a>
       <a class="btn btn-ghost" href="/books-prices.html">اسعار كتب التأسيس</a></p>
  </div>
</section>
"""}}


SUMMARY_G1 = _page("g1")
SUMMARY_G2 = _page("g2")
SUMMARY_G3 = _page("g3")
SUMMARY_G4 = _page("g4")
SUMMARY_G5 = _page("g5")
SUMMARY_G6 = _page("g6")

# ---------------------------------------------------------------- دروس (lessons)
LESSON_NAMES = {
    "g1": "أولى ابتدائي", "g2": "تانية ابتدائي", "g3": "تالتة ابتدائي",
    "g4": "رابعة ابتدائي", "g5": "خامسة ابتدائي", "g6": "سادسة ابتدائي",
}


def _lesson_rows(units):
    out = []
    for term, n, lessons, grammar, link in units:
        out.append(f"""      <tr>
        <td data-label="الترم">{term}</td>
        <td data-label="الوحدة"><b>{n}</b></td>
        <td data-label="الدروس">{lessons}</td>
        <td data-label="اللي بتثبته">{grammar}</td>
        <td data-label="الشرح"><a class="link" href="/{link}">شرح الوحدة</a></td>
      </tr>""")
    return "\n".join(out)


def _lessons_page(key):
    g = DATA[key]
    terms = "الترم الأول والثاني" if len({u[0] for u in g["units"]}) > 1 else "الترم الثاني"
    others = "".join(
        f'<a class="btn btn-ghost" href="/lessons-english-{o}.html">دروس {LESSON_NAMES[o]}</a>'
        for o in g["others"] if o in LESSON_NAMES)
    _faq_html = "\n".join(
        f'      <details><summary>{q}</summary><p>{a}</p></details>'
        for q, a in [
            (f"دروس انجليزي {g['name']} بتتشرح إزاي؟",
             "كل وحدة ليها صفحة فيها دروسها واحد واحد بالترتيب، والشرح بالمصري والكلمات بالإنجليزي، "
             "وبعد كل وحدة أسئلة على المنصة بتصحيح فوري."),
            ("أذاكر الدرس إزاي عشان مينساش؟",
             "اقرا الدرس مرة بتركيز، وبعدها حل أسئلة الوحدة على المنصة في نفس اليوم. الغلط بيظهر فورًا، "
             "فراجع الدرس اللي غلطت فيه بس، مش الوحدة كلها."),
            ("لازم أمشي على ترتيب الدروس؟",
             "أيوه. كل درس بياخد من اللي قبله، وخصوصًا دروس الأصوات والقواعد. لو قفزت درس، "
             "اللي بعده هيبقى أصعب من غير داعي."),
            ("فيه شرح لكل درس لوحده ولا الوحدة كلها مع بعض؟",
             "الوحدة كاملة في صفحة واحدة، ودروسها جوّاها واحد ورا التاني. تقدر تفتح الدرس اللي محتاجه "
             "من نفس الصفحة."),
        ])
    answer = (f"شرح دروس انجليزي {g['name']} {terms}: كل وحدة بدروسها بالترتيب، وكل درس وشرحه على صفحة الوحدة، "
              f"والقاعدة اللي الدرس بيثبتها. الدروس ماشية على منهج {g['long']} نفسه، "
              "وبعد كل وحدة أسئلة على المنصة بتصحيح فوري.")
    return {"ar": {
        "answer": answer,
        "title": f"شرح دروس انجليزي {g['name']} {terms} — درس درس | مستر باسم حريز",
        "desc": f"شرح دروس انجليزي {g['name']} {terms}: دروس كل وحدة بالترتيب، والقاعدة اللي كل درس بيثبتها، "
                f"ولينك شرح كل وحدة على المنصة، وأسئلة بتصحيح فوري.",
        "h1": f"شرح دروس انجليزي {g['name']} — {terms}",
        "faq": [
            (f"دروس انجليزي {g['name']} بتتشرح إزاي؟",
             "كل وحدة ليها صفحة فيها دروسها واحد واحد بالترتيب، والشرح بالمصري والكلمات بالإنجليزي، "
             "وبعد كل وحدة أسئلة على المنصة بتصحيح فوري."),
            ("أذاكر الدرس إزاي عشان مينساش؟",
             "اقرا الدرس مرة بتركيز، وبعدها حل أسئلة الوحدة على المنصة في نفس اليوم. الغلط بيظهر فورًا، "
             "فراجع الدرس اللي غلطت فيه بس، مش الوحدة كلها."),
            ("لازم أمشي على ترتيب الدروس؟",
             "أيوه. كل درس بياخد من اللي قبله، وخصوصًا دروس الأصوات والقواعد. لو قفزت درس، "
             "اللي بعده هيبقى أصعب من غير داعي."),
            ("فيه شرح لكل درس لوحده ولا الوحدة كلها مع بعض؟",
             "الوحدة كاملة في صفحة واحدة، ودروسها جوّاها واحد ورا التاني. تقدر تفتح الدرس اللي محتاجه "
             "من نفس الصفحة."),
        ],
        "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><a href="/primary-english.html">ابتدائي</a><span class="sep">/</span><span>دروس {g['name']}</span></nav>
  <div class="page-head">
    <h1>شرح دروس انجليزي {g['name']} — {terms}</h1>
    <p class="answer">{answer}</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="/primary-practice.html">حل أسئلة الدروس</a>
      <a class="btn btn-ghost" href="/summary-english-{key}.html">ملخص {g['name']}</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الدروس</span><h2>دروس كل وحدة، واللي بتثبته</h2></div>
    <div class="table-wrap">
    <table class="tbl">
      <thead><tr><th>الترم</th><th>الوحدة</th><th>الدروس</th><th>اللي بتثبته</th><th>الشرح</th></tr></thead>
      <tbody>
{_lesson_rows(g['units'])}
      </tbody>
    </table>
    </div>
  </div>
</section>

<section class="sec sec--paper">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">المذاكرة</span><h2>إزاي تذاكر الدرس صح</h2></div>
    <ol>
      <li>افتح صفحة الوحدة، واقرا الدرس مرة واحدة من غير ما تحل.</li>
      <li>حل أسئلة الوحدة على المنصة في نفس اليوم. التصحيح فوري.</li>
      <li>ارجع للدرس اللي غلطت فيه بس، واقرا الجزء ده تاني.</li>
      <li>قبل الامتحان، راجع من <a href="/summary-english-{key}.html">ملخص {g['name']}</a> بدل ما تعيد كل حاجة.</li>
    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">أسئلة</span><h2>أسئلة بتتكرر</h2></div>
    <div class="faq">
{_faq_html}
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">كمان</span><h2>صفحات تانية</h2></div>
    <p>{others}</p>
    <p><a class="btn btn-ghost" href="/lesson-explanation.html">شرح الدرس خطوة خطوة</a>
       <a class="btn btn-ghost" href="/platform.html">منصة انجليزي اونلاين</a></p>
  </div>
</section>
"""}}


LESSONS_PAGES = {k: _lessons_page(k) for k in DATA}
