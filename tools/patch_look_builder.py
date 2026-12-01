"""One-off: replace design B "Shop the look" with a mix-and-match look builder (run from repo root)."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:70])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

T = "tools/genz/theme_bold.py"
old_section = s_start = None
s = open(T, encoding="utf-8").read()
a = s.index('    <section class="section" style="padding-top:0">\n      <div class="wrap look">')
b = s.index('    </section>', a) + len('    </section>')
s = s[:a] + "{look_builder(ctx)}" + s[b:]
open(T, "w", encoding="utf-8", newline="\n").write(s)

sub(T, '''    story_json = json.dumps({"stories": stories}, ensure_ascii=False)''',
       '''    story_json = json.dumps({"stories": stories, "looks": LOOKS}, ensure_ascii=False)''')

sub(T, "\nimport json\n", "\nimport json\nfrom .look_builder import LOOKS, look_builder\n")

C = "tools/genz/common.py"
sub(C, '''    data = {pid: {k: p[k] for k in ("name", "slug", "price", "regular", "img", "filters")} for pid, p in PRODUCTS.items()}''',
       '''    data = {pid: {k: p[k] for k in ("name", "slug", "price", "regular", "img", "filters", "worn")} for pid, p in PRODUCTS.items()}''')

J = "frontend/assets/js/app.js"
sub(J, '''  /* ======================= Home widgets ======================= */''', '''  /* ======================= Look builder (design B home) ======================= */
  var LB = $("#look-builder"), lbState = { look: "her", sel: {} };
  function tileImg(id) {
    var w = P[id].worn || [], c = w.filter(function (x) { return /-close\\.webp$/.test(x); });
    return ASSETS + (c[0] || w[0] || P[id].img);
  }
  function renderLook() {
    var look = HOME.looks[lbState.look];
    look.slots.forEach(function (s) { if (s.options.indexOf(lbState.sel[s.key]) < 0) lbState.sel[s.key] = s.options[0]; });
    var tiles = $("#lb-tiles");
    tiles.className = "lb-tiles lb-n" + look.slots.length;
    tiles.innerHTML = look.slots.map(function (s) {
      var id = lbState.sel[s.key];
      return '<figure class="lb-tile lb-' + s.key + '"><img src="' + esc(tileImg(id)) + '" alt="' + esc(P[id].name) + ' worn" width="500" height="625">' +
        '<figcaption>' + esc(s.label) + '</figcaption></figure>';
    }).join("");
    $("#lb-slots").innerHTML = look.slots.map(function (s) {
      var id = lbState.sel[s.key], p = P[id];
      return '<div class="lb-slot" data-slot="' + s.key + '"><div class="lb-sel">' +
        '<span class="lb-label">' + esc(s.label) + '</span>' +
        '<a class="lb-name" href="' + purl(id) + '">' + esc(p.name) + '</a>' +
        '<span class="lb-price">' + rs(p.price) + '</span>' +
        '<button class="lb-add" type="button" data-add="' + id + '">' + ($(".lb-add svg") ? $(".lb-add svg").outerHTML : "") + ' Add</button></div>' +
        '<div class="lb-opts" role="radiogroup" aria-label="Choose ' + esc(s.label.toLowerCase()) + '">' +
        s.options.map(function (o) {
          var on = o === id;
          return '<button class="lb-opt' + (on ? " on" : "") + '" type="button" role="radio" aria-checked="' + on + '" data-pick="' + s.key + ':' + o + '" aria-label="' +
            esc(P[o].name) + ', ' + rs(P[o].price) + '"><img src="' + esc(ASSETS + P[o].img) + '" alt="" width="52" height="52"></button>';
        }).join("") + '</div></div>';
    }).join("");
    var ids = look.slots.map(function (s) { return lbState.sel[s.key]; });
    $("#lb-sum").textContent = rs(ids.reduce(function (n, i) { return n + P[i].price; }, 0));
    $("#lb-reg").textContent = rs(ids.reduce(function (n, i) { return n + (P[i].regular || P[i].price); }, 0));
    $("#lb-all").setAttribute("data-add-many", ids.join(","));
    $$("[data-look-set]").forEach(function (b) { var on = b.getAttribute("data-look-set") === lbState.look; b.classList.toggle("on", on); b.setAttribute("aria-selected", on); });
  }
  if (LB && HOME.looks) {
    LB.addEventListener("click", function (e) {
      var t = e.target.closest("[data-pick],[data-look-set]");
      if (!t) return;
      if (t.hasAttribute("data-look-set")) { lbState.look = t.getAttribute("data-look-set"); renderLook(); return; }
      var kv = t.getAttribute("data-pick").split(":");
      lbState.sel[kv[0]] = +kv[1]; renderLook();
      var again = $('[data-pick="' + kv[0] + ':' + kv[1] + '"]'); if (again) again.focus();
    });
  }

  /* ======================= Home widgets ======================= */''')

S = "frontend/assets/css/style-v3.css"
sub(S, '''/* ---------- Reviews ---------- */''', '''/* ---------- Look builder ---------- */
.lb-head { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 14px; margin-bottom: 18px; }
.lb-head h2 { margin: 0 0 6px; font-size: 40px; }
.lb-head p { margin: 0; color: var(--ink-2); max-width: 46ch; }
.lb-switch { display: inline-flex; padding: 4px; background: var(--soft); border-radius: 999px; }
.lb-switch button { height: 38px; padding: 0 18px; border-radius: 999px; font-size: 13px; font-weight: 600; color: var(--ink-2); }
.lb-switch button.on { background: var(--ink); color: #fff; }
.lb-grid { display: grid; gap: 18px; }
.lb-tiles { display: grid; gap: 8px; grid-template-columns: 1fr 1fr; }
.lb-n3 .lb-neck { grid-row: span 2; }
.lb-n3 .lb-tile:not(.lb-neck) img { aspect-ratio: 4 / 5; height: 100%; }
.lb-tile { position: relative; margin: 0; overflow: hidden; border-radius: 4px; background: #111; }
.lb-tile img { width: 100%; height: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block; animation: lbIn .45s ease; }
@keyframes lbIn { from { opacity: 0; transform: scale(1.03); } to { opacity: 1; transform: none; } }
.lb-tile figcaption { position: absolute; left: 8px; bottom: 8px; background: rgba(0,0,0,.6); color: #fff; font-size: 11px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; padding: 4px 9px; border-radius: 999px; }
.lb-slot { padding: 14px 0; border-bottom: 1px solid var(--line); }
.lb-slot:first-child { border-top: 1px solid var(--line); }
.lb-sel { display: grid; grid-template-columns: 1fr auto auto; grid-template-rows: auto auto; column-gap: 12px; align-items: center; margin-bottom: 10px; }
.lb-label { grid-column: 1 / -1; font-size: 11px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: var(--accent-dark); }
.lb-name { font-weight: 600; font-size: 14.5px; line-height: 1.3; }
.lb-name:hover { text-decoration: underline; }
.lb-price { font-weight: 700; white-space: nowrap; }
.lb-add { display: inline-flex; align-items: center; gap: 6px; height: 36px; padding: 0 14px; border-radius: 4px; background: var(--ink); color: #fff; font-size: 12px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; transition: background .2s, color .2s; }
.lb-add svg { width: 15px; height: 15px; }
.lb-add:hover { background: var(--accent); color: var(--ink); }
.lb-add.added { background: #17a35b; color: #fff; }
.lb-opts { display: flex; gap: 8px; flex-wrap: wrap; }
.lb-opt { width: 52px; height: 52px; border-radius: 50%; overflow: hidden; padding: 2px; border: 2px solid transparent; background: #fff; box-shadow: 0 0 0 1px var(--line); transition: border-color .15s, transform .15s; }
.lb-opt img { width: 100%; height: 100%; object-fit: cover; border-radius: 50%; }
.lb-opt:hover { transform: translateY(-2px); }
.lb-opt.on { border-color: var(--accent); box-shadow: none; }
.lb-total { display: flex; justify-content: space-between; align-items: baseline; padding: 14px 0 12px; font-weight: 600; }
.lb-total del { color: var(--muted); font-weight: 400; margin-right: 8px; }
.lb-total b { font-size: 22px; }
@media (min-width: 900px) {
  .lb-head h2 { font-size: 52px; }
  .lb-grid { grid-template-columns: 1.2fr 1fr; gap: 40px; align-items: start; }
  .lb-panel { position: sticky; top: 100px; }
}

/* ---------- Reviews ---------- */''')
print("patched")
