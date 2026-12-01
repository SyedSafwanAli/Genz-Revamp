"""One-off: instant (live) search dropdown on every search box, both designs. Run from repo root."""

J = "frontend/assets/js/app.js"
s = open(J, encoding="utf-8").read()
anchor = "  /* ======================= Shop page ======================= */"
assert anchor in s
LIVE = r'''  /* ======================= Live search (instant results while typing) ======================= */
  var CAT_URL = { "new": "new-arrivals/", women: "women/", men: "men/", islamic: "islamic/", necklaces: "necklaces/", chains: "chains/",
    bracelets: "bracelets/", bangles: "bangles/", earrings: "earrings/", gemstone: "gemstone/", under999: "under-999/", sale: "sale/" };
  var CAT_NAME = { women: "Women", men: "Men", islamic: "Islamic", necklaces: "Necklaces", chains: "Chains", bracelets: "Bracelets",
    bangles: "Bangles", earrings: "Earrings", gemstone: "Gemstone", "new": "New arrivals", sale: "Sale", under999: "Under Rs 1,000" };
  var SYN = { neckless: "necklace", necklace: "necklaces", earring: "earrings", ring: "earrings", tops: "earrings", studs: "earrings",
    kara: "bangles", kada: "bangles", bangle: "bangles", bracelet: "bracelets", chain: "chains", locket: "pendant", allah: "islamic",
    ali: "islamic", quran: "islamic", boys: "men", mens: "men", girls: "women", ladies: "women", womens: "women", gift: "" };
  var POPULAR = ["Chains", "Earrings", "Bangles", "Islamic", "Pendant", "Bracelets"];
  function norm(t) { return String(t).toLowerCase().replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " ").trim(); }
  function searchIndex() {
    return Object.keys(P).map(function (id) {
      var p = P[id], cats = (p.filters || []).map(function (f) { return f + " " + (CAT_NAME[f] || ""); }).join(" ");
      return { id: id, name: norm(p.name), hay: norm(p.name + " " + cats) };
    });
  }
  var SIDX = null;
  function liveSearch(q) {
    SIDX = SIDX || searchIndex();
    var words = norm(q).split(" ").filter(Boolean).map(function (w) { return SYN.hasOwnProperty(w) ? SYN[w] || w : w; });
    if (!words.length) return { items: [], cats: [] };
    var items = SIDX.map(function (r) {
      var sc = 0, ok = words.every(function (w) {
        if (r.name.indexOf(w) === 0) { sc += 5; return true; }
        if (r.name.indexOf(" " + w) > -1) { sc += 4; return true; }
        if (r.name.indexOf(w) > -1) { sc += 2; return true; }
        if (r.hay.indexOf(w) > -1) { sc += 1; return true; }
        return false;
      });
      return ok ? { id: r.id, s: sc } : null;
    }).filter(Boolean).sort(function (a, b) { return b.s - a.s || b.id - a.id; });
    var cats = Object.keys(CAT_NAME).filter(function (k) {
      var n = norm(CAT_NAME[k] + " " + k);
      return words.some(function (w) { return w.length > 1 && n.indexOf(w) > -1; });
    }).slice(0, 3);
    return { items: items, cats: cats };
  }
  function hl(text, q) {
    var t = esc(text), ws = norm(q).split(" ").filter(function (w) { return w.length > 1; });
    ws.forEach(function (w) { t = t.replace(new RegExp("(" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig"), "<mark>$1</mark>"); });
    return t;
  }
  $$('form[role="search"]').forEach(function (form, fi) {
    var input = $('input[name="q"]', form);
    if (!input) return;
    form.classList.add("has-live");
    var pop = document.createElement("div");
    pop.className = "search-pop"; pop.id = "search-pop-" + fi; pop.setAttribute("role", "listbox"); pop.hidden = true;
    (input.parentNode.classList.contains("sb-inner") ? input.parentNode : form).appendChild(pop);
    input.setAttribute("role", "combobox"); input.setAttribute("aria-autocomplete", "list");
    input.setAttribute("aria-controls", pop.id); input.setAttribute("aria-expanded", "false");
    var active = -1, timer;
    function opts() { return $$("[data-sopt]", pop); }
    function close() { pop.hidden = true; input.setAttribute("aria-expanded", "false"); active = -1; }
    function render() {
      var q = input.value.trim(), html = "";
      if (!q) {
        html = '<div class="sp-sec"><span class="sp-h">Popular searches</span><div class="sp-tags">' +
          POPULAR.map(function (w) { return '<a data-sopt class="sp-tag" href="' + ROOT + 'shop/?q=' + encodeURIComponent(w) + '">' + esc(w) + '</a>'; }).join("") + '</div></div>';
      } else {
        var r = liveSearch(q), top = r.items.slice(0, 6);
        if (r.cats.length) html += '<div class="sp-sec"><span class="sp-h">Categories</span><div class="sp-tags">' +
          r.cats.map(function (k) { return '<a data-sopt class="sp-tag" href="' + ROOT + CAT_URL[k] + '">' + esc(CAT_NAME[k]) + '</a>'; }).join("") + '</div></div>';
        if (top.length) {
          html += '<div class="sp-sec"><span class="sp-h">Products</span>' + top.map(function (x) {
            var p = P[x.id];
            return '<a data-sopt class="sp-item" role="option" href="' + purl(x.id) + '"><img src="' + esc(img(p)) + '" alt="" width="44" height="44">' +
              '<span class="sp-name">' + hl(p.name, q) + '</span><span class="sp-price">' + rs(p.price) +
              (p.regular > p.price ? '<del>' + rs(p.regular) + '</del>' : "") + '</span></a>';
          }).join("") + '</div>';
          html += '<a data-sopt class="sp-all" href="' + ROOT + 'shop/?q=' + encodeURIComponent(q) + '">See all ' + r.items.length + ' result' + (r.items.length === 1 ? "" : "s") + ' for “' + esc(q) + '” →</a>';
        } else {
          html += '<div class="sp-empty"><b>No pieces found for “' + esc(q) + '”.</b><span>Try “chain”, “earrings” or “bangle”.</span></div>';
        }
      }
      pop.innerHTML = html; pop.hidden = false; input.setAttribute("aria-expanded", "true"); active = -1;
    }
    function move(d) {
      var o = opts(); if (!o.length) return;
      if (active > -1) o[active].classList.remove("on");
      active = (active + d + o.length) % o.length;
      o[active].classList.add("on"); o[active].scrollIntoView({ block: "nearest" });
    }
    input.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(render, 90); });
    input.addEventListener("focus", render);
    input.addEventListener("keydown", function (e) {
      if (pop.hidden) return;
      if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
      else if (e.key === "Escape") { close(); }
      else if (e.key === "Enter" && active > -1) { e.preventDefault(); opts()[active].click(); }
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var q = input.value.trim();
      location.href = ROOT + "shop/" + (q ? "?q=" + encodeURIComponent(q) : "");
    });
    document.addEventListener("click", function (e) { if (!form.contains(e.target)) close(); });
  });

'''
s = s.replace(anchor, LIVE + anchor, 1)
open(J, "w", encoding="utf-8", newline="\n").write(s)

