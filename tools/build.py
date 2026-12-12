#!/usr/bin/env python3
"""
يبني صفحات موقع «تعلّم مع كروسونة» من بيانات الأنشطة أدناه.
الاستخدام (من جذر المستودع):
    python3 tools/media.py     # معاينات PDF + صور المشاركة og (يحتاج pdftoppm و Chrome)
    python3 tools/build.py     # يولّد كل صفحات HTML + sitemap
لإضافة نشاط: أضف عنصرًا إلى ACTIVITIES وضع ملفه في files/<slug>.pdf ثم شغّل الأمرين.
"""
import html, json, os, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from letters import LETTERS  # noqa: E402
from numbers_data import NUMBERS, FLASHCARDS  # noqa: E402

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

# ===== الحروف الهجائية: تُنشر فقط عندما تكتمل ملفات الحروف الـ28 =====
LETTER_FILES = {l["file"] for l in LETTERS}
LETTERS_PRESENT = [l for l in LETTERS if os.path.isfile(os.path.join(ROOT, "files", l["file"] + ".pdf"))]
LETTERS_READY = len(LETTERS_PRESENT) == 28
if LETTERS_READY:
    # ورقتا الباء والتاء القديمتان تُستبدلان بصفحات الحروف (نفس الروابط)
    ACTIVITIES = [a for a in ACTIVITIES if a["slug"] not in LETTER_FILES]
    FEATURED = ["starts-with-ba", "count-dates-1-5", "thank-you-stars"]

# ===== الأرقام ١–١٠: تُنشر فقط عندما تكتمل ملفات الأرقام العشرة + البطاقات =====
NUMBER_FILES = [x["file"] for x in NUMBERS] + [FLASHCARDS]
NUMBERS_PRESENT = [f for f in NUMBER_FILES if os.path.isfile(os.path.join(ROOT, "files", f + ".pdf"))]
NUMBERS_READY = len(NUMBERS_PRESENT) == len(NUMBER_FILES)

FAQ = [
    ("هل الأنشطة مجانية فعلًا؟", "نعم، كل أوراق العمل مجانية بالكامل، بدون تسجيل وبدون بريد إلكتروني. اضغط «حمّل» واطبع."),
    ("لأي عمر تناسب الأنشطة؟", "من 4 إلى 8 سنوات. كل نشاط مكتوب عليه العمر المناسب، وابدأوا دائمًا بالأسهل ثم انتقلوا للأصعب."),
    ("كم وقت يحتاج كل نشاط؟", "حوالي 10 دقائق. الجلسة القصيرة اليومية أنفع من جلسة طويلة متعبة، وتوقفوا قبل أن يملّ الطفل."),
    ("هل أحتاج طابعة ملوّنة؟", "لا. الأوراق مصممة لتُطبع بالأبيض والأسود على ورق A4، والطفل يلوّنها بنفسه."),
    ("طفلي ما يحب يكتب، وش أسوّي؟", "ابدأوا بالخطوط التمهيدية وتتبّع الحروف بالإصبع قبل القلم. اللعب والمدح أهم من النتيجة، ولا تضغطوا عليه."),
    ("هل أقدر أستخدمها مع طلابي في الصف؟", "أكيد، الأوراق مجانية للاستخدام المنزلي والصفّي. يسعدنا أن تشاركوا رابط الموقع مع الأهالي بدل إعادة نشر الملفات."),
]

E = html.escape
AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def ar(n):
    return str(n).translate(AR_DIGITS)


def sheets(n):
    """عدد الأوراق بصيغة عربية صحيحة."""
    if n == 1: return "ورقة واحدة"
    if n == 2: return "ورقتان"
    if 3 <= n <= 10: return f"{n} أوراق"
    return f"{n} ورقة"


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
    extra = {"letters": 28 if LETTERS_READY else 0, "numbers": 11 if NUMBERS_READY else 0}
    counts = {k: sum(1 for a in ACTIVITIES if a["cat"] == k) + extra.get(k, 0) for k in CATS}
    hubs = {"letters": LETTERS_READY, "numbers": NUMBERS_READY}
    cat_href = lambda k: f"activities/{k}/" if hubs.get(k) else f"activities/?cat={k}"
    total = len(ACTIVITIES) + sum(extra.values())
    cats = "\n".join(f"""      <a class="card cat" href="{cat_href(k)}">
        <span class="cat-img"><img src="assets/img/scenes/{k}-480.webp" srcset="assets/img/scenes/{k}-480.webp 480w, assets/img/scenes/{k}-800.webp 800w" sizes="(max-width:600px) 46vw, 260px" alt="" width="480" height="360" loading="lazy" decoding="async"></span>
        <h3><span class="badge">{icon(c['icon'], 'x')}</span>{c['name']}</h3>
        <p>{c['desc']}</p>
        <span class="count">{sheets(counts[k])}</span>
      </a>""" for k, c in CATS.items())
    letters_home = ""
    if LETTERS_READY:
        mini = "".join(f'<a class="lmini" href="activities/letter-{l["slug"]}/" title="حرف {l["name"]}">{l["ch"]}</a>' for l in LETTERS)
        letters_home = f"""<section class="block" style="padding-top:10px">
  <div class="wrap">
    <div class="letters-band">
      <div>
        <span class="eyebrow">{icon('i-letters')}جديد: الحروف الهجائية كاملة</span>
        <h2>٢٨ حرفًا، ورقة كاملة لكل حرف</h2>
        <p>تتبّع بالقلم، كرّر واكتب، وصّل أشكال الحرف، دوّر عليه ولوّنه، ولعبة. مع خطة مقترحة: حرف كل يومين.</p>
        <div class="btns"><a class="btn" href="activities/letters/">ابدأ رحلة الحروف{icon('i-arrow')}</a></div>
      </div>
      <div class="lmini-grid">{mini}</div>
    </div>
  </div>
</section>

"""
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
      <span class="eyebrow">{icon('i-sparkle')}{sheets(total)} عمل مجانية جاهزة للطباعة</span>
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

