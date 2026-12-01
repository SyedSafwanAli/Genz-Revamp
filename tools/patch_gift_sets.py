"""One-off: look-builder packaging counts in its total, and 'Add full look' adds ONE gift-set line to the bag.
Run from repo root."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:80])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

J = "frontend/assets/js/app.js"

# ---------- bag model: product lines + set lines ----------
sub(J, '''  var bag = load(BAG, []).filter(function (i) { return i && P[i.id]; }).map(function (i) { return { id: String(i.id), qty: Math.max(1, Math.min(9, i.qty | 0 || 1)) }; });''',
'''  // A bag line is either a product {id, qty} or a set from the look builder {id, type:"set", items:[ids], pack, qty}
  function validLine(i) {
    if (!i) return false;
    if (i.type === "set") return Array.isArray(i.items) && i.items.length > 0 && i.items.every(function (x) { return P[x]; });
    return !!P[i.id];
  }
  function normLine(i) {
    var q = Math.max(1, Math.min(9, i.qty | 0 || 1));
    if (i.type === "set") return { id: String(i.id), type: "set", items: i.items.map(String), pack: i.pack || "none", qty: q };
    return { id: String(i.id), qty: q };
  }
  var bag = load(BAG, []).filter(validLine).map(normLine);''')

sub(J, '''  function totals() {
    var t = { count: 0, subtotal: 0, regular: 0 };
    bag.forEach(function (i) { var p = P[i.id]; t.count += i.qty; t.subtotal += p.price * i.qty; t.regular += (p.regular || p.price) * i.qty; });''',
'''  function lineInfo(i) {
    if (i.type !== "set") { var p = P[i.id]; return { name: p.name, price: p.price, regular: p.regular || p.price, img: img(p), pieces: 1 }; }
    var pk = GIFT_BY[i.pack] || GIFT_BY.none || { price: 0, label: "", key: "none" };
    var price = pk.price || 0, regular = pk.price || 0;
    i.items.forEach(function (x) { price += P[x].price; regular += P[x].regular || P[x].price; });
    var isGift = pk.key && pk.key !== "none";
    return { set: true, gift: isGift, pack: pk, name: (isGift ? "Gift set" : "Your look") + " · " + i.items.length + " pieces",
      price: price, regular: regular, img: img(P[i.items[0]]), pieces: i.items.length };
  }

  function totals() {
    var t = { count: 0, subtotal: 0, regular: 0 };
    bag.forEach(function (i) { var L = lineInfo(i); t.count += i.qty * L.pieces; t.subtotal += L.price * i.qty; t.regular += L.regular * i.qty; });''')

sub(J, '''    announce(q < 1 ? P[id].name + " removed from bag." : P[id].name + ", quantity " + Math.min(9, q) + ".");
  }''', '''    var nm = lineInfo(it).name;
    announce(q < 1 ? nm + " removed from bag." : nm + ", quantity " + Math.min(9, q) + ".");
  }
  function addSet(items, pack) {
    items = items.map(String).filter(function (x) { return P[x]; });
    if (!items.length) return;
    pack = GIFT_BY[pack] ? pack : "none";
    var id = "set-" + items.join("-") + "-" + pack;
    var it = bag.find(function (i) { return i.id === id; });
    if (it) it.qty = Math.min(9, it.qty + 1); else bag.push({ id: id, type: "set", items: items, pack: pack, qty: 1 });
    save(BAG, bag); renderAll(); bump();
  }''')

sub(J, '''  function lineHTML(i, big) {
    var p = P[i.id];''', '''  function qtyHTML(i) {
    return '<div class="qty"><button type="button" data-qty="-1" data-id="' + i.id + '" aria-label="Decrease quantity">−</button>' +
      '<span>' + i.qty + '</span><button type="button" data-qty="1" data-id="' + i.id + '" aria-label="Increase quantity">+</button></div>';
  }
  function setLineHTML(i, big) {
    var L = lineInfo(i);
    var thumbs = i.items.slice(0, 3).map(function (x) { return '<img src="' + esc(img(P[x])) + '" alt="" width="44" height="44">'; }).join("");
    var list = i.items.map(function (x) { return '<li><a href="' + purl(x) + '">' + esc(P[x].name) + '</a><span>' + rs(P[x].price) + '</span></li>'; }).join("") +
      (L.gift ? '<li class="set-pack-li"><span>🎁 ' + esc(L.pack.label) + '</span><span>' + (L.pack.price ? rs(L.pack.price) : "Free") + '</span></li>' : "");
    return '<div class="line-item set-line' + (big ? " big" : "") + '">' +
      '<span class="set-thumbs">' + thumbs + '</span>' +
      '<div><h4><span class="set-badge">' + (L.gift ? "🎁 Gift set" : "✦ Your look") + '</span>' + i.items.length + ' pieces' + (L.gift ? " · " + esc(L.pack.label) : "") + '</h4>' +
      '<ul class="set-list">' + list + '</ul>' + qtyHTML(i) + '</div>' +
      '<div class="line-price">' + rs(L.price * i.qty) + (L.regular > L.price ? '<del>' + rs(L.regular * i.qty) + '</del>' : "") +
      '<button type="button" class="line-remove" data-remove="' + i.id + '">Remove</button></div></div>';
  }
  function lineHTML(i, big) {
    if (i.type === "set") return setLineHTML(i, big);
    var p = P[i.id];''')

sub(J, '''    bag.forEach(function (i) {
      inBag[i.id] = 1;
      (P[i.id].filters || []).forEach(function (f) { if (WHO.indexOf(f) > -1) who[f] = 1; if (TYPES.indexOf(f) > -1) types[f] = 1; });
    });''', '''    bag.forEach(function (i) {
      (i.type === "set" ? i.items : [i.id]).forEach(function (pid) {
        inBag[pid] = 1;
        (P[pid].filters || []).forEach(function (f) { if (WHO.indexOf(f) > -1) who[f] = 1; if (TYPES.indexOf(f) > -1) types[f] = 1; });
      });
    });''')

sub(J, '''  function coLineHTML(i) {
    var p = P[i.id];''', '''  function coLineHTML(i) {
    if (i.type === "set") {
      var L = lineInfo(i);
      return '<div class="co-line co-set"><span class="co-thumb"><img src="' + esc(L.img) + '" alt="" width="56" height="56"><i>' + i.qty + '</i></span>' +
        '<span class="co-name"><b>' + (L.gift ? "🎁 Gift set" : "✦ Your look") + '</b> · ' + i.items.map(function (x) { return esc(P[x].name); }).join(", ") +
        (L.gift ? " · " + esc(L.pack.label) : "") + '</span><b>' + rs(L.price * i.qty) + '</b></div>';
    }
    var p = P[i.id];''')

sub(J, '''      $("#ty-lines").innerHTML = o.items.filter(function (i) { return P[i.id]; }).map(coLineHTML).join("");''',
       '''      $("#ty-lines").innerHTML = o.items.filter(validLine).map(normLine).map(coLineHTML).join("");''')

# ---------- look builder: own packaging state, total includes it, adds one set ----------
sub(J, '''  var LB = $("#look-builder"), lbState = { look: "her", sel: {} };''', '''  var LB = $("#look-builder"), lbState = { look: "her", sel: {}, pack: "none" };''')
sub(J, '''    var ids = look.slots.map(function (s) { return lbState.sel[s.key]; }).filter(Boolean);
    $("#lb-sum").textContent = rs(ids.reduce(function (n, i) { return n + P[i].price; }, 0));
    $("#lb-reg").textContent = rs(ids.reduce(function (n, i) { return n + (P[i].regular || P[i].price); }, 0));
    var all = $("#lb-all");
    all.setAttribute("data-add-many", ids.join(","));
    all.disabled = !ids.length;
    if (!all._label) all._label = all.innerHTML;
    all.innerHTML = ids.length ? all._label.replace(/Add .*$/, ids.length === look.slots.length ? "Add full look to bag" : "Add " + ids.length + (ids.length === 1 ? " piece" : " pieces") + " to bag") : "Pick at least one piece";''',
'''    var ids = look.slots.map(function (s) { return lbState.sel[s.key]; }).filter(Boolean);
    var pk = GIFT_BY[lbState.pack] || { price: 0, key: "none", label: "" };
    var packPrice = ids.length ? pk.price || 0 : 0;
    $("#lb-sum").textContent = rs(ids.reduce(function (n, i) { return n + P[i].price; }, 0) + packPrice);
    $("#lb-reg").textContent = rs(ids.reduce(function (n, i) { return n + (P[i].regular || P[i].price); }, 0) + packPrice);
    var tl = $("#lb-total-label"); if (tl) tl.textContent = pk.key !== "none" && ids.length ? "Full look + " + pk.label : "Full look";
    var all = $("#lb-all");
    all.setAttribute("data-add-set", ids.join(","));
    all.setAttribute("data-pack", lbState.pack);
    all.disabled = !ids.length;
    if (!all._label) all._label = all.innerHTML;
    var txt = pk.key !== "none" ? "Add gift set to bag" : (ids.length === look.slots.length ? "Add full look to bag" : "Add " + ids.length + (ids.length === 1 ? " piece" : " pieces") + " to bag");
    all.innerHTML = ids.length ? all._label.replace(/Add .*$/, txt) : "Pick at least one piece";
    $$("[data-lb-pack]").forEach(function (b) { var on = b.getAttribute("data-lb-pack") === lbState.pack; b.classList.toggle("on", on); b.setAttribute("aria-checked", on ? "true" : "false"); });
    var lg = $("#lb-gift-label"); if (lg) lg.textContent = pk.key === "none" ? "No gift packaging" : pk.label + " · " + (pk.price ? "+ " + rs(pk.price) : "Free");''')
sub(J, '''      var t = e.target.closest("[data-pick],[data-look-set]");
      if (!t) return;''', '''      var t = e.target.closest("[data-pick],[data-look-set],[data-lb-pack]");
      if (!t) return;
      if (t.hasAttribute("data-lb-pack")) { lbState.pack = t.getAttribute("data-lb-pack"); renderLook(); return; }''')
# remove lb label handling from paintGift (look builder now has its own packaging)
sub(J, '''    var lg = $("#lb-gift-label");
    if (lg) { var g = GIFT_BY[gift.pack]; lg.textContent = g.key === "none" ? "No gift packaging" : g.label + " · " + (g.price ? "+ " + rs(g.price) : "Free"); }
''', "")
# click: add a set
sub(J, '''    if (t.hasAttribute("data-add-many")) {''', '''    if (t.hasAttribute("data-add-set")) {
      var sids = t.getAttribute("data-add-set").split(",").filter(Boolean), spk = t.getAttribute("data-pack") || "none";
      if (!sids.length) return;
      if (sids.length === 1 && spk === "none") addToBag(sids[0], 1); else addSet(sids, spk);
      announce((spk !== "none" ? "Gift set" : "Look") + " added to bag.");
      return openPanel("bag");
    }
    if (t.hasAttribute("data-add-many")) {''')
sub(J, '''    var t = e.target.closest("[data-open],[data-close],[data-add],[data-add-many],''', '''    var t = e.target.closest("[data-open],[data-close],[data-add],[data-add-set],[data-add-many],''')

# ---------- server-rendered look builder ----------
L = "tools/genz/look_builder.py"
sub(L, '''f'data-gift-pick="{g["key"]}" aria-label=''', '''f'data-lb-pack="{g["key"]}" aria-label=''')
sub(L, '''            <div class="lb-total"><span>Full look</span>''', '''            <div class="lb-total"><span id="lb-total-label">Full look</span>''')
sub(L, '''id="lb-all" data-add-many="{ids}">''', '''id="lb-all" data-add-set="{ids}" data-pack="none">''')

# ---------- styles ----------
C = "frontend/assets/css/pages.css"
s = open(C, encoding="utf-8").read()
s += '''
/* gift set / look lines in bag, cart and checkout */
.line-item.set-line { grid-template-columns: 72px 1fr auto; align-items: start; }
.set-thumbs { position: relative; width: 72px; height: 80px; }
.set-thumbs img { position: absolute; width: 46px !important; height: 46px !important; border-radius: 8px; border: 2px solid #fff; object-fit: cover; box-shadow: 0 2px 6px rgba(0,0,0,.12); }
.set-thumbs img:nth-child(1) { left: 0; top: 0; z-index: 3; }
.set-thumbs img:nth-child(2) { left: 22px; top: 14px; z-index: 2; }
.set-thumbs img:nth-child(3) { left: 8px; top: 32px; z-index: 1; }
.set-badge { display: inline-block; margin-right: 6px; padding: 2px 8px; border-radius: 999px; background: var(--pg-accent); color: var(--pg-accent-ink); font-size: 11px; font-weight: 700; vertical-align: 1px; }
.set-list { list-style: none; margin: 6px 0 4px; padding: 8px 10px; background: var(--pg-soft); border-radius: 8px; font-size: 12px; }
.set-list li { display: flex; justify-content: space-between; gap: 8px; padding: 2px 0; }
.set-list a:hover { text-decoration: underline; }
.set-list span { white-space: nowrap; color: var(--pg-muted); }
.set-pack-li { border-top: 1px dashed var(--pg-line); margin-top: 3px; padding-top: 5px !important; font-weight: 600; }
.line-price del { display: block; font-weight: 400; font-size: 11.5px; color: var(--pg-muted); }
.co-set .co-name { font-size: 12.5px; }
'''
open(C, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
