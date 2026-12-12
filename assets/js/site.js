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

// توحيد الكتابة العربية: حذف التشكيل والتطويل وتوحيد الألف والياء والتاء المربوطة
const norm = s => (s || "").toLowerCase()
  .replace(/[ً-ٰٟـ]/g, "")
  .replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي").replace(/ة/g, "ه")
  .replace(/[٠-٩]/g, d => String(d.charCodeAt(0) - 0x0660));
// البحث بحرف واحد يطابق الحرف نفسه فقط
const isSingleLetter = q => /^[ء-ي]$/.test(q);
const tileMatches = (t, q) => {
  if (!q) return true;
  if (isSingleLetter(q)) return norm(t.dataset.ch) === q;
  return q.split(/\s+/).every(w => t._text.includes(w));
};

// تقدّم الحروف (يُحفظ في هذا المتصفح فقط)
const DONE_KEY = "lwc-letters-done";
const getDone = () => { try { return new Set(JSON.parse(localStorage.getItem(DONE_KEY) || "[]")); } catch (e) { return new Set(); } };
const setDone = set => { try { localStorage.setItem(DONE_KEY, JSON.stringify([...set])); } catch (e) {} };
const paintTiles = () => {
  const done = getDone();
  document.querySelectorAll(".ltile[data-slug]").forEach(t => t.classList.toggle("is-done", done.has(t.dataset.slug)));
  return done;
};
paintTiles();

// زر «أنهينا الحرف» في صفحة الحرف
document.querySelectorAll("[data-done-toggle]").forEach(btn => {
  const slug = btn.dataset.doneToggle;
  const sync = () => btn.setAttribute("aria-pressed", String(getDone().has(slug)));
  sync();
  btn.addEventListener("click", () => {
    const d = getDone(); d.has(slug) ? d.delete(slug) : d.add(slug); setDone(d); sync(); paintTiles();
  });
});

// صفحة الحروف: بحث + شريط التقدّم
const lgrid = document.querySelector("[data-letters]");
if (lgrid) {
  const tiles = [...lgrid.querySelectorAll(".ltile")];
  tiles.forEach(t => t._text = norm(t.dataset.search));
  const input = document.querySelector("#lq");
  const count = document.querySelector("[data-lcount]");
  const empty = document.querySelector("[data-lempty]");
  const apply = () => {
    const q = norm(input.value.trim());
    let n = 0;
    tiles.forEach(t => { const ok = tileMatches(t, q); t.hidden = !ok; if (ok) n++; });
    count.textContent = q ? `${n} من 28 حرفًا` : "";
    empty.hidden = n > 0;
  };
  input.addEventListener("input", apply);
  const p = new URLSearchParams(location.search);
  if (p.get("q")) input.value = p.get("q");
  apply();

  const txt = document.querySelector("[data-progress-text]");
  const bar = document.querySelector("[data-progress-bar]");
  const reset = document.querySelector("[data-progress-reset]");
  const nb = document.querySelector("[data-next-letter]");
  const progress = () => {
    const done = paintTiles(), n = done.size;
    bar.style.width = (n / 28 * 100) + "%";
    txt.textContent = n === 0 ? "ما بدأتم بعد. ابدأوا بحرف الألف!" : n === 28 ? "أنهيتم الحروف كلها، أبطال!" : `أنهيتم ${n} من 28 حرفًا`;
    reset.hidden = n === 0;
    const next = tiles.find(t => !done.has(t.dataset.slug));
    if (next) { nb.hidden = false; nb.href = next.href; nb.firstChild.textContent = (n ? "الحرف التالي: " : "ابدأوا بحرف ") + next.dataset.ch + " "; }
    else nb.hidden = true;
  };
  reset.addEventListener("click", () => { if (confirm("نبدأ من جديد؟ سيُمسح التقدّم المحفوظ.")) { setDone(new Set()); progress(); } });
  progress();
}

// مكتبة الأنشطة: بحث + فلاتر
const list = document.querySelector("[data-library]");
if (list) {
  const cards = [...list.querySelectorAll("[data-cat]")];
  const chips = [...document.querySelectorAll(".chip[data-filter]")];
  const input = document.querySelector("#q");
  const count = document.querySelector("[data-count]");
  const empty = document.querySelector("[data-empty]");
  const ltiles = [...document.querySelectorAll("[data-library-letters] .ltile")];
  const lsec = document.querySelector("[data-lib-letters]");
  cards.forEach(c => c._text = norm(c.dataset.search + " " + c.textContent));
  ltiles.forEach(t => t._text = norm(t.dataset.search));
  let cat = "all";

  const apply = () => {
    const q = norm(input.value.trim());
    const terms = q.split(/\s+/).filter(Boolean);
    let n = 0, ln = 0;
    cards.forEach(c => {
      const ok = (cat === "all" || c.dataset.cat === cat) && (isSingleLetter(q) ? false : terms.every(t => c._text.includes(t)));
      c.hidden = !ok; if (ok) n++;
    });
    ltiles.forEach(t => { const ok = (cat === "all" || cat === "letters") && tileMatches(t, q); t.hidden = !ok; if (ok) ln++; });
    if (lsec) lsec.hidden = ln === 0;
    count.textContent = (n === cards.length ? `${n} أنشطة مجانية` : `${n} من ${cards.length} أنشطة`) + (ltiles.length ? ` · ${ln} من 28 حرفًا` : "");
    empty.hidden = n + ln > 0;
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