{letters_home}<section class="block paper">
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
               BASE, "assets/og/site.jpg", ld, "أوراق عمل للأطفال, أنشطة تعليمية مجانية, حروف عربية للأطفال PDF, أوراق عمل روضة",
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
{library_letters_section(r)}{library_numbers_section(r)}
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
               BASE + "activities/", "assets/og/site.jpg", ld)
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
           "timeRequired": a["time"], "image": BASE + f"assets/og/{a['slug']}.jpg",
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
          head(r, f"{a['title']} | {SITE_NAME}", a["desc"], url, f"assets/og/{a['slug']}.jpg", ld, a["keywords"])
          + header(r, "lib") + body + footer(r), r)


LETTER_PARTS = [
    ("i-pencil", "تتبّع بالقلم", "يبدأ من النقطة الحمراء ويتتبّع النقاط، ثم يكتب الحرف وحده."),
    ("i-letters", "كرّر واكتب", "يكتب الحرف بنفسه في ست خانات."),
    ("i-share", "وصّل أشكال الحرف", "يوصل كل شكل بمكانه: منفصل، أول الكلمة، وسطها، آخرها."),
    ("i-search", "دوّر على الحرف ولوّنه", "يلوّن الحرف بين الحروف ويكتب كم مرة وجده."),
    ("i-sparkle", "لعبة الحرف", "لعبة قصيرة في آخر الورقة تختم الدرس بمتعة."),
]
POS = ["منفصل", "في أول الكلمة", "في وسطها", "في آخرها"]


def letter_tile(r, l, cls="ltile"):
    search = " ".join([l["ch"], l["name"], l["name"][2:], "حرف " + l["name"][2:], l["slug"], *l["examples"]])
    return (f'<a class="{cls}" href="{r}activities/letter-{l["slug"]}/" data-cat="letters" data-group="letters" '
            f'data-slug="{l["slug"]}" data-ch="{l["ch"]}" data-search="{E(search)}">'
            f'<span class="lt-n">{ar(l["n"])}</span><span class="lt-ch">{l["ch"]}</span>'
            f'<span class="lt-name">{l["name"]}</span><span class="lt-ex">{l["examples"][0]}</span>'
            f'<span class="lt-day">اليوم {ar(l["day_from"])}–{ar(l["day_to"])}</span>'
            f'<span class="lt-done" aria-hidden="true">{icon("i-check")}</span></a>')


def letter_title(l):
    return f"ورقة عمل حرف {l['name']} ({l['ch']}) للأطفال PDF مجانًا"


