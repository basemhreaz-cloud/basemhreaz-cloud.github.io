# Notes for whoever edits this site

## Counts on the screens (read this before adding questions)
Every question count the site shows (home card, term card, unit card, video page card)
comes from **savant-counts.js**, which is generated from the question data. Nothing is
typed by hand any more.

If you add, remove or move questions, regenerate the file and run the check:

    node build/check-counts.mjs --regen   # rewrite savant-counts.js from the data
    node build/check-counts.mjs           # exit 0 = counts match the data, exit 1 = drift

The check re-counts every unit through the same `rpc/unit_questions` call the app uses.
It needs a real session (an anonymous caller only gets a 4-question sample), and no password
lives in this repo: export SAVANT_CHECK_EMAIL and SAVANT_CHECK_PASS from your own test account.
If it exits non-zero, or says it has no session, do not publish.

## A lesson is not an entity
Lessons exist only as title strings inside the unit question data. There is no lesson
id, no lesson screen, and no questions bound to a lesson. Making a lesson real needs:
an id per lesson, a screen for it, questions tagged with that lesson, and a progress
row per lesson. That is a product decision, not a fix.

## Build check is manual
There is no CI. The publish step is: run `node build/check-counts.mjs`, then push.

## Test accounts
Never create a test account with a readable password on the live site. A test account with a
memorable password is the first thing a stranger guesses, and the person who walks in looks
like a student. Every test account gets a long random password that is not written down
anywhere, and is rotated (or the account deleted) as soon as the testing is done.
A test student account must only ever see its own rows: check that before trusting a test run.

## Known exposures, on purpose
- **profiles read policy is `(id = auth.uid()) OR is_teacher()`.** A teacher account can read every
  profile row: name, phone, role. Kept deliberately (10 Dec 2026): the teacher Basem creates by hand
  needs to reach his students. A stranger cannot become a teacher - insert and update both force
  `role = 'student'` and a `guard_profile_role` trigger rejects any change (a live attempt returns
  `400 not allowed`), so teacher rows only come from a hand-written database write. Revisit when there
  is more than one teacher, or when an enrollment table exists (then: a teacher sees only their own
  students).
- **homework read policy** was `true` for any signed-in account, which meant any student could read
  every other student's homework once the table had rows. Fixed 10 Dec 2026 01:23 to
  `(teacher_id = auth.uid()) OR is_teacher()`. Verified with one row in the table: a plain student
  query returned 200 with 0 rows.
- **Signup without a phone number fails with 500.** `profiles_phone_key` is unique and the signup
  trigger writes an empty phone, so a second empty-phone profile collides. The site always sends a
  number; any script that creates accounts must send one too.

## sitemap.xml is generated, not hand-edited
`python3 generate-sitemap.py` rebuilds it by scanning every `.html` file: pages with
`<meta name="robots" content="noindex">` or a meta-refresh redirect are left out, the
`index-prev*` copies and the `admin/`, `old/`, `english-savant/` trees are skipped, and
duplicate URLs are dropped. `build.py` calls it too, so a build cannot list a page that
must not be indexed or forget a page that was just added. Run it before every push;
`python3 generate-sitemap.py --check` says whether the file on disk is stale.

Never put `Disallow` in robots.txt for a page that relies on `noindex`: a disallowed URL
is not crawled, so the noindex is never read and the page stays in the index.

## The page HTML is generated, and the live site is the reference
`build.py` writes the pages from `gen/`. The HTML that is live is what students see, so when
the generator and the live file disagree, work out which one is right before touching either.
Two of these disagreements today were the generator being behind the live page.

Rules that came out of getting this wrong:

- **Measure the difference from a clean clone, with nothing stripped.** Clone the published
  repo, run `build.py`, compare line by line. Removing `?v=` or hashes from the comparison is
  what hid a real difference once. The diff that counts has nothing removed.
- **A number computed from a local file is not evidence about the published file.** The
  `style.css?v=` value is the md5 of the file that is served. Read it from the live file
  (`curl -s https://basemhreaz-cloud.github.io/style.css | md5sum`), never from a working copy
  that a build step may have rewritten.
- **A 200 from an upload means "received", not "correct".** After any publish, rebuild from a
  clean clone and compare again.
- **`index.html` is hand-written.** The build never writes it, and `index.lock` holds its
  sha256. If the build stops with "index.html changed", the change has to be recorded on
  purpose:
      python3 -c "import hashlib;open('index.lock','w').write(hashlib.sha256(open('index.html','rb').read()).hexdigest()+'  index.html\n')"
- **Fonts keep their cache-busters.** `subset_fonts()` leaves `fonts/versions.json` and
  `style.css` alone if any font fails to subset, because a partial run records a few versions
  and strips the rest. `check_fonts()` stops the build on an empty versions file and
  `check_font_links()` stops it if any page ships a font URL without `?v=`. Both run inside
  `build.py`; they are not optional scripts someone has to remember.
- **`KNOWN-DIFF` lists the differences accepted on purpose.** A file that is not listed there
  is a fault, not a known difference.

## Passages: the first line is a title, never part of the text

When a `questions.payload.passage` string contains a newline, the first line is the passage title. The app renders the passage as one paragraph, so a title that repeats the opening words of the text reads twice on screen ("Ras Mohamed Ras Mohamed is a famous...").

Rule for every import or build: if the first line of a passage is a prefix of the text that follows it, drop that first line and keep the rest as the passage. Applied on 2026-12-11 to 106 rows in 4 units (g6t1u1 21, m1t1u3 21, m2t1u4 22, m3t1u4 42). Do not strip a first line that is a real heading and is not repeated in the text.

## أرقام الأصول (?v=)
`index.html` بيحمّل ملفات JS/CSS محلية بأرقام نسخة. **الرقم لازم يتغيّر مع كل تعديل في الملف، وإلا المتصفح بيفضل يعرض النسخة القديمة** — حصلت مرة مع `savant-words.js` (كان ?v=1 ثابت، فالمعاني الجديدة مش وصلت للطالب).
الحل: `node build/stamp-assets.mjs` بيحسب hash من محتوى كل ملف ويحطه، و`node build/stamp-assets.mjs --check` بيرجع exit 1 لو أي ملف من غير hash مطابق. **شغّل --check قبل كل push.**

## الأمثلة (example) للكلمات
- **المثال لازم يكون من نص الوحدة نفسها**، مش من أي مكان في الكتاب. مثال من مستوى أعلى أو من وحدة تانية **يعيب** الدرس حتى لو الجملة سليمة.
- حدود الوحدة بتتحدد من صفحات الكتاب: صفحة «Learning Outcomes» بداية كل وحدة، والوحدة بتخلص قبل بداية اللي بعدها.
- الكلمة اللي مش موجودة في نص وحدتها **بتفضل من غير مثال**، والكارت بيخفي السطر.
- فلتر قبل أي كتابة: تبدأ بحرف كبير، تنتهي بـ . أو ?، 4 كلمات على الأقل، الكلمة كاملة، مفيش أرقام/رموز، مفيش «is/are the + اسم» من غير حرف جر، مفيش سطور فهرس أو «Example:».
