/* ===== إعدادات الموقع — عدّل هنا فقط ===== */
const SITE = {
  youtube: "",   // رابط قناة يوتيوب، مثال: "https://www.youtube.com/@learnwithcroissant"
  instagram: "https://www.instagram.com/learn.with.croissant/",
  ga4: "",       // معرّف Google Analytics 4، مثال: "G-XXXXXXXXXX"
};
/* ========================================= */

// روابط القنوات: تُخفى تلقائيًا إذا الرابط فارغ
document.querySelectorAll("[data-link]").forEach(el => {
  const url = SITE[el.dataset.link];
  if (url) { el.href = url; el.target = "_blank"; el.rel = "noopener"; }
  else { (el.closest("[data-hide-if-empty]") || el).hidden = true; }
});

// فيديو الشورتس في صفحة النشاط — القسم مخفي حتى يُعبّأ data-youtube-id
document.querySelectorAll("[data-youtube-id]").forEach(el => {
  const id = el.dataset.youtubeId.trim();
  const sec = el.closest("section");
  if (!id) { if (sec) sec.hidden = true; return; }
  el.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}" title="فيديو النشاط" loading="lazy" allowfullscreen></iframe>`;
});

// مشاركة واتساب
document.querySelectorAll("[data-wa]").forEach(el => {
  const url = el.dataset.url || location.href.split(/[?#]/)[0];
  el.href = "https://wa.me/?text=" + encodeURIComponent(`${el.dataset.wa}\n${url}`);
  el.target = "_blank"; el.rel = "noopener";
});

// مكتبة الأنشطة: بحث + فلاتر
const list = document.querySelector("[data-library]");
if (list) {
  const cards = [...list.querySelectorAll("[data-cat]")];
  const chips = [...document.querySelectorAll(".chip[data-filter]")];
  const input = document.querySelector("#q");
  const count = document.querySelector("[data-count]");
  const empty = document.querySelector("[data-empty]");
  // توحيد الكتابة العربية: حذف التشكيل والتطويل وتوحيد الألف والياء والتاء المربوطة
  const norm = s => (s || "").toLowerCase()
    .replace(/[ً-ٰٟـ]/g, "")
    .replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه")
    .replace(/[٠-٩]/g, d => "٠١٢٣٤٥٦٧٨٩".indexOf(d));
  cards.forEach(c => c._text = norm(c.dataset.search + " " + c.textContent));
  let cat = "all";

  const apply = () => {
    const terms = norm(input.value).split(/\s+/).filter(Boolean);
    let n = 0;
    cards.forEach(c => {
      const ok = (cat === "all" || c.dataset.cat === cat) && terms.every(t => c._text.includes(t));
      c.hidden = !ok; if (ok) n++;
    });
    count.textContent = n === cards.length ? `${n} أنشطة مجانية` : `${n} من ${cards.length} أنشطة`;
    empty.hidden = n > 0;
    const params = new URLSearchParams();
    if (cat !== "all") params.set("cat", cat);
    if (input.value.trim()) params.set("q", input.value.trim());
    history.replaceState(null, "", params.toString() ? "?" + params : location.pathname);
  };
  const setCat = c => {
    cat = chips.some(x => x.dataset.filter === c) ? c : "all";
    chips.forEach(x => x.setAttribute("aria-pressed", String(x.dataset.filter === cat)));
  };
  chips.forEach(ch => ch.addEventListener("click", () => { setCat(ch.dataset.filter); apply(); }));
  input.addEventListener("input", apply);
  document.querySelector("[data-reset]")?.addEventListener("click", () => { input.value = ""; setCat("all"); apply(); input.focus(); });

  const p = new URLSearchParams(location.search);
  setCat(p.get("cat") || location.hash.slice(1) || "all");
  input.value = p.get("q") || "";
  apply();
}

// Google Analytics 4 — يسجّل تنزيلات PDF تلقائيًا (Enhanced measurement)
if (SITE.ga4) {
  const s = document.createElement("script");
  s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + SITE.ga4;
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function(){ dataLayer.push(arguments); };
  gtag("js", new Date()); gtag("config", SITE.ga4);
}