def build_letters_hub():
    r = "../../"
    tiles = "\n".join("      " + letter_tile(r, l) for l in LETTERS)
    weeks = {}
    for l in LETTERS:
        weeks.setdefault(l["week"], []).append(l)
    plan = "\n".join(
        f'''      <li><b>الأسبوع {ar(w)}</b><span>{"، ".join(f'<a href="{r}activities/letter-{l["slug"]}/">{l["ch"]}</a>' for l in ls)}</span></li>'''
        for w, ls in weeks.items())
    url = BASE + "activities/letters/"
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "الحروف الهجائية: 28 ورقة عمل", "url": url,
           "inLanguage": "ar", "hasPart": [{"@type": "LearningResource", "name": letter_title(l),
                                            "url": f"{BASE}activities/letter-{l['slug']}/"} for l in LETTERS]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "الأنشطة", "item": BASE + "activities/"},
              {"@type": "ListItem", "position": 3, "name": "الحروف الهجائية", "item": url}]}]
    body = f"""
<nav class="wrap crumbs" aria-label="مسار التنقل"><ol>
  <li><a href="{r}">الرئيسية</a></li><li><a href="{r}activities/">الأنشطة</a></li><li aria-current="page">الحروف الهجائية</li>
</ol></nav>
<section>
  <div class="wrap about-hero" style="padding-top:16px">
    <div>
      <h1>الحروف الهجائية: ٢٨ ورقة عمل مجانية</h1>
      <p class="muted" style="font-size:1.12rem">لكل حرف ورقة كاملة: تتبّع بالقلم، كرّر واكتب، وصّل أشكال الحرف، دوّر عليه ولوّنه، ولعبة الحرف. اتبعوا الخطة المقترحة: <b>حرف كل يومين</b>، فتنتهون من الحروف كلها في ٨ أسابيع.</p>
      <div class="progress" data-progress data-unit="حرفًا" data-start="ما بدأتم بعد. ابدأوا بحرف الألف!" data-all="أنهيتم الحروف كلها، أبطال!" data-next="الحرف التالي: " data-first="ابدأوا بحرف ">
        <div class="progress-top"><b data-progress-text>ما بدأتم بعد</b><button type="button" class="link-btn" data-progress-reset hidden>ابدأ من جديد</button></div>
        <div class="bar"><span data-progress-bar></span></div>
        <a class="btn sm" href="#" data-next-letter hidden>الحرف التالي{icon('i-arrow')}</a>
      </div>
    </div>
    <img class="scene" src="{r}assets/img/scenes/letters-800.webp" srcset="{r}assets/img/scenes/letters-480.webp 480w, {r}assets/img/scenes/letters-800.webp 800w" sizes="(max-width:820px) 92vw, 420px" alt="كروسونة وتمرة يرتّبان مكعبات الحروف" width="800" height="600">
  </div>
</section>
<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="toolbar" style="margin-top:0">
      <div class="search">
        {icon('i-search')}
        <input id="lq" data-hub-search type="search" aria-label="ابحث عن حرف" placeholder="ابحث بالحرف أو اسمه أو مثال: ب، الجيم، فيل…" autocomplete="off" enterkeyhint="search">
      </div>
    </div>
    <p class="result-count" data-hub-count aria-live="polite"></p>
    <div class="letters-grid" data-hub="letters" data-total="28" data-unit="حرفًا">
{tiles}
    </div>
    <div class="empty" data-hub-empty hidden>
      <img src="{r}assets/img/croissant.webp" alt="" width="241" height="298" loading="lazy">
      <h2>ما لقينا حرفًا بهذا الاسم</h2>
      <p class="muted">جرّب كتابة الحرف نفسه، مثل «ج»، أو اسمه «الجيم».</p>
    </div>
  </div>
</section>
<section class="block paper" id="plan">
  <div class="wrap two-col">
    <div>
      <h2>الخطة المقترحة: حرف كل يومين</h2>
      <p class="muted">عشر دقائق في اليوم تكفي. الورقة الواحدة مقسومة على يومين حتى لا يتعب الطفل:</p>
      <ol class="howto">
        <li><span><b>اليوم الأول:</b> قولوا صوت الحرف وأمثلته معًا، ثم تتبّع بالقلم، وكرّر واكتب.</span></li>
        <li><span><b>اليوم الثاني:</b> وصّل أشكال الحرف، ودوّر عليه ولوّنه، ثم لعبة الحرف، واختموا بمراجعة الحرف السابق.</span></li>
        <li><span><b>آخر كل أسبوع:</b> اسألوه عن حروف الأسبوع بأمثلة من البيت، بدون ورق.</span></li>
      </ol>
      <div class="tip">
        <img src="{r}assets/img/tamra.webp" alt="تمرة" width="233" height="271" loading="lazy">
        <p><b>نصيحة تمرة</b>فاتكم يوم؟ عادي. كمّلوا من حيث وقفتم، المهم الاستمرار لا السرعة.</p>
      </div>
    </div>
    <div>
      <h2>جدول ٨ أسابيع</h2>
      <ul class="weeks">
{plan}
      </ul>
    </div>
  </div>
</section>
"""
    write("activities/letters/index.html",
          head(r, f"الحروف الهجائية للأطفال: 28 ورقة عمل PDF مجانية | {SITE_NAME}",
               "28 ورقة عمل مجانية للحروف العربية من الألف إلى الياء: تتبّع، كتابة، أشكال الحرف، تلوين ولعبة. مع خطة مقترحة حرف كل يومين لأطفال 4–6 سنوات.",
               url, "assets/og/letters.jpg", ld, "أوراق عمل الحروف العربية, الحروف الهجائية للأطفال PDF, تتبع الحروف العربية")
          + header(r, "lib") + body + footer(r), r)


