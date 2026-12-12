# تعلّم مع كروسونة

موقع ثابت (GitHub Pages) لأوراق عمل عربية مجانية لأطفال 4–8 سنوات.
الرابط: https://omar98835.github.io/Learn-with-croissant/

## الإعدادات (ملف واحد)
أعلى `assets/js/site.js`:
- `youtube`: رابط القناة (أزرار يوتيوب تظهر تلقائيًا بعد تعبئته)
- `ga4`: معرّف Google Analytics 4 (يسجّل تنزيلات PDF تلقائيًا)

## إضافة نشاط جديد
1. ضع الملف في `files/<slug>.pdf` (اسم لاتيني، A4، أقل من 2 MB).
2. أضف عنصرًا للنشاط في `ACTIVITIES` داخل `tools/build.py`.
3. من جذر المستودع:
   ```bash
   python3 tools/media.py --strict   # معاينات webp + صور مشاركة og
   python3 tools/build.py            # كل الصفحات + sitemap
   ```

## فيديو الشورتس في صفحة النشاط
في صفحة النشاط: `data-youtube-id="معرّف_الفيديو"` (القسم مخفي حتى تعبئته).

## الأصول
- الخط: Tajawal (رخصة SIL OFL) مستضاف داخل `assets/fonts`.
- الأيقونات: `assets/img/icons.svg` مرسومة بالكود.
- الشخصيات: `assets/img/characters.webp`، `croissant.webp`، `tamra.webp`.
