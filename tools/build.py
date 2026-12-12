#!/usr/bin/env python3
"""
يبني صفحات موقع «تعلّم مع كروسونة» من بيانات الأنشطة أدناه.
الاستخدام (من جذر المستودع):
    python3 tools/media.py     # معاينات PDF + صور المشاركة og (يحتاج pdftoppm و Chrome)
    python3 tools/build.py     # يولّد كل صفحات HTML + sitemap
لإضافة نشاط: أضف عنصرًا إلى ACTIVITIES وضع ملفه في files/<slug>.pdf ثم شغّل الأمرين.
"""
import html, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://omar98835.github.io/Learn-with-croissant/"
SITE_NAME = "تعلّم مع كروسونة"
TODAY = datetime.date.today().isoformat()

CATS = {
    "letters":   {"name": "الحروف",          "icon": "i-letters",    "desc": "نتعلّم صوت الحرف قبل شكله."},
    "numbers":   {"name": "الأرقام",         "icon": "i-numbers",    "desc": "نعدّ ونلعب مع تمرة."},
    "values":    {"name": "القيم",           "icon": "i-values",     "desc": "عادات حلوة نبنيها كل أسبوع."},
    "prewriting":{"name": "ما قبل الكتابة",  "icon": "i-prewriting", "desc": "نقوّي اليد قبل الحروف."},
}