def build_letter(l):
    r = "../../"
    i = l["n"] - 1
    prev_l = LETTERS[i - 1] if i > 0 else None
    next_l = LETTERS[i + 1] if i < 27 else None
    file = l["file"]
    pdf = f"{r}files/{file}.pdf"
    url = f"{BASE}activities/letter-{l['slug']}/"
    short = l["name"]  # «حرف الجيم»
    title = letter_title(l)
    desc = (f"ورقة عمل حرف {short} ({l['ch']}) مجانًا: تتبّع بالقلم، كرّر واكتب، وصّل أشكال الحرف، دوّر عليه ولوّنه، ولعبة. "
            f"أمثلة: {'، '.join(l['examples'])}. الحرف {ar(l['n'])} من ٢٨ لأطفال 4–6 سنوات.")
    forms = "".join(f'<div><span class="f-ch">{f}</span><small>{p}</small></div>' for f, p in zip(l["forms"], POS))
    parts = "\n".join(f'        <div class="card part">{icon(ic, "x")}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in LETTER_PARTS)
    ex = "".join(f"<li>{w}</li>" for w in l["examples"])
    nav_prev = (f'<a class="lnav prev" href="{r}activities/letter-{prev_l["slug"]}/" rel="prev"><small>الحرف السابق</small>'
                f'<b>{prev_l["ch"]}</b><span>{prev_l["name"]}</span></a>') if prev_l else '<span></span>'
    nav_next = (f'<a class="lnav next" href="{r}activities/letter-{next_l["slug"]}/" rel="next"><small>الحرف التالي</small>'
                f'<b>{next_l["ch"]}</b><span>{next_l["name"]}</span></a>') if next_l else \
               f'<a class="lnav next" href="{r}activities/letters/"><small>أنهيتم الحروف!</small><b>٢٨</b><span>كل الحروف</span></a>'
    near = [LETTERS[j] for j in range(max(0, i - 3), min(28, i + 4)) if j != i][:6]
    near_tiles = "".join(letter_tile(r, x) for x in near)
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": title, "description": desc, "url": url,
           "inLanguage": "ar", "isAccessibleForFree": True, "learningResourceType": "Worksheet", "typicalAgeRange": "4-6",
           "educationalLevel": "4–6 سنوات", "position": l["n"], "image": BASE + f"assets/og/{file}.jpg",
           "isPartOf": {"@type": "CollectionPage", "name": "الحروف الهجائية", "url": BASE + "activities/letters/"},
           "encoding": {"@type": "MediaObject", "contentUrl": BASE + f"files/{file}.pdf", "encodingFormat": "application/pdf"},
           "publisher": ORG},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "الحروف الهجائية", "item": BASE + "activities/letters/"},
              {"@type": "ListItem", "position": 3, "name": f"حرف {short}", "item": url}]}]
    body = f"""
<nav class="wrap crumbs" aria-label="مسار التنقل"><ol>
  <li><a href="{r}">الرئيسية</a></li><li><a href="{r}activities/">الأنشطة</a></li><li><a href="{r}activities/letters/">الحروف الهجائية</a></li><li aria-current="page">حرف {short}</li>
</ol></nav>
<section>
  <div class="wrap act-hero">
    <a class="preview" href="{pdf}" target="_blank" rel="noopener" aria-label="افتح ورقة العمل كاملة">
      <img src="{r}assets/previews/{file}-lg.webp" alt="معاينة ورقة عمل حرف {short}" width="900" height="1273" fetchpriority="high">
      <span class="zoom">{icon('i-search')}افتح بالحجم الكامل</span>
    </a>
    <div>
      <a class="tag" href="{r}activities/letters/" style="text-decoration:none">{icon('i-letters')}الحرف {ar(l['n'])} من ٢٨</a>
      <h1 style="font-size:clamp(1.8rem,4.4vw,2.5rem);margin-top:10px">{E(title)}</h1>
      <div class="letter-box">
        <div class="big-ch" aria-hidden="true">{l['ch']}</div>
        <div class="forms" aria-label="أشكال الحرف">{forms}</div>
      </div>
      <ul class="examples" aria-label="أمثلة">{ex}</ul>
      <ul class="facts">
        <li>{icon('i-child')}<span><small>العمر</small>4–6 سنوات</span></li>
        <li>{icon('i-clock')}<span><small>المدة</small>يومان × 10 دقائق</span></li>
        <li>{icon('i-print')}<span><small>الطباعة</small>A4 أبيض وأسود</span></li>
        <li>{icon('i-pencil')}<span><small>تحتاج</small>قلم رصاص وألوان</span></li>
      </ul>
      <div class="btns">
        <a class="btn lg" href="{pdf}" download="{file}-karousona.pdf">{icon('i-download')}حمّل ورقة الحرف</a>
        <a class="btn lg green" href="#" data-wa="ورقة عمل مجانية لحرف {short} ({l['ch']}) لطفلك:" data-url="{url}">{icon('i-share')}شارك على واتساب</a>
      </div>
      <button type="button" class="done-toggle" data-done-toggle="{l['slug']}" data-group="letters" aria-pressed="false">{icon('i-check')}<span>أنهينا حرف {short}</span></button>
    </div>
  </div>
</section>

<section class="block paper">
  <div class="wrap">
    <div class="sec-head center"><h2>وش في الورقة؟</h2><p>خمسة أنشطة ونصيحة للأهل في ورقة واحدة، مقسومة على يومين.</p></div>
    <div class="grid parts">
{parts}
    </div>
    <div class="two-col" style="margin-top:34px">
      <ol class="howto">
        <li><span><b>اليوم {ar(l['day_from'])}:</b> قولوا «{l['ch']}» وأمثلته معًا: {'، '.join(l['examples'])}. ثم تتبّع بالقلم، وكرّر واكتب.</span></li>
        <li><span><b>اليوم {ar(l['day_to'])}:</b> وصّل أشكال الحرف، ودوّر على الحرف ولوّنه، ثم لعبة الحرف، واختموا بمراجعة {('حرف ' + prev_l['name']) if prev_l else 'الحرف من البداية'}.</span></li>
      </ol>
      <div class="tip" style="margin-top:0">
        <img src="{r}assets/img/{'croissant' if i % 2 == 0 else 'tamra'}.webp" alt="" width="{241 if i % 2 == 0 else 233}" height="{298 if i % 2 == 0 else 271}" loading="lazy">
        <p><b>نصيحة {'مستر كروسونة' if i % 2 == 0 else 'تمرة'}</b>دوّروا في البيت على أشياء تبدأ بحرف {short}، وخلّوا طفلكم يقول الصوت الأول بصوت عالٍ.</p>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <nav class="letter-nav" aria-label="التنقل بين الحروف">
      {nav_prev}
      <a class="lnav all" href="{r}activities/letters/"><small>كل الحروف</small><b>{icon('i-letters')}</b><span>٢٨ حرفًا</span></a>
      {nav_next}
    </nav>
  </div>
</section>

<section class="block" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center"><h2>شاهدوا الفيديو مع كروسونة</h2></div>
    <div class="video-slot" data-youtube-id=""></div>
  </div>
</section>

<section class="block paper">
  <div class="wrap">
    <div class="sec-head"><div><h2>حروف قريبة</h2></div><a class="link-more" href="{r}activities/letters/">كل الحروف{icon('i-arrow')}</a></div>
    <div class="letters-grid small">{near_tiles}</div>
  </div>
</section>
"""
    write(f"activities/letter-{l['slug']}/index.html",
          head(r, f"{title} | {SITE_NAME}", desc, url, f"assets/og/{file}.jpg", ld,
               f"حرف {short}, ورقة عمل حرف {short}, تتبع حرف {short} PDF, حرف {l['ch']} للأطفال")
          + header(r, "lib") + body + footer(r), r)


