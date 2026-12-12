#!/usr/bin/env python3
"""
يولّد صور المعاينة وصور المشاركة (og) من ملفات PDF.
الاستخدام (من جذر المستودع):  python3 tools/media.py [--strict]
يحتاج: pdftoppm (poppler-utils)، Pillow، Playwright + Chrome.
--strict: يفشل إذا كان أي PDF ناقصًا (استعمله قبل النشر).
"""
import os, sys, subprocess, tempfile, base64
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from build import ACTIVITIES, CATS, ROOT, SITE_NAME, LETTERS, LETTERS_READY, NUMBERS, NUMBERS_READY, FLASHCARDS, ar  # noqa: E402

PREV = os.path.join(ROOT, "assets", "previews")
OG = os.path.join(ROOT, "assets", "og")
FONTS = os.path.join(ROOT, "assets", "fonts")
IMG = os.path.join(ROOT, "assets", "img")
A4 = (900, 1273)


def render_pdf(pdf, out_png):
    base = out_png[:-4]
    subprocess.run(["pdftoppm", "-png", "-r", "150", "-f", "1", "-l", "1", "-singlefile", pdf, base], check=True)


def fallback(slug, out_png):
    """معاينة بديلة للاختبار المحلي فقط — لا تُنشر."""
    im = Image.new("RGB", A4, "white"); d = ImageDraw.Draw(im)
    d.rectangle([20, 20, A4[0] - 20, A4[1] - 20], outline="#F59E0B", width=12)
    d.text((60, 60), f"MISSING PDF: {slug}", fill="#7C4A21")
    im.save(out_png)


def make_previews(strict):
    os.makedirs(PREV, exist_ok=True)
    missing = []
    items = [a["slug"] for a in ACTIVITIES] + ([l["file"] for l in LETTERS] if LETTERS_READY else []) + \
        ([x["file"] for x in NUMBERS] + [FLASHCARDS] if NUMBERS_READY else [])
    for slug in items:
        a = {"slug": slug}
        pdf = os.path.join(ROOT, "files", a["slug"] + ".pdf")
        with tempfile.TemporaryDirectory() as t:
            png = os.path.join(t, "p.png")
            if os.path.isfile(pdf):
                render_pdf(pdf, png)
            else:
                missing.append(a["slug"]); fallback(a["slug"], png)
            im = Image.open(png).convert("RGB")
            lg = im.resize((A4[0], round(A4[0] * im.height / im.width)), Image.LANCZOS)
            lg.save(os.path.join(PREV, a["slug"] + "-lg.webp"), quality=82, method=6)
            sm = im.resize((480, round(480 * im.height / im.width)), Image.LANCZOS)
            sm.save(os.path.join(PREV, a["slug"] + ".webp"), quality=80, method=6)
    if missing:
        print("WARNING missing PDFs (fallback previews used):", missing)
        if strict:
            sys.exit("strict: refusing to continue with missing PDFs")


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def og_html(title, sub, preview=None):
    f = lambda w, sub="arabic": data_uri(os.path.join(FONTS, f"tajawal-{sub}-{w}-normal.woff2"), "font/woff2")
    chars = data_uri(os.path.join(IMG, "characters.webp"), "image/webp")
    left = (f'<div class="sheet"><img src="{data_uri(preview, "image/webp")}"></div>' if preview
            else f'<img class="hero" src="{data_uri(os.path.join(IMG, "scenes", "hero-720.webp"), "image/webp")}">')
    small_chars = f'<img class="mini" src="{chars}">' if preview else ""
    return f"""<html dir="rtl"><head><style>
@font-face{{font-family:T;font-weight:800;src:url({f(800)})}}@font-face{{font-family:T;font-weight:700;src:url({f(700)})}}
@font-face{{font-family:L;font-weight:800;src:url({f(800,"latin")})}}@font-face{{font-family:L;font-weight:700;src:url({f(700,"latin")})}}
body{{margin:0;width:1200px;height:630px;background:#FFF7E6;font-family:L,T;color:#7C4A21;position:relative;overflow:hidden}}
.band{{position:absolute;left:0;top:0;bottom:0;width:470px;background:#F59E0B;border-right:8px solid #7C4A21}}
.txt{{position:absolute;right:70px;top:0;bottom:0;width:520px;display:flex;flex-direction:column;justify-content:center}}
.brand{{font-weight:800;font-size:30px;color:#D97F06;margin-bottom:14px}}
h1{{font-size:{56 if len(title) > 18 else 68}px;line-height:1.25;margin:0 0 18px;font-weight:800}}
p{{font-size:32px;margin:0;font-weight:700;color:#9A6A43}}
.pill{{display:inline-block;margin-top:26px;background:#7C4A21;color:#FFF7E6;border-radius:99px;padding:10px 26px;font-size:28px;font-weight:800;align-self:flex-start}}
.sheet{{position:absolute;left:95px;top:58px;width:330px;transform:rotate(-4deg)}}
.sheet img{{width:100%;border-radius:10px;box-shadow:0 18px 40px rgba(124,74,33,.45),0 0 0 4px #7C4A21}}
.big{{position:absolute;left:20px;bottom:40px;width:520px;filter:drop-shadow(0 12px 0 rgba(124,74,33,.25))}}
.hero{{position:absolute;left:44px;top:95px;width:560px;border-radius:30px;border:6px solid #7C4A21;transform:rotate(-2deg);box-shadow:0 14px 0 rgba(124,74,33,.25)}}
.mini{{position:absolute;right:70px;bottom:26px;width:170px}}
</style></head><body><div class="band"></div>{left}
<div class="txt"><div class="brand">{SITE_NAME}</div><h1>{title}</h1><p>{sub}</p><span class="pill">PDF مجاني</span></div>{small_chars}
</body></html>"""


def make_og():
    from playwright.sync_api import sync_playwright
    os.makedirs(OG, exist_ok=True)
    jobs = [("site", "أنشطة وأوراق عمل مجانية لطفلك", "حروف · أرقام · قيم · 4–8 سنوات", None)]
    for a in ACTIVITIES:
        jobs.append((a["slug"], a["card"], f"{CATS[a['cat']]['name']} · {a['age']} · {a['time']}",
                     os.path.join(PREV, a["slug"] + ".webp")))
    if NUMBERS_READY:
        jobs.append(("numbers", "الأرقام ١–١٠: أوراق عمل وبطاقات", "رقم كل يومين · ٤–٦ سنوات", None))
        for x in NUMBERS:
            jobs.append((x["file"], f"الرقم {x['ch']} ({x['name']})", f"الرقم {x['ch']} من ١٠ · ٤–٦ سنوات",
                         os.path.join(PREV, x["file"] + ".webp")))
    if LETTERS_READY:
        jobs.append(("letters", "الحروف الهجائية: ٢٨ ورقة عمل", "حرف كل يومين · 4–6 سنوات", None))
        for l in LETTERS:
            jobs.append((l["file"], f"حرف {l['name']} ({l['ch']})", f"الحرف {ar(l['n'])} من ٢٨ · ٤–٦ سنوات",
                         os.path.join(PREV, l["file"] + ".webp")))
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1200, "height": 630})
        for slug, title, sub, prev in jobs:
            pg.set_content(og_html(title, sub, prev)); pg.wait_for_timeout(150)
            out = os.path.join(OG, slug + ".jpg")
            pg.screenshot(path=out, type="jpeg", quality=95)
            Image.open(out).convert("RGB").save(out, quality=84)
        br.close()


if __name__ == "__main__":
    make_previews("--strict" in sys.argv)
    make_og()
    print("media done")