ACTIVITIES = [
    dict(slug="letter-ba", cat="letters", card="حرف الباء: بطة، بطيخ، باب",
         h1="ورقة عمل حرف الباء للأطفال PDF مجانًا",
         title="ورقة عمل حرف الباء للأطفال PDF مجانًا",
         desc="حمّل ورقة عمل حرف الباء مجانًا: تتبّع الحرف، ودائرة على الكلمات التي تبدأ بالباء، وتلوين البطة. لأطفال 4–6 سنوات.",
         intro="ورقة ممتعة يتعرّف فيها طفلك على صوت «بَ» وشكل حرف الباء: يتتبّع الحرف، ويدوّر على الكلمات التي تبدأ به، ثم يلوّن البطة.",
         age="4–6 سنوات", time="10 دقائق", tools="قلم رصاص وألوان",
         learn=["يميّز صوت «بَ» في أول الكلمة", "يتتبّع شكل حرف الباء بثبات", "يربط الحرف بكلمات مألوفة: بطة، بطيخ، باب"],
         how=["شاهدوا فيديو حرف الباء مع كروسونة، ورددوا معًا «بَ بَ بَ».",
              "اطلب من طفلك أن يضمّ شفتيه ويقول «بَ»، ثم يدوّر على الكلمات التي تبدأ بالباء.",
              "يتتبّع الحرف بالإصبع مرتين ثم بالقلم، وفي الأخير يلوّن البطة."],
         tip="الباء حرف «الشفايف»: خلّ طفلك يلمس شفتيه وهو يقول «بَ» ويحس بهما ينطبقان.",
         wa="ورقة عمل مجانية لحرف الباء لطفلك:", search="ب باء بطه بطيخ باب حروف",
         keywords="ورقة عمل حرف الباء, حرف الباء للأطفال, تتبع حرف الباء PDF"),
    dict(slug="pre-writing-lines", cat="prewriting", card="خطوط تمهيدية للكتابة",
         h1="خطوط تمهيدية للكتابة للأطفال PDF مجانًا",
         title="خطوط تمهيدية للكتابة للأطفال PDF مجانًا | تمارين ما قبل الكتابة",
         desc="ورقة تمارين ما قبل الكتابة مجانًا: 5 خطوط يتتبّعها الطفل من النقطة الحمراء إلى التمرة، مستقيم ومتعرّج ومموّج ومنحني ودوائر صغيرة. لأطفال 4–5 سنوات.",
         intro="خمسة خطوط تقوّي يد طفلك قبل الحروف: يبدأ من النقطة الحمراء ويتتبّع الخط حتى يوصل للتمرة، ببطء وبدون رفع القلم.",
         age="4–5 سنوات", time="10 دقائق", tools="قلم رصاص أو قلم شمع",
         learn=["يمسك القلم ويتحكّم بحركة يده", "يرسم خطوطًا مستقيمة ومتعرّجة ومموّجة ومنحنية ودوائر صغيرة", "يكتب من اليمين إلى اليسار، باتجاه الكتابة العربية"],
         how=["ابدأوا بالخط المستقيم: يضع الطفل قلمه على النقطة الحمراء ويمشي على النقاط حتى التمرة.",
              "انتقلوا للخطوط الأصعب بالترتيب: المتعرّج، ثم المموّج، ثم المنحني، وأخيرًا الدوائر الصغيرة.",
              "ذكّروه بالقاعدة المكتوبة في الورقة: ببطء وبدون رفع القلم، وامدحوا المحاولة لا الدقة."],
         tip="لو صعب عليه خط، خلّه يتتبّعه بإصبعه مرتين قبل القلم. اليد تتعلّم الحركة أول.",
         wa="تمارين خطوط تمهيدية مجانية قبل الكتابة لطفلك:", search="خطوط تمهيديه ما قبل الكتابه تتبع مستقيم متعرج مموج منحني دوائر مسك القلم",
         keywords="تمارين ما قبل الكتابة, خطوط تمهيدية للأطفال, تتبع الخطوط PDF"),
    dict(slug="letter-ta", cat="letters", card="حرف التاء: تمرة، تفاح، تاج",
         h1="ورقة عمل حرف التاء للأطفال PDF مجانًا",
         title="ورقة عمل حرف التاء للأطفال PDF مجانًا | تمرة، تفاح، تاج",
         desc="حمّل ورقة عمل حرف التاء مجانًا: تتبّع حرف التاء 8 مرات، ودوّر على الكلمات التي تبدأ بالتاء: تمرة، تفاح، تاج. لأطفال 4–6 سنوات.",
         intro="ورقة حرف التاء مع تمرة: يتتبّع طفلك الحرف ثماني مرات بادئًا من النقطة الزرقاء، ثم يدوّر على الكلمات التي تبدأ بالتاء بين ست صور، ويلوّن التمرة في الأخير.",
         age="4–6 سنوات", time="10 دقائق", tools="قلم رصاص وألوان",
         learn=["يميّز صوت «تَ» في أول الكلمة", "يتتبّع حرف التاء ونقطتيه من البداية الصحيحة", "يفرّق بين كلمات تبدأ بالتاء (تمرة، تفاح، تاج) وكلمات لا تبدأ بها (موز، باب، سمكة)"],
         how=["قولوا «تَ تَ تَ» معًا، ثم يتتبّع الطفل الحرف بادئًا من النقطة الزرقاء، ولا ينسى النقطتين فوق.",
              "سمّوا الصور الست بصوت واضح، ويدوّر الطفل على اللي تبدأ بـ«تَ»: تمرة، تفاح، تاج.",
              "بعد ما يخلّص، يلوّن التمرة كمكافأة."],
         tip="«باب» في الورقة فخ لطيف: اسألوه «باب تبدأ بـ تَ أو بـ بَ؟» حتى يفرّق بين الحرفين.",
         wa="ورقة عمل مجانية لحرف التاء لطفلك:", search="ت تاء تمره تفاح تاج حروف",
         keywords="ورقة عمل حرف التاء, حرف التاء للأطفال, تتبع حرف التاء PDF"),
    dict(slug="count-dates-1-5", cat="numbers", card="عدّ التمرات من ١ إلى ٥",
         h1="عدّ التمرات من ١ إلى ٥: ورقة أرقام للأطفال PDF مجانًا",
         title="ورقة عمل الأرقام ١ إلى ٥ للأطفال PDF مجانًا | عدّ التمرات",
         desc="ورقة أرقام مجانية: يعدّ الطفل التمرات في خمسة صفوف ويكتب الرقم في المربّع، من ١ إلى ٥. نشاط ممتع لأطفال 4–6 سنوات.",
         intro="خمسة صفوف من التمرات، من تمرة واحدة إلى خمس: يعدّ طفلك كل صف ويكتب الرقم في المربّع، ثم يجاوب سؤال الورقة: أيّ صف فيه خمس تمرات؟",
         age="4–6 سنوات", time="10 دقائق", tools="قلم رصاص (وتمرات حقيقية للعدّ إن وُجدت)",
         learn=["يعدّ الأشياء من ١ إلى ٥ بدقة", "يكتب الرقم المناسب لكل كمية", "يقارن بين الصفوف ويعرف أيها أكثر"],
         how=["ابدأوا بتمرات حقيقية على الطاولة وعدّوها معًا بصوت عالٍ.",
              "في كل صف، يلمس الطفل كل تمرة وهو يعدّها، ثم يكتب الرقم في المربّع.",
              "اختموا بسؤال الورقة: «أيّ صف فيه خمس تمرات؟» وخلّوه يشير إليه."],
         tip="لو ما يعرف يكتب الرقم بعد، اكتبوه بخط خفيف وخلّوه يمشي عليه بالقلم.",
         wa="ورقة أرقام مجانية: عدّ التمرات من ١ إلى ٥:", search="ارقام عد تمر تمرات 1 2 3 4 5 واحد خمسه حساب اكتب الرقم",
         keywords="ورقة عمل الأرقام للأطفال, عد من 1 إلى 5, أرقام عربية للأطفال PDF"),
    dict(slug="starts-with-ba", cat="letters", card="مين يبدأ بصوت بَ؟",
         h1="مين يبدأ بصوت «بَ»؟ ورقة تمييز سمعي للأطفال PDF",
         title="مين يبدأ بصوت بَ؟ ورقة تمييز الصوت الأول للأطفال PDF مجانًا",
         desc="ورقة مجانية لتدريب الأذن: من بين 9 صور، يلوّن الطفل فقط الصور التي تبدأ بحرف الباء مثل بطّة وباب وبطيخ وبرتقال. لأطفال 5–7 سنوات.",
         intro="تسع صور: بطّة، تفاح، باب، موز، بطيخ، سمكة، كرة، شمس، برتقال. يسمع طفلك اسم كل صورة ويلوّن بس اللي تبدأ بصوت «بَ».",
         age="5–7 سنوات", time="10 دقائق", tools="ألوان",
         learn=["يسمع الصوت الأول في الكلمة", "يفرّق بين «بَ» وأصوات أخرى مثل «تَ» و«مَ» و«سَ»", "يبني الوعي الصوتي الذي يسبق القراءة"],
         how=["قولوا اسم كل صورة ببطء وبصوت واضح، والطفل يردّد بعدكم.",
              "اسألوا عن كل صورة: «تبدأ بـ بَ؟» ودعوه يقرّر قبل أن تجيبوا.",
              "يلوّن الصور الأربع التي تبدأ بالباء، ثم قولوا معًا جملة الورقة: «بطّة وباب وبطيخ»."],
         tip="خلّوه يعتمد على أذنه لا على الكلمة المكتوبة تحت الصورة: غطّوا الكلمة بإصبعكم لو بدأ يقرأها.",
         wa="تمرين مجاني: مين يبدأ بصوت بَ؟ لطفلك:", search="صوت با باء وعي صوتي تمييز سمعي اول صوت بطه باب بطيخ برتقال لون",
         keywords="الوعي الصوتي للأطفال, تمييز الصوت الأول, ورقة صوت الباء PDF"),
    dict(slug="thank-you-stars", cat="values", card="لوحة نجوم «أقول شكرًا»",
         h1="لوحة نجوم «أقول شكرًا» للأطفال PDF مجانًا",
         title="لوحة نجوم أقول شكرًا للأطفال PDF مجانًا | لوحة مكافآت أسبوعية",
         desc="لوحة مكافآت أسبوعية مجانية من السبت إلى الجمعة: يلوّن طفلك نجمة كل ما قال «شكرًا». علّقوها على الثلاجة وابنوا عادة الامتنان. لأطفال 4–8 سنوات.",
         intro="لوحة أسبوع كامل من السبت إلى الجمعة، في كل يوم خمس نجوم. علّقوها على الثلاجة، وكل ما قال طفلك «شكرًا» يلوّن نجمة. وفي آخر الأسبوع: «جمعت نجوم الأسبوع؟ أنت بطل الأدب!»",
         age="4–8 سنوات", time="أسبوع كامل", tools="ألوان",
         learn=["يقول «شكرًا» من نفسه في مواقف يومية", "يلاحظ الأشياء الحلوة التي يفعلها الآخرون له", "يتابع تقدّمه يومًا بيوم ويفرح بإنجازه"],
         how=["اكتبوا اسم الطفل وعلّقوا اللوحة على الثلاجة، حيث يراها كل يوم.",
              "كل ما قال «شكرًا» من نفسه، يلوّن نجمة في سطر اليوم (خمس نجوم لكل يوم).",
              "يوم الجمعة عدّوا النجوم معًا واحتفلوا ببطل الأدب بشيء بسيط."],
         tip="كونوا القدوة: قولوا «شكرًا» لطفلكم كثيرًا خلال الأسبوع، وسيقلّدكم.",
         wa="لوحة نجوم مجانية «أقول شكرًا» لطفلك:", search="شكرا قيم اخلاق ادب لوحه نجوم مكافاه امتنان سلوك ثلاجه اسبوع",
         keywords="لوحة مكافآت للأطفال, لوحة نجوم PDF, تعليم الأطفال الشكر"),
]
FEATURED = ["letter-ta", "count-dates-1-5", "thank-you-stars"]   # «جديد هذا الأسبوع»