def library_letters_section(r):
    if not LETTERS_READY:
        return ""
    tiles = "\n".join("      " + letter_tile(r, l) for l in LETTERS)
    return f"""
    <div class="lib-letters" data-lib-group>
      <div class="sec-head" style="margin-top:44px">
        <div><h2>الحروف الهجائية ({ar(28)} حرفًا)</h2><p>ورقة كاملة لكل حرف، وخطة مقترحة: حرف كل يومين.</p></div>
        <a class="link-more" href="{r}activities/letters/">صفحة الحروف والخطة{icon('i-arrow')}</a>
      </div>
      <div class="letters-grid" data-library-group="letters" data-total="28" data-unit="حرفًا">
{tiles}
      </div>
    </div>"""


# ===================== الأرقام ١–١٠ =====================
NUMBER_PARTS = [
    ("i-pencil", "تتبّع العدد", "يبدأ من النقطة الحمراء ويتتبّع النقاط، ثم يكتب العدد وحده."),
    ("i-letters", "كرّر واكتب", "يكتب العدد بنفسه في ست خانات."),
    ("i-numbers", "عدّ الصور ولوّنها", "يعدّ بصوت عالٍ ويلمس كل صورة، ثم يكتب العدد."),
    ("i-share", "وصّل بالمجموعة الصحيحة", "يختار من ثلاث مجموعات المجموعة التي فيها نفس العدد."),
    ("i-search", "دوّر على العدد وحوّطه", "يحوّط العدد بين الأعداد ويكتب كم مرة وجده."),
]


def number_tile(r, x, cls="ltile ntile"):
    search = " ".join([x["ch"], str(x["n"]), x["name"], *x["alts"], "رقم " + x["name"], "الرقم " + x["name"], x["example"]])
    return (f'<a class="{cls}" href="{r}activities/number-{x["n"]}/" data-cat="numbers" data-group="numbers" '
            f'data-slug="{x["slug"]}" data-ch="{x["ch"]}" data-search="{E(search)}">'
            f'<span class="lt-ch">{x["ch"]}</span><span class="lt-name">{x["name"]}</span>'
            f'<span class="dots" aria-hidden="true">{"<i></i>" * x["n"]}</span>'
            f'<span class="lt-day">اليوم {ar(x["day_from"])}–{ar(x["day_to"])}</span>'
            f'<span class="lt-done" aria-hidden="true">{icon("i-check")}</span></a>')


def pdf_pages(name):
    import subprocess
    try:
        out = subprocess.run(["pdfinfo", os.path.join(ROOT, "files", name + ".pdf")], capture_output=True, text=True).stdout
        return int(next(l.split()[-1] for l in out.splitlines() if l.startswith("Pages:")))
    except Exception:
        return 0


def flashcards_box(r, heading="h2"):
    pages = pdf_pages(FLASHCARDS)
    pages_txt = f"{ar(pages)} {'صفحة' if pages == 1 or pages > 10 else 'صفحات'} A4" if pages else "A4"
    return f"""<div class="flash">
      <a class="flash-img" href="{r}files/{FLASHCARDS}.pdf" target="_blank" rel="noopener" aria-label="افتح البطاقات">
        <img src="{r}assets/previews/{FLASHCARDS}.webp" alt="معاينة بطاقات الأرقام ١–١٠" width="480" height="679" loading="lazy">
      </a>
      <div>
        <span class="tag">{icon('i-print')}للطباعة والقص</span>
        <{heading}>بطاقات الأرقام ١–١٠</{heading}>
        <p class="muted">عشر بطاقات تطبعونها وتقصّونها، بطاقتان في كل صفحة: في كل بطاقة الرقم واسمه وصور نعدّها حتى الرقم، بنفس صور أوراق العمل.</p>
        <ul class="learn">
          <li>{icon('i-check')}<span>اطبعوها على ورق مقوّى إن وُجد ({pages_txt})، وقصّوا على الخط المنقّط.</span></li>
          <li>{icon('i-check')}<span>خلّوا طفلكم يرتّبها من ١ إلى ١٠.</span></li>
          <li>{icon('i-check')}<span>اخفوا بطاقة واسألوه: «أيّ رقم ناقص؟»، أو غطّوا الرقم وخلّوه يعدّ الصور.</span></li>
        </ul>
        <div class="btns" style="margin-top:16px"><a class="btn" href="{r}files/{FLASHCARDS}.pdf" download="{FLASHCARDS}-karousona.pdf">{icon('i-download')}حمّل البطاقات</a></div>
      </div>
    </div>"""


