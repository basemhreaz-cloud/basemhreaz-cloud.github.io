# -*- coding: utf-8 -*-
from shared import PLATFORM, WA

_LINKS = ('<p class="lead">كمّل من هنا: <a href="/books.html">كتب التأسيس</a> · '
          '<a href="/platform.html">المنصة</a> · <a href="/kg.html">إنجليزي كي جي</a> · '
          '<a href="/explanation.html">شرح إنجليزي للأطفال</a></p>')

NOTES = {"ar": {
    "title": "مذكرة تأسيس إنجليزي | من الحروف للجمل مع مستر باسم حريز",
    "desc": "مذكرة تأسيس إنجليزي مرتبة بالترتيب الصح: الحروف، بعدها الأصوات، بعدها الجمل، مع تدريب واختبارات على المنصة. التفاصيل على واتساب.",
    "h1": "مذكرة تأسيس إنجليزي",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><span>مذكرة تأسيس إنجليزي</span></nav>
  <div class="page-head">
    <h1>مذكرة تأسيس إنجليزي</h1>
    <p class="lead">مذكرة التأسيس هي نقطة البداية: من أول حرف إنجليزي لحد ما الطالب يقرأ ويكتب جملة كاملة بنفسه. الترتيب ثابت، وكل خطوة بتبني على اللي قبلها من غير ما تعيد نفس الحاجة.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{PLATFORM}" target="_blank" rel="noopener">افتح المنصة</a>
      <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">اسأل على واتساب</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">جوه المذكرة</span><h2>إيه اللي بتغطيه مذكرة التأسيس؟</h2></div>
    <ul>
      <li>الحروف من A لـ Z: شكل الحرف الكبير والصغير، واتجاه الكتابة الصح.</li>
      <li>أصوات الحروف، والفرق بين اسم الحرف وصوته.</li>
      <li>كلمات بسيطة لكل صوت، من الكلمات اللي الطفل بيستخدمها كل يوم.</li>
      <li>جمل قصيرة تتقرأ وتتكتب، بعد ما الحروف والأصوات تستقر.</li>
      <li>تدريب واختبار على المنصة بعد كل خطوة، بتصحيح فوري تعرف منه الطالب وقف فين.</li>
    </ul>
    <h2>مين بيستخدمها؟</h2>
    <p>أطفال KG والابتدائي الأول، والكبار اللي بيبدأوا إنجليزي من الصفر. نفس الترتيب ينفع للاتنين، والفرق في سرعة المشي.</p>
    {_LINKS}
  </div>
</section>
"""}}

EXPLAIN = {"ar": {
    "title": "شرح إنجليزي للأطفال | خطوة بخطوة بالعربي مع مستر باسم حريز",
    "desc": "شرح إنجليزي للأطفال بالعربي وبخطوات صغيرة: الحروف، الأصوات، القراءة، وقواعد بسيطة، مع تدريب واختبارات على المنصة. اسأل على واتساب.",
    "h1": "شرح إنجليزي للأطفال",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><span>شرح إنجليزي للأطفال</span></nav>
  <div class="page-head">
    <h1>شرح إنجليزي للأطفال</h1>
    <p class="lead">الطفل مبيتعلمش إنجليزي بالحفظ. بنشرح بالعربي، بخطوات صغيرة، وبنسيبه يجرّب بنفسه بعد كل خطوة، لحد ما يقرأ لوحده.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{PLATFORM}" target="_blank" rel="noopener">افتح المنصة</a>
      <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">اسأل على واتساب</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">طريقة الشرح</span><h2>بنشرح إزاي؟</h2></div>
    <ul>
      <li>الحرف وصوته قبل أي كلمة، عشان الطفل يقرأ مش يحفظ شكل.</li>
      <li>نبدأ من كلمات يعرفها من حياته، مش من كلمات الغرفة الدراسية بس.</li>
      <li>قراءة جملة جملة، وبعدها كتابة نفس الجملة.</li>
      <li>قواعد بسيطة تدخل في الكلام من غير مصطلحات.</li>
      <li>تدريب بتصحيح فوري على المنصة، ومراجعة بتوريك اللي اتقدم فعلاً.</li>
    </ul>
    <h2>الشرح ده لمين؟</h2>
    <p>لأطفال KG والابتدائي اللي محتاجين يبدأوا صح، وللطالب اللي واصل لمرحلة متقدمة بس أساسه مش ثابت.</p>
    {_LINKS}
  </div>
</section>
"""}}

KG = {"ar": {
    "title": "إنجليزي كي جي | تأسيس KG1 وKG2 مع مستر باسم حريز",
    "desc": "إنجليزي كي جي خطوة بخطوة: الحروف وأصواتها وكلمات بسيطة لـ KG1 وKG2 على المنهج المصري، مع تدريب واختبارات على المنصة.",
    "h1": "إنجليزي كي جي",
    "body": f"""<main id="main">
<div class="wrap">
  <nav class="crumbs" aria-label="مسار الصفحة"><a href="/">الرئيسية</a><span class="sep">/</span><span>إنجليزي كي جي</span></nav>
  <div class="page-head">
    <h1>إنجليزي كي جي</h1>
    <p class="lead">كي جي مش وقت قواعد. الوقت ده للحروف وأصواتها وكلمات قليلة الطفل يقدر يستخدمها، ولإنه يحب الإنجليزي قبل ما يتعلمه.</p>
    <div class="page-actions">
      <a class="btn btn-primary" href="{PLATFORM}" target="_blank" rel="noopener">افتح المنصة</a>
      <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">اسأل على واتساب</a>
    </div>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="kicker">KG1 وKG2</span><h2>بنعمل إيه في كل سنة؟</h2></div>
    <ul>
      <li>KG1: الحروف الكبيرة والصغيرة، اسم كل حرف، وكلمة واحدة لكل حرف.</li>
      <li>KG2: صوت الحرف، قراءة كلمة من تلات حروف، وجمل قصيرة.</li>
      <li>تدريب على المنصة بعد كل حرف، بيتصحح فورًا وبيوريك اللي محتاج مراجعة.</li>
      <li>الشرح بالعربي، عشان الطفل يفهم المطلوب منه من أول مرة.</li>
    </ul>
    <h2>بعد كي جي إيه؟</h2>
    <p>بعد KG2 بيدخل على قراءة جمل كاملة وكتابتها، وده اللي بيغطيه <a href="/explanation.html">شرح إنجليزي للأطفال</a> و<a href="/books.html">كتب التأسيس</a>.</p>
    {_LINKS}
  </div>
</section>
"""}}