C = "frontend/assets/css/pages.css"
c = open(C, encoding="utf-8").read()
c += '''
/* ---------- Live search dropdown ---------- */
form.has-live, .sb-inner { position: relative; }
.search-pop { position: absolute; z-index: 90; top: calc(100% + 8px); left: 0; right: 0; min-width: 300px; max-height: min(70vh, 520px); overflow-y: auto;
  background: #fff; border: 1px solid var(--pg-line); border-radius: 16px; box-shadow: 0 18px 50px rgba(0,0,0,.16); padding: 8px; text-align: left; }
.header-right .search-pop { left: auto; right: 0; width: 380px; }
.sp-sec { padding: 6px 4px 8px; }
.sp-sec + .sp-sec { border-top: 1px solid var(--pg-line); }
.sp-h { display: block; padding: 4px 6px 8px; font-size: 11px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: var(--pg-muted); }
.sp-tags { display: flex; flex-wrap: wrap; gap: 6px; padding: 0 4px; }
.sp-tag { padding: 6px 12px; border-radius: 999px; background: var(--pg-soft); font-size: 13px; font-weight: 600; color: var(--pg-ink); }
.sp-tag:hover, .sp-tag.on { background: var(--pg-ink); color: #fff; }
.sp-item { display: grid; grid-template-columns: 44px 1fr auto; gap: 12px; align-items: center; padding: 7px 8px; border-radius: 10px; color: var(--pg-ink); }
.sp-item img { width: 44px; height: 44px; border-radius: 8px; object-fit: cover; background: var(--pg-soft); }
.sp-item:hover, .sp-item.on { background: var(--pg-soft); }
.sp-name { font-size: 13.5px; line-height: 1.3; }
.sp-name mark { background: none; color: inherit; font-weight: 800; text-decoration: underline; text-decoration-color: var(--pg-accent); text-decoration-thickness: 2px; }
.sp-price { font-size: 13px; font-weight: 700; text-align: right; white-space: nowrap; }
.sp-price del { display: block; font-size: 11px; font-weight: 400; color: var(--pg-muted); }
.sp-all { display: block; margin-top: 4px; padding: 11px 10px; border-radius: 10px; background: var(--pg-ink); color: #fff; font-size: 13px; font-weight: 700; text-align: center; }
.sp-all:hover, .sp-all.on { opacity: .9; }
.sp-empty { padding: 18px 12px; text-align: center; font-size: 13.5px; }
.sp-empty span { display: block; margin-top: 4px; color: var(--pg-muted); }
@media (max-width: 699px) { .search-pop { min-width: 0; max-height: 60vh; } }
'''
open(C, "w", encoding="utf-8", newline="\n").write(c)
print("patched")