def build_numbers_hub():
    r = "../../"
    tiles = "\n".join("      " + number_tile(r, x) for x in NUMBERS)
    url = BASE + "activities/numbers/"
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "الأرقام ١–١٠: أوراق عمل وبطاقات", "url": url,
           "inLanguage": "ar", "hasPart": [{"@type": "LearningResource", "name": number_title(x),
                                            "url": f"{BASE}activities/number-{x['n']}/"} for x in NUMBERS]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "الأنشطة", "item": BASE + "activities/"},
              {"@type": "ListItem", "position": 3, "name": "الأرقام ١–١٠", "item": url}]}]
    body = f"""
<nav class="wrap crumbs" aria-label="مسار التنقل"><ol>
  <li><a href="{r}">الرئيسية</a></li><li><a href="{r}activities/">الأنشطة</a></li><li aria-current="page">الأرقام ١–١٠</li>
</ol></nav>
<section>
  <div class="wrap about-hero" style="padding-top:16px">
    <div>
      <h1>الأرقام من ١ إلى ١٠: أوراق عمل وبطاقات مجانية</h1>
      <p class="muted" style="font-size:1.12rem">لكل رقم ورقة كاملة: تتبّع العدد، كرّر واكتب، عدّ الصور ولوّنها، وصّل بالمجموعة الصحيحة، ودوّر على العدد وحوّطه. ومعها بطاقات تعليمية للطباعة والقص. الخطة المقترحة: <b>رقم كل يومين</b>، فتنتهون في ٣ أسابيع.</p>
      <div class="progress" data-progress data-unit="أرقام" data-start="ما بدأتم بعد. ابدأوا بالرقم ١!" data-all="أنهيتم الأرقام كلها، أبطال!" data-next="الرقم التالي: " data-first="ابدأوا بالرقم ">
        <div class="progress-top"><b data-progress-text>ما بدأتم بعد</b><button type="button" class="link-btn" data-progress-reset hidden>ابدأ من جديد</button></div>
        <div class="bar"><span data-progress-bar></span></div>
        <a class="btn sm" href="#" data-next-letter hidden>الرقم التالي{icon('i-arrow')}</a>
      </div>
    </div>
    <img class="scene" src="{r}assets/img/scenes/numbers-800.webp" srcset="{r}assets/img/scenes/numbers-480.webp 480w, {r}assets/img/scenes/numbers-800.webp 800w" sizes="(max-width:820px) 92vw, 420px" alt="كروسونة وتمرة يعدّان التمرات في السلال" width="800" height="569">
  </div>
</section>
<section class="block" style="padding-top:20px">
  <div class="wrap">
    <div class="toolbar" style="margin-top:0">
      <div class="search">
        {icon('i-search')}
        <input id="nq" data-hub-search type="search" aria-label="ابحث عن رقم" placeholder="ابحث بالرقم أو اسمه: ٣، 7، خمسة…" autocomplete="off" enterkeyhint="search" inputmode="search">
      </div>
    </div>
    <p class="result-count" data-hub-count aria-live="polite"></p>
    <div class="letters-grid numbers-grid" data-hub="numbers" data-total="10" data-unit="أرقام">
{tiles}
    </div>
    <div class="empty" data-hub-empty hidden>
      <img src="{r}assets/img/tamra.webp" alt="" width="233" height="271" loading="lazy">
      <h2>ما لقينا رقمًا بهذا الاسم</h2>
      <p class="muted">جرّب كتابة الرقم نفسه، مثل «٤» أو «4»، أو اسمه «أربعة».</p>
    </div>
  </div>
</section>
<section class="block paper" id="flashcards">
  <div class="wrap">
    {flashcards_box(r)}
  </div>
</section>
<section class="block" id="plan">
  <div class="wrap two-col">
    <div>
      <h2>الخطة المقترحة: رقم كل يومين</h2>
      <ol class="howto">
        <li><span><b>اليوم الأول:</b> عدّوا أشياء حقيقية من البيت بنفس العدد، ثم تتبّع العدد، وكرّر واكتب.</span></li>
        <li><span><b>اليوم الثاني:</b> عدّ الصور ولوّنها، ووصّل بالمجموعة الصحيحة، ودوّر على العدد. ثم رتّبوا البطاقات حتى الرقم الجديد.</span></li>
        <li><span><b>آخر كل أسبوع:</b> العبوا «أيّ رقم ناقص؟» ببطاقات الأرقام التي تعلّمها.</span></li>
      </ol>
    </div>
    <div class="tip" style="margin-top:0">
      <img src="{r}assets/img/croissant.webp" alt="" width="241" height="298" loading="lazy">
      <p><b>نصيحة مستر كروسونة</b>العدّ باللمس أسهل: خلّوا طفلكم يحرّك كل شيء وهو يعدّه حتى لا يعدّ نفس الشيء مرتين.</p>
    </div>
  </div>
</section>
"""
    write("activities/numbers/index.html",
          head(r, f"الأرقام ١ إلى ١٠ للأطفال: أوراق عمل وبطاقات PDF مجانية | {SITE_NAME}",
               "أوراق عمل مجانية للأرقام من ١ إلى ١٠: تتبّع، كتابة، عدّ وتلوين، توصيل، وإيجاد العدد، مع ١٠ بطاقات تعليمية للطباعة والقص. لأطفال 4–6 سنوات.",
               url, "assets/og/numbers.jpg", ld, "أوراق عمل الأرقام للأطفال, الأرقام من 1 إلى 10 PDF, بطاقات أرقام للطباعة")
          + header(r, "lib") + body + footer(r), r)


def home_tip(x):
    n = x["n"]
    if n == 1: return "خلّوا طفلكم يختار شيئًا واحدًا من البيت ويرفعه ويقول: واحد!"
    if n == 2: return "عدّوا شيئين من البيت، والمسوا كل شيء مرة وحدة، واسألوه: كم صاروا؟"
    return f"عدّوا {x['name']} أشياء من البيت، والمسوا كل شيء مرة وحدة، واسألوه: كم صاروا؟"