FAQ = [
    ("هل الأنشطة مجانية فعلًا؟", "نعم، كل أوراق العمل مجانية بالكامل، بدون تسجيل وبدون بريد إلكتروني. اضغط «حمّل» واطبع."),
    ("لأي عمر تناسب الأنشطة؟", "من 4 إلى 8 سنوات. كل نشاط مكتوب عليه العمر المناسب، وابدأوا دائمًا بالأسهل ثم انتقلوا للأصعب."),
    ("كم وقت يحتاج كل نشاط؟", "حوالي 10 دقائق. الجلسة القصيرة اليومية أنفع من جلسة طويلة متعبة، وتوقفوا قبل أن يملّ الطفل."),
    ("هل أحتاج طابعة ملوّنة؟", "لا. الأوراق مصممة لتُطبع بالأبيض والأسود على ورق A4، والطفل يلوّنها بنفسه."),
    ("طفلي ما يحب يكتب، وش أسوّي؟", "ابدأوا بالخطوط التمهيدية وتتبّع الحروف بالإصبع قبل القلم. اللعب والمدح أهم من النتيجة، ولا تضغطوا عليه."),
    ("هل أقدر أستخدمها مع طلابي في الصف؟", "أكيد، الأوراق مجانية للاستخدام المنزلي والصفّي. يسعدنا أن تشاركوا رابط الموقع مع الأهالي بدل إعادة نشر الملفات."),
]

E = html.escape


