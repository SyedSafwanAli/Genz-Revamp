"""One-off: shop page filter drawer (discount, price, category, for, colour) with live counts. Run from repo root."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:80])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

# ---------- data: metal tone per product (from the product photos) ----------
C = "tools/genz/common.py"
sub(C, '''def _load_products():''', '''# Metal tone for the "Colour" filter (checked against the product photos)
TONE = {250: "gold", 249: "gold", 248: "gold", 247: "gold", 246: "silver", 245: "gold", 244: "gold", 243: "gold", 242: "gold",
        241: "gold", 240: "gold", 239: "leather", 237: "silver", 236: "silver", 234: "silver", 233: "silver", 232: "silver",
        231: "silver", 230: "silver", 229: "silver", 228: "silver"}


def _load_products():''')
sub(C, '''            "in_stock": p.get("is_in_stock", True),''', '''            "in_stock": p.get("is_in_stock", True),
            "tone": TONE.get(pid, ""),''')

# ---------- markup ----------
P = "tools/genz/pages.py"
sub(P, '''        attrs = (f'data-id="{pid}" data-price="{p["price"]}" data-off="{p["off"]}" data-rank="{rank}" \'''',
       '''        attrs = (f'data-id="{pid}" data-price="{p["price"]}" data-off="{p["off"]}" data-rank="{rank}" data-tone="{p["tone"]}" \'''')
sub(P, '''    <div class="shop-bar">
      <div class="chips" role="group" aria-label="Filter by category">{chip_html}</div>''', '''    <div class="shop-bar">
      <button class="filter-btn" type="button" aria-controls="filters" aria-expanded="false" data-open="filters">{FILTER_ICON} Filter <span class="fb-count" data-fcount hidden>0</span></button>
      <div class="chips" role="group" aria-label="Filter by category">{chip_html}</div>''')
sub(P, '''    <p class="search-note" id="search-note" hidden></p>''', '''    <div class="active-filters" id="active-filters" hidden></div>
    <p class="search-note" id="search-note" hidden></p>''')
sub(P, '''    <div class="empty" id="shop-empty" hidden>
      <p><strong>No pieces found.</strong> Try another category or search.</p>
      <a class="{T.btn["secondary"]}" href="shop.html">See all jewellery</a>
    </div>
  </div>\'\'\'''', '''    <div class="empty" id="shop-empty" hidden>
      <p><strong>No pieces found.</strong> Try removing a filter or another search.</p>
      <button class="{T.btn["secondary"]}" type="button" data-fclear>Clear filters</button>
    </div>
  </div>
{filter_drawer(T, ctx)}\'\'\'''')
sub(P, '''# ---------------------------------------------------------------- Shop
def shop(T, ctx):''', '''# ---------------------------------------------------------------- Shop
FILTER_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
               '<path d="M4 6h16M7 12h10M10 18h4"/></svg>')

# group, option key, label, sub label  (tests live in app.js: FILTER_TESTS)
FILTER_GROUPS = [
    ("disc", "Discount", "tiles", [("d60", "60%+", "and above"), ("d40", "40%", "up to 59%"), ("d20", "20%", "up to 39%"), ("d10", "10%", "up to 19%")]),
    ("price", "Price", "tiles", [("p1", "Under Rs 1,000", ""), ("p2", "Rs 1,000 – 1,249", ""), ("p3", "Rs 1,250 – 1,499", ""), ("p4", "Rs 1,500+", "")]),
    ("cat", "Category", "cards", [("necklaces", "Necklaces", 243), ("chains", "Chains", 232), ("bracelets", "Bracelets", 250), ("bangles", "Bangles", 249),
                                  ("earrings", "Earrings", 244), ("gemstone", "Gemstone", 240), ("islamic", "Islamic", 237)]),
    ("who", "Shop for", "pills", [("women", "Women", ""), ("men", "Men", "")]),
    ("tone", "Colour", "pills", [("gold", "Gold tone", ""), ("silver", "Silver tone", ""), ("leather", "Leather", "")]),
]


def filter_drawer(T, ctx):
    secs = []
    for gk, title, kind, opts in FILTER_GROUPS:
        btns = []
        for o in opts:
            key, label = o[0], o[1]
            base = f'class="fopt fopt-{kind}" type="button" data-fopt="{gk}:{key}" aria-pressed="false"'
            if kind == "tiles":
                big = f'<b class="fo-big">{e(label)}</b>' if gk == "disc" else f'<b class="fo-mid">{e(label)}</b>'
                btns.append(f'<button {base}>{big}<small>{e(o[2])}</small><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
            elif kind == "cards":
                btns.append(f'<button {base}><img src="{ctx.img(PRODUCTS[o[2]]["img"])}" alt="" width="44" height="44" loading="lazy">'
                            f'<span>{e(label)}</span><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
            else:
                btns.append(f'<button {base}><span>{e(label)}</span><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
        secs.append(f\'\'\'<details class="fsec" open><summary>{e(title)} {I["down"]}</summary>
          <div class="fopts fopts-{kind}">{"".join(btns)}</div></details>\'\'\')
    return f\'\'\'  <div class="panel" id="filters" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <aside class="sheet sheet-right fdrawer" role="dialog" aria-modal="true" aria-label="Filter products">
      <div class="fd-head">
        <div><h2>Filter</h2><p><b data-fmatch>0</b> products match</p></div>
        <button class="fd-close" type="button" aria-label="Close filters" data-close>{I["close"]}</button>
      </div>
      <div class="fd-body">{"".join(secs)}</div>
      <div class="fd-foot">
        <button class="fd-clear" type="button" data-fclear>Clear all</button>
        <button class="{T.btn["primary"]} fd-show" type="button" data-close>Show <span data-fmatch>0</span> products</button>
      </div>
    </aside>
  </div>\'\'\'


def shop(T, ctx):''')

# ---------- JS ----------
J = "frontend/assets/js/app.js"
sub(J, '''  var shopState = { c: "all", q: "", sort: "featured" };''', '''  var shopState = { c: "all", q: "", sort: "featured" };
  var FILTER_TESTS = {
    disc: { d60: function (d) { return d.off >= 60; }, d40: function (d) { return d.off >= 40 && d.off < 60; },
            d20: function (d) { return d.off >= 20 && d.off < 40; }, d10: function (d) { return d.off >= 10 && d.off < 20; } },
    price: { p1: function (d) { return d.price < 1000; }, p2: function (d) { return d.price >= 1000 && d.price < 1250; },
             p3: function (d) { return d.price >= 1250 && d.price < 1500; }, p4: function (d) { return d.price >= 1500; } },
    cat: "filters", who: "filters", tone: "tone"
  };
  var fsel = load("genz_shop_filters", { disc: [], price: [], cat: [], who: [], tone: [] });
  Object.keys(FILTER_TESTS).forEach(function (g) { if (!Array.isArray(fsel[g])) fsel[g] = []; });
  function itemData(it) {
    return { price: +it.getAttribute("data-price"), off: +it.getAttribute("data-off"), tone: it.getAttribute("data-tone") || "",
      filters: " " + it.getAttribute("data-filters") + " " };
  }
  function optMatch(g, key, d) {
    var t = FILTER_TESTS[g];
    if (typeof t === "object") return t[key](d);
    if (t === "tone") return d.tone === key;
    return d.filters.indexOf(" " + key + " ") > -1;
  }
  function groupMatch(g, d, list) { list = list || fsel[g]; return !list.length || list.some(function (k) { return optMatch(g, k, d); }); }
  function fMatch(d, except) { return Object.keys(FILTER_TESTS).every(function (g) { return g === except || groupMatch(g, d); }); }
  function fActiveCount() { return Object.keys(fsel).reduce(function (n, g) { return n + fsel[g].length; }, 0); }''')
sub(J, '''      if (ok && q) ok = q.split(/\\s+/).every(function (w) { return it.getAttribute("data-name").indexOf(w) > -1; });
      it.hidden = !ok; if (ok) shown++;
    });''', '''      if (ok && q) ok = q.split(/\\s+/).every(function (w) { return it.getAttribute("data-name").indexOf(w) > -1; });
      it._base = ok;
      if (ok) ok = fMatch(itemData(it));
      it.hidden = !ok; if (ok) shown++;
    });
    paintFilters(items, shown);''')
sub(J, '''  if ($("#shop-grid")) {''', '''  var F_LABEL = {};
  $$("[data-fopt]").forEach(function (b) { F_LABEL[b.getAttribute("data-fopt")] = (b.querySelector("b, span") || b).textContent.trim(); });
  function paintFilters(items, shown) {
    if (!$("#filters")) return;
    // live counts: for each option, how many items match the other groups + this option
    $$("[data-fn]").forEach(function (n) {
      var kv = n.getAttribute("data-fn").split(":"), g = kv[0], k = kv[1], c = 0;
      items.forEach(function (it) { if (!it._base) return; var d = itemData(it); if (fMatch(d, g) && optMatch(g, k, d)) c++; });
      n.textContent = c;
      var b = n.closest(".fopt"), on = fsel[g].indexOf(k) > -1;
      b.classList.toggle("on", on); b.setAttribute("aria-pressed", on ? "true" : "false");
      b.classList.toggle("zero", c === 0 && !on);
    });
    $$("[data-fmatch]").forEach(function (m) { m.textContent = shown; });
    var n = fActiveCount();
    $$("[data-fcount]").forEach(function (c) { c.textContent = n; c.hidden = !n; });
    var af = $("#active-filters");
    var chips = [];
    Object.keys(fsel).forEach(function (g) { fsel[g].forEach(function (k) {
      chips.push('<button class="af-chip" type="button" data-fopt="' + g + ':' + k + '">' + esc(F_LABEL[g + ":" + k] || k) + ' <span aria-hidden="true">×</span></button>');
    }); });
    af.innerHTML = chips.join("") + (chips.length ? '<button class="af-clear" type="button" data-fclear>Clear all</button>' : "");
    af.hidden = !chips.length;
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-fopt],[data-fclear]");
    if (!t || !$("#shop-grid")) return;
    if (t.hasAttribute("data-fclear")) { Object.keys(fsel).forEach(function (g) { fsel[g] = []; }); }
    else {
      var kv = t.getAttribute("data-fopt").split(":"), list = fsel[kv[0]], i = list.indexOf(kv[1]);
      if (i > -1) list.splice(i, 1); else list.push(kv[1]);
    }
    save("genz_shop_filters", fsel);
    applyShop(false);
  });

  if ($("#shop-grid")) {''')

# ---------- CSS ----------
CSS = "frontend/assets/css/pages.css"
s = open(CSS, encoding="utf-8").read()
s += '''
/* ---------- Shop filter drawer ---------- */
.filter-btn { flex: none; display: inline-flex; align-items: center; gap: 8px; height: 38px; padding: 0 14px; border-radius: var(--pg-chip-radius);
  background: var(--pg-ink); color: #fff; font-size: 13px; font-weight: 700; }
.filter-btn svg { width: 18px; height: 18px; }
.fb-count { min-width: 20px; height: 20px; padding: 0 6px; border-radius: 10px; background: var(--pg-accent); color: var(--pg-accent-ink); font-size: 11px; line-height: 20px; text-align: center; }
.active-filters { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 14px; }
.af-chip { display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; border-radius: 999px; background: var(--pg-soft); border: 1px solid var(--pg-line); font-size: 12.5px; font-weight: 600; }
.af-chip span { font-size: 15px; line-height: 1; color: var(--pg-muted); }
.af-chip:hover { border-color: var(--pg-ink); }
.af-clear { font-size: 12.5px; font-weight: 700; text-decoration: underline; padding: 6px 4px; }
.fdrawer { width: min(100vw, 440px) !important; }
.fd-head { display: flex; justify-content: space-between; align-items: flex-start; padding: 22px 22px 14px; border-bottom: 1px solid var(--pg-line); }
.fd-head h2 { margin: 0; font-family: var(--pg-head-font); font-weight: var(--pg-head-weight); text-transform: var(--pg-head-case); letter-spacing: var(--pg-head-ls); font-size: 32px; line-height: 1; }
.fd-head p { margin: 4px 0 0; font-size: 13px; color: var(--pg-muted); }
.fd-close { width: 44px; height: 44px; border-radius: 50%; border: 1.5px solid var(--pg-ink); display: grid; place-items: center; }
.fd-close:hover { background: var(--pg-ink); color: #fff; }
.fd-close svg { width: 20px; height: 20px; }
.fd-body { flex: 1; overflow-y: auto; padding: 0 22px; }
.fsec { border-bottom: 1px solid var(--pg-line); padding: 4px 0 18px; }
.fsec summary { list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; padding: 16px 0 12px; font-size: 16px; font-weight: 700; }
.fsec summary::-webkit-details-marker { display: none; }
.fsec summary svg { width: 18px; height: 18px; transition: transform .2s; transform: rotate(180deg); }
.fsec:not([open]) summary svg { transform: none; }
.fopts { display: grid; gap: 10px; }
.fopts-tiles, .fopts-cards { grid-template-columns: 1fr 1fr; }
.fopts-pills { grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); }
.fopt { position: relative; text-align: left; background: #fff; border: 1.5px solid var(--pg-line); border-radius: 16px; transition: border-color .15s, box-shadow .15s, background .15s; }
.fopt:hover { border-color: var(--pg-ink); }
.fopt.on { border-color: var(--pg-ink); box-shadow: 0 0 0 1.5px var(--pg-ink); background: var(--pg-soft); }
.fopt.zero { opacity: .45; }
.fo-n { position: absolute; top: 10px; right: 10px; min-width: 24px; height: 22px; padding: 0 7px; border-radius: 11px; background: var(--pg-soft); font-style: normal; font-size: 11.5px; font-weight: 700; line-height: 22px; text-align: center; color: var(--pg-muted); }
.fopt.on .fo-n { background: var(--pg-ink); color: #fff; }
.fopt-tiles { display: flex; flex-direction: column; gap: 2px; min-height: 78px; padding: 14px 14px 12px; }
.fo-big { font-family: var(--pg-head-font); font-weight: var(--pg-head-weight); font-size: 32px; line-height: 1; color: var(--pg-sale); letter-spacing: -.01em; }
.fo-mid { font-size: 15px; font-weight: 700; padding-right: 30px; }
.fopt-tiles small { font-size: 12px; color: var(--pg-muted); }
.fopt-cards { display: grid; grid-template-columns: 44px 1fr; gap: 10px; align-items: center; padding: 10px 40px 10px 10px; font-size: 14px; font-weight: 600; line-height: 1.2; }
.fopt-cards img { width: 44px; height: 44px; border-radius: 50%; object-fit: cover; background: var(--pg-soft); }
.fopt-cards .fo-n { top: 50%; transform: translateY(-50%); }
.fopt-pills { display: flex; align-items: center; justify-content: space-between; gap: 8px; height: 46px; padding: 0 10px 0 16px; border-radius: 999px; font-size: 14px; font-weight: 600; }
.fopt-pills .fo-n { position: static; }
.fd-foot { display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 14px 22px 18px; border-top: 1px solid var(--pg-line); background: #fff; }
.fd-clear { font-size: 14px; font-weight: 700; text-decoration: underline; text-underline-offset: 3px; }
.fd-show { flex: 1; max-width: 280px; height: 52px; }
html[data-theme="social"] .fopt { border-radius: 18px; }
html[data-theme="bold"] .fopt { border-radius: 6px; }
html[data-theme="bold"] .fopt-pills { border-radius: 999px; }
@media (max-width: 699px) {
  .filter-btn { order: -1; }
  .shop-bar .chips { flex: 1 1 calc(100% - 120px); }
}
'''
open(CSS, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
