"""One-off: 'None' option in every look-builder slot (run from repo root)."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:70])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

J = "frontend/assets/js/app.js"
s = open(J, encoding="utf-8").read()
a = s.index("  function renderLook() {")
b = s.index("  if (LB && HOME.looks) {")
NEW = r'''  var LB_ICON = ($(".lb-add svg") || {}).outerHTML || "";
  var X_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  function renderLook() {
    var look = HOME.looks[lbState.look];
    // 0 = "none" (skip this spot)
    look.slots.forEach(function (s) { var v = lbState.sel[s.key]; if (v !== 0 && s.options.indexOf(v) < 0) lbState.sel[s.key] = s.options[0]; });
    var tiles = $("#lb-tiles");
    tiles.className = "lb-tiles lb-n" + look.slots.length;
    tiles.innerHTML = look.slots.map(function (s) {
      var id = lbState.sel[s.key];
      if (!id) return '<figure class="lb-tile lb-' + s.key + ' lb-empty"><span class="lb-empty-in">' + X_ICON + 'No ' + esc(s.label.toLowerCase()) + '</span>' +
        '<figcaption>' + esc(s.label) + '</figcaption></figure>';
      return '<figure class="lb-tile lb-' + s.key + '"><img src="' + esc(tileImg(id)) + '" alt="' + esc(P[id].name) + ' worn" width="500" height="625">' +
        '<figcaption>' + esc(s.label) + '</figcaption></figure>';
    }).join("");
    $("#lb-slots").innerHTML = look.slots.map(function (s) {
      var id = lbState.sel[s.key], p = P[id];
      var head = id
        ? '<a class="lb-name" href="' + purl(id) + '">' + esc(p.name) + '</a><span class="lb-price">' + rs(p.price) + '</span>' +
          '<button class="lb-add" type="button" data-add="' + id + '">' + LB_ICON + ' Add</button>'
        : '<span class="lb-name lb-skip">No ' + esc(s.label.toLowerCase()) + ' — skipped</span>';
      var none = '<button class="lb-opt lb-none-opt' + (!id ? " on" : "") + '" type="button" role="radio" aria-checked="' + !id + '" data-pick="' + s.key + ':0" aria-label="No ' +
        esc(s.label.toLowerCase()) + '"><span class="lb-none">' + X_ICON + '</span></button>';
      return '<div class="lb-slot' + (!id ? " is-none" : "") + '" data-slot="' + s.key + '"><div class="lb-sel">' +
        '<span class="lb-label">' + esc(s.label) + '</span>' + head + '</div>' +
        '<div class="lb-opts" role="radiogroup" aria-label="Choose ' + esc(s.label.toLowerCase()) + '">' + none +
        s.options.map(function (o) {
          var on = o === id;
          return '<button class="lb-opt' + (on ? " on" : "") + '" type="button" role="radio" aria-checked="' + on + '" data-pick="' + s.key + ':' + o + '" aria-label="' +
            esc(P[o].name) + ', ' + rs(P[o].price) + '"><img src="' + esc(ASSETS + P[o].img) + '" alt="" width="52" height="52"></button>';
        }).join("") + '</div></div>';
    }).join("");
    var ids = look.slots.map(function (s) { return lbState.sel[s.key]; }).filter(Boolean);
    $("#lb-sum").textContent = rs(ids.reduce(function (n, i) { return n + P[i].price; }, 0));
    $("#lb-reg").textContent = rs(ids.reduce(function (n, i) { return n + (P[i].regular || P[i].price); }, 0));
    var all = $("#lb-all");
    all.setAttribute("data-add-many", ids.join(","));
    all.disabled = !ids.length;
    if (!all._label) all._label = all.innerHTML;
    all.innerHTML = ids.length ? all._label.replace(/Add .*$/, ids.length === look.slots.length ? "Add full look to bag" : "Add " + ids.length + (ids.length === 1 ? " piece" : " pieces") + " to bag") : "Pick at least one piece";
    $$("[data-look-set]").forEach(function (b) { var on = b.getAttribute("data-look-set") === lbState.look; b.classList.toggle("on", on); b.setAttribute("aria-selected", on); });
  }
'''
s = s[:a] + NEW + s[b:]
open(J, "w", encoding="utf-8", newline="\n").write(s)

# server-rendered first state: add the "none" button to each slot
L = "tools/genz/look_builder.py"
sub(L, '''    opts = "".join(''', '''    none = (f'<button class="lb-opt lb-none-opt" type="button" role="radio" aria-checked="false" data-pick="{s["key"]}:0" '
            f'aria-label="No {e(s["label"]).lower()}"><span class="lb-none">{I["close"]}</span></button>')
    opts = none + "".join(''')

C = "frontend/assets/css/pages.css"
s = open(C, encoding="utf-8").read()
s += '''
/* look builder: skipped spot */
.lb-tile.lb-empty { display: grid; place-items: center; min-height: 160px; background: repeating-linear-gradient(45deg, #f4f1ec, #f4f1ec 10px, #ece7df 10px, #ece7df 20px); }
html[data-theme="bold"] .lb-tile.lb-empty { background: repeating-linear-gradient(45deg, #1a1a1a, #1a1a1a 10px, #222 10px, #222 20px); color: #bbb; }
.lb-empty-in { display: flex; flex-direction: column; align-items: center; gap: 6px; font-size: 13px; font-weight: 600; color: #888; }
.lb-empty-in svg { width: 28px; height: 28px; }
.lb-n3 .lb-tile.lb-empty { aspect-ratio: 4 / 5; }
.lb-slot.is-none .lb-sel { grid-template-columns: 1fr; }
.lb-skip { color: #999; font-style: italic; font-weight: 500; }
.lb-none-opt.on .lb-none { background: #fff; color: #e5262f; }
#lb-all[disabled] { opacity: .5; cursor: not-allowed; }
'''
open(C, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
