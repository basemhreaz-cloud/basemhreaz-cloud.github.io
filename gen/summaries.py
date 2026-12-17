"""ملخص انجليزي [الصف] — one page per grade that owns the summary query.

Every lesson and every grammar point below is read from that grade's own unit
pages on this site, so the summary can never drift from what is taught.
"""
from shared import wa

G4_UNITS = [
    (1, "Places in the Environment · City Life and Village Life · A Trip to the Nile · Silent k and l · A Letter from the Mountains",
     "The Past Simple", "english-g4-t2-u1.html"),
    (2, "The 3Rs · Go Green · Saving Resources · Saving Our Planet Earth",
     "Conjunctions", "english-g4-t2-u2.html"),
    (3, "Sharing with Families · Shopping for a Picnic · A School Picnic · Reem Helps her Mom",
     "Countable and Uncountable", "english-g4-t2-u3.html"),
    (4, "A Day with Family and Friends · End-of-Year Party · Zein's Birthday Celebration · Labor Day and Sinai Liberation Day",
     "Adjectives", "english-g4-t2-u4.html"),
    (5, "Land of History and Heritage · A Wonderful Vacation in Dahab · A Fun Day in Port Said and Port Fouad · Hello from Dahab!",
     "Should / Shouldn't، و oi / oy", "english-g4-t2-u5.html"),
    (6, "القصة من أولها لآخرها: البداية، الوسط، العجوز والطيارة، النهاية والمغزى",
     "عناصر القصة والكلمات", "english-g4-t2-u6.html"),
]

G6_UNITS = [
    (1, "Celebrating Creativity · Every Frame Tells a Story · The Art Exhibition · My Clay Vase and the Grand Egyptian Museum",
     "أزواج العطف: either…or / neither…nor / both…and", "english-g6-t2-u1.html"),
    (2, "Wonderful Inventions · The Egyptian Loom · The Story of the First Clock · A visit to the Aswan Dam",
     "ضمائر الوصل: who / whose / which / that", "english-g6-t2-u2.html"),
    (3, "Tuna el-Gebel · The Temple of Dakka · Deir el-Medina · Wadi El-Hitan",
     "المضارع التام (Present Perfect)", "english-g6-t2-u3.html"),
    (4, "Egypt's New Landscape · Egypt's Industry · Egypt Past and Present · New Alamein City و Luxor Temple",
     "used to", "english-g6-t2-u4.html"),
    (5, "Cairo Metro · Egypt's New Monorail and Electric Buses · Eco-friendly Transportation · Smart and Green Transportation",
     "الشرط الأول (First Conditional)", "english-g6-t2-u5.html"),
]

GRADE_PAGES = {
    "g4": {"file": "summary-english-g4.html", "name": "رابعة ابتدائي", "long": "الصف الرابع الابتدائي"},
    "g6": {"file": "summary-english-g6.html", "name": "سادسة ابتدائي", "long": "الصف السادس الابتدائي"},
}


def _rows(units):
    out = []
    for n, lessons, grammar, link in units:
        out.append(f"""      <tr>
        <td data-label="الوحدة"><b>{n}</b></td>
        <td data-label="الدروس">{lessons}</td>
        <td data-label="القاعدة">{grammar}</td>
        <td data-label="الشرح"><a class="link" href="/{link}">الوحدة كاملة</a></td>
      </tr>""")
    return "\n".join(out)


def _page(key, units, others):
    g = GRADE_PAGES[key]
    other_links = "".join(
        f'<a class="btn btn-ghost" href="/{GRADE_PAGES[o]["file"]}">ملخص انجليزي {GRADE_PAGES[o]["name"]}</a>'
        for o in others)
    return {"ar": {
        "title": f"ملخص انجليزي {g['name']} الترم الثاني: الوحدات والقواعد | مستر باسم",
        "desc": f"ملخص انجليزي {g['name']} الترم الثاني: كل وحدة ودروسها والقاعدة اللي فيها، "
                f"بالترتيب وبنفس منهج {g['long']}، مع أسئلة على المنصة بتصحيح فوري.",
        "h1": f"ملخص انجليزي {g['name']} — الترم الثاني",
        "faq": [
            ("الملخص ده هو كتاب المدرسة؟",
             f"لأ. ده ملخص مرتب للي بيتشرح في منهج {g['long']} الترم الثاني، مكتوب بالمصري وبنفس ترتيب الوحدات، "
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
    <h1>ملخص انجليزي {g['name']} — الترم الثاني</h1>
    <p class="lead">كل وحدات {g['long']} الترم الثاني في صفحة واحدة: دروس كل وحدة، والقاعدة اللي فيها، وإزاي تراجعها قبل الامتحان. الترتيب هنا هو ترتيب المنهج نفسه.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="/primary-practice.html">اختبر نفسك على المنصة</a>
      <a class="btn btn-ghost" href="/primary-english.html">شرح الابتدائي كله</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">الملخص</span><h2>الوحدات، وكل وحدة فيها إيه</h2></div>
    <p>اقرا الصف كله من فوق لتحت. العمود اللي على الشمال هو اللي هتلاقيه في الامتحان: القاعدة اللي كل وحدة بتبنيها.</p>
    <div class="table-wrap">
    <table class="tbl">
      <thead><tr><th>الوحدة</th><th>الدروس</th><th>القاعدة</th><th>الشرح</th></tr></thead>
      <tbody>
{_rows(units)}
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
       <a class="btn btn-ghost" href="/lesson-explanation.html">شرح الدرس خطوة خطوة</a></p>
  </div>
</section>
"""}}


SUMMARY_G4 = _page("g4", G4_UNITS, ["g6"])
SUMMARY_G6 = _page("g6", G6_UNITS, ["g4"])