def number_title(x):
    return f"ورقة عمل الرقم {x['ch']} ({x['name']}) للأطفال PDF مجانًا"


def build_number(x):
    r = "../../"
    i = x["n"] - 1
    prev_x = NUMBERS[i - 1] if i > 0 else None
    next_x = NUMBERS[i + 1] if i < 9 else None
    file = x["file"]
    pdf = f"{r}files/{file}.pdf"
    url = f"{BASE}activities/number-{x['n']}/"
    title = number_title(x)
    desc = (f"ورقة عمل الرقم {x['ch']} ({x['name']}) مجانًا: تتبّع العدد وكتابته، عدّ {x['example']} وتلوينها، التوصيل بالمجموعة الصحيحة، "
            f"وإيجاد العدد. الرقم {x['ch']} من ١٠ لأطفال 4–6 سنوات.")
    parts = "\n".join(f'        <div class="card part">{icon(ic, "x")}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in NUMBER_PARTS)
    nav_prev = (f'<a class="lnav prev" href="{r}activities/number-{prev_x["n"]}/" rel="prev"><small>الرقم السابق</small>'
                f'<b>{prev_x["ch"]}</b><span>{prev_x["name"]}</span></a>') if prev_x else '<span></span>'
    nav_next = (f'<a class="lnav next" href="{r}activities/number-{next_x["n"]}/" rel="next"><small>الرقم التالي</small>'
                f'<b>{next_x["ch"]}</b><span>{next_x["name"]}</span></a>') if next_x else \
               f'<a class="lnav next" href="{r}activities/numbers/#flashcards"><small>أنهيتم الأرقام!</small><b>{icon("i-star")}</b><span>العبوا بالبطاقات</span></a>'
    others = "".join(number_tile(r, y) for y in NUMBERS if y["n"] != x["n"])
    ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": title, "description": desc, "url": url,
           "inLanguage": "ar", "isAccessibleForFree": True, "learningResourceType": "Worksheet", "typicalAgeRange": "4-6",
           "educationalLevel": "4–6 سنوات", "position": x["n"], "image": BASE + f"assets/og/{file}.jpg",
           "isPartOf": {"@type": "CollectionPage", "name": "الأرقام ١–١٠", "url": BASE + "activities/numbers/"},
           "encoding": {"@type": "MediaObject", "contentUrl": BASE + f"files/{file}.pdf", "encodingFormat": "application/pdf"},
           "publisher": ORG},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": BASE},
              {"@type": "ListItem", "position": 2, "name": "الأرقام ١–١٠", "item": BASE + "activities/numbers/"},
              {"@type": "ListItem", "position": 3, "name": f"الرقم {x['ch']}", "item": url}]}]
    body = f"""
<nav class="wrap crumbs" aria-label="مسار التنقل"><ol>
  <li><a href="{r}">الرئيسية</a></li><li><a href="{r}activities/">الأنشطة</a></li><li><a href="{r}activities/numbers/">الأرقام ١–١٠</a></li><li aria-current="page">الرقم {x['ch']}</li>
</ol></nav>
<section>
  <div class="wrap act-hero">
    <a class="preview" href="{pdf}" target="_blank" rel="noopener" aria-label="افتح ورقة العمل كاملة">
      <img src="{r}assets/previews/{file}-lg.webp" alt="معاينة ورقة عمل الرقم {x['ch']}" width="900" height="1273" fetchpriority="high">
      <span class="zoom">{icon('i-search')}افتح بالحجم الكامل</span>
    </a>
    <div>
      <a class="tag" href="{r}activities/numbers/" style="text-decoration:none">{icon('i-numbers')}الرقم {x['ch']} من ١٠</a>
      <h1 style="font-size:clamp(1.8rem,4.4vw,2.5rem);margin-top:10px">{E(title)}</h1>
      <div class="letter-box number-box">
        <div class="big-ch" aria-hidden="true">{x['ch']}</div>
        <div class="num-info">
          <b>{x['name']}</b>
          <span class="dots big" aria-label="{x['example']}">{"<i></i>" * x['n']}</span>
          <small>{x['example']}</small>
        </div>
      </div>
      <ul class="facts">
        <li>{icon('i-child')}<span><small>العمر</small>4–6 سنوات</span></li>
        <li>{icon('i-clock')}<span><small>المدة</small>يومان × 10 دقائق</span></li>
        <li>{icon('i-print')}<span><small>الطباعة</small>A4 أبيض وأسود</span></li>
        <li>{icon('i-pencil')}<span><small>تحتاج</small>قلم رصاص وألوان</span></li>
      </ul>
      <div class="btns">
        <a class="btn lg" href="{pdf}" download="{file}-karousona.pdf">{icon('i-download')}حمّل ورقة الرقم</a>
        <a class="btn lg green" href="#" data-wa="ورقة عمل مجانية للرقم {x['ch']} لطفلك:" data-url="{url}">{icon('i-share')}شارك على واتساب</a>
      </div>
      <button type="button" class="done-toggle" data-done-toggle="{x['slug']}" data-group="numbers" aria-pressed="false">{icon('i-check')}<span>أنهينا الرقم {x['ch']}</span></button>
    </div>
  </div>
</section>

<section class="block paper">
  <div class="wrap">
    <div class="sec-head center"><h2>وش في الورقة؟</h2><p>خمسة أنشطة ونصيحة للأهل في ورقة واحدة، مقسومة على يومين.</p></div>
    <div class="grid parts">
{parts}
    </div>
    <div class="two-col" style="margin-top:34px">
      <ol class="howto">
        <li><span><b>اليوم {ar(x['day_from'])}:</b> قولوا «{x['name']}» وعدّوا الصور في أعلى الورقة بالإصبع، ثم تتبّع العدد، وكرّر واكتب.</span></li>
        <li><span><b>اليوم {ar(x['day_to'])}:</b> عدّ الصور ولوّنها ({x['example']})، ووصّل بالمجموعة الصحيحة، ودوّر على العدد وحوّطه. ثم رتّبوا البطاقات من ١ إلى {x['ch']}.</span></li>
      </ol>
      <div class="tip" style="margin-top:0">
        <img src="{r}assets/img/{'tamra' if i % 2 == 0 else 'croissant'}.webp" alt="" width="{233 if i % 2 == 0 else 241}" height="{271 if i % 2 == 0 else 298}" loading="lazy">
        <p><b>نصيحة {'تمرة' if i % 2 == 0 else 'مستر كروسونة'}</b>{home_tip(x)}</p>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <nav class="letter-nav" aria-label="التنقل بين الأرقام">
      {nav_prev}
      <a class="lnav all" href="{r}activities/numbers/"><small>كل الأرقام</small><b>{icon('i-numbers')}</b><span>١–١٠</span></a>
      {nav_next}
    </nav>
  </div>
</section>

<section class="block paper">
  <div class="wrap">{flashcards_box(r)}</div>
</section>

<section class="block" style="padding-top:0">
  <div class="wrap">
    <div class="sec-head center"><h2>شاهدوا الفيديو مع كروسونة</h2></div>
    <div class="video-slot" data-youtube-id=""></div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="sec-head"><div><h2>أرقام ثانية</h2></div><a class="link-more" href="{r}activities/numbers/">كل الأرقام{icon('i-arrow')}</a></div>
    <div class="letters-grid small numbers-grid">{others}</div>
  </div>
</section>
"""
    write(f"activities/number-{x['n']}/index.html",
          head(r, f"{title} | {SITE_NAME}", desc, url, f"assets/og/{file}.jpg", ld,
               f"الرقم {x['n']}, ورقة عمل الرقم {x['name']}, تتبع الرقم {x['ch']} PDF, رقم {x['name']} للأطفال")
          + header(r, "lib") + body + footer(r), r)