def icon(name, cls="ic", label=None):
    aria = f' role="img" aria-label="{E(label)}"' if label else ' aria-hidden="true"'
    return f'<svg class="{cls}"{aria}><use href="{{R}}assets/img/icons.svg#{name}"/></svg>'


def head(r, title, desc, url, og, extra_ld=None, keywords=None, preload_hero=False):
    ld = ""
    for block in (extra_ld or []):
        ld += f'<script type="application/ld+json">{json.dumps(block, ensure_ascii=False)}</script>\n'
    kw = f'<meta name="keywords" content="{E(keywords)}">\n' if keywords else ""
    pre = f'<link rel="preload" as="image" href="{r}assets/img/scenes/hero-1200.webp" imagesrcset="{r}assets/img/scenes/hero-720.webp 720w, {r}assets/img/scenes/hero-1200.webp 1200w" imagesizes="(max-width:820px) 92vw, 520px" fetchpriority="high">\n' if preload_hero else ""
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{kw}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_AR">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F59E0B">
<link rel="icon" href="{r}assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/tajawal-arabic-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/tajawal-arabic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{r}assets/css/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
"""


def header(r, cur):
    a = lambda k: ' aria-current="page"' if k == cur else ""
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{r}"><img src="{r}assets/img/apple-touch-icon.png" alt="" width="44" height="44"><span>{SITE_NAME}</span></a>
    <nav class="nav" aria-label="القائمة الرئيسية">
      <a href="{r}"{a('home')}>الرئيسية</a>
      <a href="{r}activities/"{a('lib')}>الأنشطة</a>
      <a href="{r}about/"{a('about')}>عن المشروع</a>
    </nav>
    <a class="btn sm header-cta" href="{r}activities/">{icon('i-download')}حمّل مجانًا</a>
  </div>
</header>
<main id="main">
"""


def footer(r):
    cats = "\n".join(f'        <li><a href="{r}activities/?cat={k}">{icon(c["icon"])}{c["name"]}</a></li>' for k, c in CATS.items())
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="f-grid">
      <div>
        <div class="f-brand"><img src="{r}assets/img/apple-touch-icon.png" alt="" width="52" height="52" loading="lazy"><strong>{SITE_NAME}</strong></div>
        <p>أنشطة وأوراق عمل عربية مجانية لأطفال 4–8 سنوات، مع مستر كروسونة وصديقته تمرة.</p>
      </div>
      <div>
        <h3>الأنشطة</h3>
        <ul>
{cats}
        </ul>
      </div>
      <div>
        <h3>تابعونا</h3>
        <ul>
          <li><a href="#" data-link="instagram">{icon('i-camera')}إنستجرام</a></li>
          <li data-hide-if-empty><a href="#" data-link="youtube">{icon('i-play')}يوتيوب</a></li>
          <li><a href="{r}about/">{icon('i-book')}عن المشروع</a></li>
        </ul>
      </div>
    </div>
    <div class="f-bottom">
      <span>كل المحتوى أصلي ومجاني للاستخدام المنزلي والصفّي.</span>
      <span>© {datetime.date.today().year} {SITE_NAME}</span>
    </div>
  </div>
</footer>
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
"""


def act_card(r, a, heading="h3"):
    c = CATS[a["cat"]]
    return f"""      <article class="card act" data-cat="{a['cat']}" data-search="{E(a['search'] + ' ' + a['title'])}">
        <div class="thumb"><img src="{r}assets/previews/{a['slug']}.webp" alt="معاينة: {E(a['card'])}" width="480" height="679" loading="lazy" decoding="async"></div>
        <div class="body">
          <span class="tag">{icon(c['icon'])}{c['name']}</span>
          <{heading}><a href="{r}activities/{a['slug']}/">{E(a['card'])}</a></{heading}>
          <div class="meta"><span>{icon('i-child')}{a['age']}</span><span>{icon('i-clock')}{a['time']}</span></div>
          <div class="actions">
            <a class="btn sm" href="{r}files/{a['slug']}.pdf" download>{icon('i-download')}حمّل PDF</a>
            <a class="btn sm light" href="{r}activities/{a['slug']}/">التفاصيل</a>
          </div>
        </div>
      </article>"""


def write(path, content, r):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.replace("{R}", r))


ORG = {"@type": "Organization", "name": SITE_NAME, "url": BASE, "logo": BASE + "assets/img/apple-touch-icon.png",
       "sameAs": ["https://www.instagram.com/learn.with.croissant/"]}

_UNUSED_BLOB = """<svg class="blob" viewBox="0 0 400 380" aria-hidden="true"><path d="M206 18c62-6 128 26 160 82s24 132-10 184-98 82-164 78S60 326 32 268 2 140 44 88 144 24 206 18z" fill="#F59E0B" stroke="#7C4A21" stroke-width="6"/><path d="M70 120c10-28 34-50 64-62" fill="none" stroke="#FFF7E6" stroke-width="10" stroke-linecap="round" opacity=".55"/><circle cx="330" cy="70" r="7" fill="#7C4A21"/><circle cx="352" cy="96" r="4" fill="#7C4A21"/></svg>"""


def build_home():
    r = ""
    counts = {k: sum(1 for a in ACTIVITIES if a["cat"] == k) for k in CATS}
    cats = "\n".join(f"""      <a class="card cat" href="activities/?cat={k}">
        <span class="cat-img"><img src="assets/img/scenes/{k}-480.webp" srcset="assets/img/scenes/{k}-480.webp 480w, assets/img/scenes/{k}-800.webp 800w" sizes="(max-width:600px) 46vw, 260px" alt="" width="480" height="360" loading="lazy" decoding="async"></span>
        <h3><span class="badge">{icon(c['icon'], 'x')}</span>{c['name']}</h3>
        <p>{c['desc']}</p>
        <span class="count">{counts[k]} {'نشاط' if counts[k] == 1 else 'أنشطة'}</span>
      </a>""" for k, c in CATS.items())
    feat = "\n".join(act_card(r, next(a for a in ACTIVITIES if a["slug"] == s)) for s in FEATURED)
    faq = "\n".join(f"""      <details{' open' if i == 0 else ''}>
        <summary>{icon('i-question')}{E(q)}{icon('i-chevron', 'ic chev')}</summary>
        <div><p>{E(a)}</p></div>
      </details>""" for i, (q, a) in enumerate(FAQ))
    ld = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": BASE, "inLanguage": "ar",
         "potentialAction": {"@type": "SearchAction", "target": BASE + "activities/?q={search_term_string}",
                             "query-input": "required name=search_term_string"}},
        {"@context": "https://schema.org", **ORG},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    body = f"""
