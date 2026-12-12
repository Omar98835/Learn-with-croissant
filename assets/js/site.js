/* ===== إعدادات الموقع — عدّل هنا فقط ===== */
const SITE = {
  youtube: "",                 // رابط قناة يوتيوب، مثال: "https://www.youtube.com/@learnwithcroissant"
  instagram: "https://www.instagram.com/learn.with.croissant/",
  ga4: "",                     // معرّف Google Analytics 4، مثال: "G-XXXXXXXXXX"
};
/* ========================================= */

// روابط يوتيوب/إنستجرام: تُخفى تلقائيًا إذا الرابط فارغ
document.querySelectorAll("[data-link]").forEach(el => {
  const url = SITE[el.dataset.link];
  if (url) { el.href = url; el.target = "_blank"; el.rel = "noopener"; }
  else { (el.closest("[data-hide-if-empty]") || el).hidden = true; }
});

// فيديو يوتيوب شورتس داخل صفحة النشاط (data-youtube-id على العنصر)
document.querySelectorAll("[data-youtube-id]").forEach(el => {
  const id = el.dataset.youtubeId.trim();
  if (!id) { const sec = el.closest("section"); if (sec) sec.hidden = true; return; }
  el.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${id}" title="فيديو النشاط" loading="lazy" allowfullscreen></iframe>`;
});

// مشاركة واتساب
document.querySelectorAll("[data-wa]").forEach(el => {
  const text = `${el.dataset.wa}\n${location.href.split("?")[0]}`;
  el.href = "https://wa.me/?text=" + encodeURIComponent(text);
  el.target = "_blank"; el.rel = "noopener";
});

// فلاتر مكتبة الأنشطة
const chips = document.querySelectorAll(".chip[data-filter]");
chips.forEach(chip => chip.addEventListener("click", () => {
  chips.forEach(c => c.setAttribute("aria-pressed", c === chip ? "true" : "false"));
  const f = chip.dataset.filter;
  document.querySelectorAll("[data-cat]").forEach(card => {
    card.hidden = !(f === "all" || card.dataset.cat === f);
  });
}));

// Google Analytics 4 (يسجّل تنزيلات PDF تلقائيًا عبر Enhanced measurement)
if (SITE.ga4) {
  const s = document.createElement("script");
  s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + SITE.ga4;
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function(){ dataLayer.push(arguments); };
  gtag("js", new Date()); gtag("config", SITE.ga4);
}