def library_numbers_section(r):
    if not NUMBERS_READY:
        return ""
    tiles = "\n".join("      " + number_tile(r, x) for x in NUMBERS)
    return f"""
    <div class="lib-letters" data-lib-group>
      <div class="sec-head" style="margin-top:44px">
        <div><h2>الأرقام ١–١٠</h2><p>ورقة لكل رقم، وبطاقات تعليمية للطباعة والقص.</p></div>
        <a class="link-more" href="{r}activities/numbers/">صفحة الأرقام والبطاقات{icon('i-arrow')}</a>
      </div>
      <div class="letters-grid numbers-grid" data-library-group="numbers" data-total="10" data-unit="أرقام">
{tiles}
      </div>
    </div>"""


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
               BASE + "about/", "assets/og/site.jpg", ld)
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
    h = head(r, f"الصفحة غير موجودة | {SITE_NAME}", "الصفحة غير موجودة.", BASE, "assets/og/site.jpg").replace(
        "<meta charset=\"utf-8\">", "<meta charset=\"utf-8\">\n<meta name=\"robots\" content=\"noindex\">")
    write("404.html", h + header(r, "") + body + footer(r), r)


def build_sitemap():
    urls = [("", "1.0"), ("activities/", "0.9")] + [(f"activities/{a['slug']}/", "0.8") for a in ACTIVITIES] + \
        ([("activities/letters/", "0.9")] + [(f"activities/letter-{l['slug']}/", "0.7") for l in LETTERS] if LETTERS_READY else []) + \
        ([("activities/numbers/", "0.9")] + [(f"activities/number-{x['n']}/", "0.7") for x in NUMBERS] if NUMBERS_READY else []) + [("about/", "0.5")]
    items = "\n".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>" for u, p in urls)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")


if __name__ == "__main__":
    build_home(); build_library(); build_about(); build_404(); build_sitemap()
    for i, a in enumerate(ACTIVITIES):
        build_activity(a, i)
    if LETTERS_READY:
        build_letters_hub()
        for l in LETTERS:
            build_letter(l)
    if NUMBERS_READY:
        build_numbers_hub()
        for x in NUMBERS:
            build_number(x)
    missing = [a["slug"] for a in ACTIVITIES if not os.path.isfile(os.path.join(ROOT, "files", a["slug"] + ".pdf"))]
    print("built", len(ACTIVITIES), "activities", "| missing PDFs:", missing or "none")
    nwait = [f for f in NUMBER_FILES if f not in NUMBERS_PRESENT]
    print(f"numbers: {len(NUMBERS_PRESENT)}/{len(NUMBER_FILES)} present ->", "PUBLISHED (hub + 10 pages + flashcards)" if NUMBERS_READY else "NOT published, waiting for: " + ", ".join(nwait))
    waiting = [l["file"] for l in LETTERS if l not in LETTERS_PRESENT]
    print(f"letters: {len(LETTERS_PRESENT)}/28 present ->", "PUBLISHED (hub + 28 pages)" if LETTERS_READY else "NOT published, waiting for: " + ", ".join(waiting))