<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">{icon('i-sparkle')}{len(ACTIVITIES)} أنشطة مجانية جاهزة للطباعة</span>
      <h1>تعلّم مع <em>كروسونة</em><br>أنشطة مجانية لطفلك</h1>
      <p class="lead">أوراق عمل ممتعة للحروف والأرقام والقيم، لأطفال 4–8 سنوات. اطبعها وابدأ في 10 دقائق، بدون ضغط.</p>
      <div class="btns">
        <a class="btn lg" href="activities/">تصفّح الأنشطة{icon('i-arrow')}</a>
        <a class="btn lg light" href="files/letter-ba.pdf" download>{icon('i-download')}حمّل ورقة حرف ب</a>
      </div>
      <ul class="trust">
        <li>{icon('i-check')}مجانية بالكامل</li>
        <li>{icon('i-check')}بدون تسجيل</li>
        <li>{icon('i-check')}جاهزة للطباعة A4</li>
      </ul>
    </div>
    <div class="hero-art">
      <img class="scene" src="assets/img/scenes/hero-1200.webp" srcset="assets/img/scenes/hero-720.webp 720w, assets/img/scenes/hero-1200.webp 1200w" sizes="(max-width:820px) 92vw, 520px" alt="مستر كروسونة وتمرة يلوّحان في الصف بين مكعبات الحروف والكتب" width="1200" height="862" fetchpriority="high">
      <span class="tile t1" aria-hidden="true">ب</span>
      <span class="tile t2" aria-hidden="true">ت</span>
    </div>
  </div>
</section>

<section class="block" style="padding-top:28px">
  <div class="wrap">
    <div class="sec-head center"><h2>اختر القسم</h2><p>كل قسم فيه أنشطة قصيرة تناسب عمر طفلك.</p></div>
    <div class="grid g4">
{cats}
    </div>
  </div>
</section>

<section class="block paper">
  <div class="wrap">
    <div class="sec-head">
      <div><h2>جديد هذا الأسبوع</h2><p>أنشطة جديدة نضيفها كل أسبوع.</p></div>
      <a class="link-more" href="activities/">كل الأنشطة{icon('i-arrow')}</a>
    </div>
    <div class="grid g3">
{feat}
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="sec-head center"><h2>كيف تستخدمونها؟</h2><p>ثلاث خطوات بسيطة، وعشر دقائق تكفي.</p></div>
    <div class="grid g3">
      <div class="step"><span class="num">{icon('i-print','x')}<b>١</b></span><h3>حمّل واطبع</h3><p>ورقة واحدة تكفي لجلسة اليوم، بالأبيض والأسود.</p></div>
      <div class="step"><span class="num">{icon('i-play','x')}<b>٢</b></span><h3>شاهدوا كروسونة معًا</h3><p>الفيديو القصير يمهّد للنشاط ويشوّق الطفل.</p></div>
      <div class="step"><span class="num">{icon('i-pencil','x')}<b>٣</b></span><h3>العبوا 10 دقائق</h3><p>وتوقفوا قبل أن يملّ الطفل، فالمتعة أهم من الإكمال.</p></div>
    </div>
  </div>
</section>

<section class="block paper" id="faq">
  <div class="wrap faq-wrap">
    <div class="faq">
      <div class="sec-head"><div><h2>أسئلة الأهالي</h2><p>أكثر الأسئلة التي تصلنا من الأمهات والآباء.</p></div></div>
{faq}
    </div>
    <div class="faq-art">
      <div class="speech">عندك سؤال ثاني؟ اسألنا على إنستجرام!</div>
      <img src="assets/img/tamra.webp" alt="تمرة" width="233" height="271" loading="lazy">
    </div>
  </div>
</section>

<section class="block" data-hide-if-empty>
  <div class="wrap">
    <div class="yt">
      <h2>{icon('i-play')}شاهدوا كروسونة على يوتيوب</h2>
      <a class="btn light" href="#" data-link="youtube">اشترك في القناة</a>
    </div>
  </div>
</section>

<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="insta">
      <div>
        <span class="handle">{icon('i-camera')}@learn.with.croissant</span>
        <h2>نصائح يومية للأهالي على إنستجرام</h2>
        <p>أفكار قصيرة وعملية تساعدكم تعلّمون أطفالكم في البيت، بدون ضغط وبدون شاشات طويلة.</p>
        <a class="btn" href="#" data-link="instagram">{icon('i-camera')}تابعنا على إنستجرام</a>
      </div>
      <div class="topics">
        <div class="topic">{icon('i-letters','x')}علّم طفلك الحروف بدون ضغط</div>
        <div class="topic">{icon('i-clock','x')}10 دقائق تكفي يوميًا</div>
        <div class="topic">{icon('i-values','x')}عادات حلوة كل أسبوع</div>
      </div>
    </div>
  </div>
</section>
"""
    write("index.html",
          head(r, f"{SITE_NAME} | أنشطة وأوراق عمل مجانية للأطفال PDF",
               "أوراق عمل عربية مجانية للحروف والأرقام والقيم لأطفال 4–8 سنوات. حمّل واطبع وابدأ مع طفلك في 10 دقائق، بدون تسجيل.",
               BASE, "assets/og/site.png", ld, "أوراق عمل للأطفال, أنشطة تعليمية مجانية, حروف عربية للأطفال PDF, أوراق عمل روضة",
               preload_hero=True)
          + header(r, "home") + body + footer(r), r)


def build_library():
    r = "../"
    chips = '      <button class="chip" type="button" data-filter="all" aria-pressed="true">الكل</button>\n' + "\n".join(
        f'      <button class="chip" type="button" data-filter="{k}" aria-pressed="false">{icon(c["icon"])}{c["name"]}</button>'
        for k, c in CATS.items())
    cards = "\n".join(act_card(r, a, "h2") for a in ACTIVITIES)
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "مكتبة الأنشطة", "url": BASE + "activities/",
           "inLanguage": "ar", "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE},
           "hasPart": [{"@type": "LearningResource", "name": a["card"], "url": f"{BASE}activities/{a['slug']}/"} for a in ACTIVITIES]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "الأنشطة", "item": BASE + "activities/"}]}]
    body = f"""
<div class="page-head">
  <div class="wrap">
    <h1>مكتبة الأنشطة</h1>
    <p>أوراق عمل مجانية بصيغة PDF للحروف والأرقام والقيم. ابحث أو اختر القسم ثم حمّل.</p>
  </div>
</div>
<section class="block" style="padding-top:0">
  <div class="wrap">
    <div class="toolbar">
      <div class="search">
        {icon('i-search')}
        <input id="q" type="search" aria-label="ابحث في الأنشطة" placeholder="ابحث: حرف، أرقام، شكرًا…" autocomplete="off" enterkeyhint="search">
      </div>
      <div class="chips" role="group" aria-label="تصفية حسب القسم">
{chips}
      </div>
    </div>
    <p class="result-count" data-count aria-live="polite"></p>
    <div class="grid g3" data-library>
{cards}
    </div>
    <div class="empty" data-empty hidden>
      <img src="../assets/img/croissant.webp" alt="" width="241" height="298" loading="lazy">
      <h2>ما لقينا نشاطًا بهذا الاسم</h2>
      <p class="muted">جرّب كلمة أبسط، أو اعرض كل الأنشطة.</p>
      <button class="btn" type="button" data-reset>اعرض كل الأنشطة</button>
    </div>
  </div>
</section>
"""
    write("activities/index.html",
          head(r, f"مكتبة الأنشطة: أوراق عمل مجانية للأطفال PDF | {SITE_NAME}",
               "كل أوراق العمل المجانية في مكان واحد: حروف عربية، أرقام، قيم، وتمارين ما قبل الكتابة لأطفال 4–8 سنوات. ابحث وحمّل PDF.",
               BASE + "activities/", "assets/og/site.png", ld)
          + header(r, "lib") + body + footer(r), r)


def build_activity(a, idx):
    r = "../../"
    c = CATS[a["cat"]]
    url = f"{BASE}activities/{a['slug']}/"
    pdf = f"{r}files/{a['slug']}.pdf"
    others = [x for x in ACTIVITIES if x["slug"] != a["slug"]]
    same = [x for x in others if x["cat"] == a["cat"]]
    related = (same + [x for x in others if x not in same])[:3]
    nxt = ACTIVITIES[(idx + 1) % len(ACTIVITIES)]
    learn = "\n".join(f'          <li>{icon("i-check")}<span>{E(x)}</span></li>' for x in a["learn"])
    how = "\n".join(f"          <li><span>{E(x)}</span></li>" for x in a["how"])
    rel = "\n".join(act_card(r, x) for x in related)
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": a["h1"], "description": a["desc"],
           "url": url, "inLanguage": "ar", "isAccessibleForFree": True, "learningResourceType": "Worksheet",
           "educationalLevel": a["age"], "typicalAgeRange": a["age"].replace(" سنوات", "").replace("–", "-"),
           "timeRequired": a["time"], "image": BASE + f"assets/og/{a['slug']}.png",
           "encoding": {"@type": "MediaObject", "contentUrl": BASE + f"files/{a['slug']}.pdf", "encodingFormat": "application/pdf"},
           "publisher": ORG},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "الأنشطة", "item": BASE + "activities/"},
              {"@type": "ListItem", "position": 3, "name": a["card"], "item": url}]}]
    tip_img, tip_name = ("croissant", "مستر كروسونة") if idx % 2 == 0 else ("tamra", "تمرة")
    tw, th = (241, 298) if tip_img == "croissant" else (233, 271)
    body = f"""
<nav class="wrap crumbs" aria-label="مسار التنقل"><ol>
  <li><a href="{r}">الرئيسية</a></li><li><a href="{r}activities/">الأنشطة</a></li><li aria-current="page">{E(a['card'])}</li>
</ol></nav>
<section>
  <div class="wrap act-hero">
    <a class="preview" href="{pdf}" target="_blank" rel="noopener" aria-label="افتح ورقة العمل كاملة">
      <img src="{r}assets/previews/{a['slug']}-lg.webp" alt="معاينة ورقة العمل: {E(a['card'])}" width="900" height="1273" fetchpriority="high">
      <span class="zoom">{icon('i-search')}افتح بالحجم الكامل</span>
    </a>
    <div>
      <a class="tag" href="{r}activities/?cat={a['cat']}" style="text-decoration:none">{icon(c['icon'])}{c['name']}</a>
      <h1 style="font-size:clamp(1.8rem,4.4vw,2.6rem);margin-top:10px">{E(a['h1'])}</h1>
      <p class="muted" style="font-size:1.1rem">{E(a['intro'])}</p>
      <ul class="facts">
        <li>{icon('i-child')}<span><small>العمر</small>{a['age']}</span></li>
        <li>{icon('i-clock')}<span><small>المدة</small>{a['time']}</span></li>
        <li>{icon('i-print')}<span><small>الطباعة</small>A4 أبيض وأسود</span></li>
        <li>{icon('i-pencil')}<span><small>تحتاج</small>{E(a['tools'])}</span></li>
      </ul>
      <div class="btns">
        <a class="btn lg" href="{pdf}" download="{a['slug']}-karousona.pdf">{icon('i-download')}حمّل الورقة مجانًا</a>
        <a class="btn lg green" href="#" data-wa="{E(a['wa'])}" data-url="{url}">{icon('i-share')}شارك على واتساب</a>
      </div>
      <div class="tip">
        <img src="{r}assets/img/{tip_img}.webp" alt="{tip_name}" width="{tw}" height="{th}" loading="lazy">
        <p><b>نصيحة {tip_name}</b>{E(a['tip'])}</p>
      </div>
    </div>
  </div>
</section>

<section class="block paper">
  <div class="wrap two-col">
    <div>
      <h2>كيف تستخدمها مع طفلك</h2>
      <ol class="howto">
{how}
      </ol>
    </div>
    <div>
      <h2>وش يتعلّم طفلك؟</h2>
      <ul class="learn">
{learn}
      </ul>
      <div class="btns" style="margin-top:24px">
        <a class="btn" href="{pdf}" download="{a['slug']}-karousona.pdf">{icon('i-download')}حمّل PDF</a>
        <a class="btn light" href="{r}activities/{nxt['slug']}/">النشاط التالي{icon('i-arrow')}</a>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="sec-head center"><h2>شاهدوا الفيديو مع كروسونة</h2></div>
    <!-- ضع معرّف فيديو الشورتس هنا: data-youtube-id="AbC123xyz" -->
    <div class="video-slot" data-youtube-id=""></div>
  </div>
</section>

<section class="block" style="padding-top:10px">
  <div class="wrap">
    <div class="sec-head">
      <div><h2>أنشطة قد تعجبكم</h2></div>
      <a class="link-more" href="{r}activities/">كل الأنشطة{icon('i-arrow')}</a>
    </div>
    <div class="grid g3">
{rel}
    </div>
  </div>
</section>
"""
    write(f"activities/{a['slug']}/index.html",
          head(r, f"{a['title']} | {SITE_NAME}", a["desc"], url, f"assets/og/{a['slug']}.png", ld, a["keywords"])
          + header(r, "lib") + body + footer(r), r)


def build_about():
    r = "../"
    body = f"""
<section>
  <div class="wrap about-hero">
    <div class="prose">
      <h1>عن «{SITE_NAME}»</h1>
      <p style="font-size:1.15rem">مشروع تعليمي عربي للأطفال من 4 إلى 8 سنوات، بلهجة قريبة من الخليج. يقدّمه <strong>مستر كروسونة</strong>، كروسون معلّم مرح، وصديقته <strong>تمرة</strong>.</p>
      <p class="muted">نؤمن أن التعلّم في البيت يكون أجمل حين يكون قصيرًا وممتعًا وبدون ضغط: فيديو قصير، ورقة واحدة، وعشر دقائق من اللعب.</p>
    </div>
    <img class="scene" src="../assets/img/scenes/values-800.webp" srcset="../assets/img/scenes/values-480.webp 480w, ../assets/img/scenes/values-800.webp 800w" sizes="(max-width:820px) 92vw, 420px" alt="مستر كروسونة وتمرة يتقاسمان كرواسون" width="800" height="533">
  </div>
</section>
<section class="block paper">
  <div class="wrap">
    <div class="sec-head center"><h2>وش نقدّم؟</h2></div>
    <div class="grid g3 values">
      <div class="card">{icon('i-play','x')}<h3>فيديوهات قصيرة للأطفال</h3><p>شورتس على يوتيوب تعلّم الحروف والأرقام بالأغاني والتكرار.</p></div>
      <div class="card">{icon('i-print','x')}<h3>أوراق عمل مجانية</h3><p>PDF جاهز للطباعة على هذا الموقع، بدون تسجيل.</p></div>
      <div class="card">{icon('i-camera','x')}<h3>نصائح للأهالي</h3><p>أفكار عملية يومية على إنستجرام @learn.with.croissant.</p></div>
    </div>
  </div>
</section>
<section class="block">
  <div class="wrap">
    <div class="sec-head center"><h2>مبادئنا</h2></div>
    <div class="grid g4 values">
      <div class="card">{icon('i-sparkle','x')}<h3>محتوى أصلي</h3><p>كل الرسوم والنصوص والأنشطة من صنعنا.</p></div>
      <div class="card">{icon('i-clock','x')}<h3>جلسات قصيرة</h3><p>10 دقائق تكفي، والمتعة قبل الإكمال.</p></div>
      <div class="card">{icon('i-ear','x')}<h3>الصوت قبل الشكل</h3><p>يسمع الطفل الحرف قبل أن يكتبه.</p></div>
      <div class="card">{icon('i-values','x')}<h3>قيم في كل نشاط</h3><p>نبني عادات حلوة مع كل حرف ورقم.</p></div>
    </div>
    <p class="muted" style="text-align:center;margin-top:28px">الأوراق مجانية للاستخدام المنزلي والصفّي. يسعدنا أن تشاركوا رابط الموقع مع الأهالي والمعلمين.</p>
    <div class="btns" style="justify-content:center">
      <a class="btn" href="../activities/">تصفّح الأنشطة{icon('i-arrow')}</a>
      <a class="btn light" href="#" data-link="instagram">{icon('i-camera')}تابعنا على إنستجرام</a>
    </div>
  </div>
</section>
"""
    ld = [{"@context": "https://schema.org", "@type": "AboutPage", "name": "عن المشروع", "url": BASE + "about/", "inLanguage": "ar", "about": ORG}]
    write("about/index.html",
          head(r, f"عن المشروع | {SITE_NAME}",
               "تعلّم مع كروسونة: مشروع تعليمي عربي لأطفال 4–8 سنوات مع مستر كروسونة وتمرة. فيديوهات قصيرة وأوراق عمل مجانية ونصائح للأهالي.",
               BASE + "about/", "assets/og/site.png", ld)
          + header(r, "about") + body + footer(r), r)


def build_404():
    r = "/Learn-with-croissant/"
    body = f"""
<section class="nf"><div class="wrap">
  <img src="{r}assets/img/croissant.webp" alt="مستر كروسونة" width="241" height="298">
  <h1>أوه! الصفحة ضاعت</h1>
  <p class="muted">يمكن كروسونة أكلها… خلّنا نرجعك للأنشطة.</p>
  <div class="btns" style="justify-content:center">
    <a class="btn" href="{r}activities/">تصفّح الأنشطة</a>
    <a class="btn light" href="{r}">الرئيسية</a>
  </div>
</div></section>
"""
    h = head(r, f"الصفحة غير موجودة | {SITE_NAME}", "الصفحة غير موجودة.", BASE, "assets/og/site.png").replace(
        "<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n<meta name=\"robots\" content=\"noindex\">")
    write("404.html", h + header(r, "") + body + footer(r), r)


def build_sitemap():
    urls = [("", "1.0"), ("activities/", "0.9")] + [(f"activities/{a['slug']}/", "0.8") for a in ACTIVITIES] + [("about/", "0.5")]
    items = "\n".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")


if __name__ == "__main__":
    build_home(); build_library(); build_about(); build_404(); build_sitemap()
    for i, a in enumerate(ACTIVITIES):
        build_activity(a, i)
    missing = [a["slug"] for a in ACTIVITIES if not os.path.isfile(os.path.join(ROOT, "files", a["slug"] + ".pdf"))]
    print("built", len(ACTIVITIES), "activities", "| missing PDFs:", missing or "none")
