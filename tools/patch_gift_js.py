"""One-off: gift packaging + note card logic in app.js (run from repo root)."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:70])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

J = "frontend/assets/js/app.js"
sub(J, '''  function totals() {
    var t = { count: 0, subtotal: 0, regular: 0 };''', '''  /* Gift packaging + note card (order-level) */
  var GIFT = window.GENZ_GIFT || [];
  var GIFT_BY = {}; GIFT.forEach(function (g) { GIFT_BY[g.key] = g; });
  var gift = load("genz_gift", { pack: "none", noteOn: false, to: "", note: "", from: "" });
  if (!GIFT_BY[gift.pack]) gift.pack = "none";
  function saveGift() { save("genz_gift", gift); }
  function giftSummary() {
    var parts = [];
    if (gift.pack !== "none" && GIFT_BY[gift.pack]) parts.push(GIFT_BY[gift.pack].label);
    if (gift.noteOn && (gift.note || "").trim()) parts.push("note card");
    return parts.join(" + ");
  }

  function totals() {
    var t = { count: 0, subtotal: 0, regular: 0 };''')
sub(J, '''    t.saved = t.regular - t.subtotal; t.delivery = bag.length ? DELIVERY : 0; t.total = t.subtotal + t.delivery;''',
       '''    t.saved = t.regular - t.subtotal; t.delivery = bag.length ? DELIVERY : 0;
    t.gift = bag.length && GIFT_BY[gift.pack] ? GIFT_BY[gift.pack].price : 0;
    t.total = t.subtotal + t.delivery + t.gift;''')
sub(J, '''      el.textContent = k === "delivery" ? (t.delivery ? rs(t.delivery) : "Free") : rs(t[k] || 0);''',
       '''      el.textContent = (k === "delivery" || k === "gift") ? (t[k] ? rs(t[k]) : "Free") : rs(t[k] || 0);''')
sub(J, '''    $$("[data-sum-row=saved]").forEach(function (el) { el.hidden = !(t.saved > 0); });''', '''    $$("[data-sum-row=saved]").forEach(function (el) { el.hidden = !(t.saved > 0); });
    var gs = giftSummary();
    $$("[data-sum-row=gift]").forEach(function (el) { el.hidden = !gs || !bag.length; });
    $$("[data-gift-label]").forEach(function (el) { el.textContent = "Gift: " + gs; });
    paintGift();''')
sub(J, '''      el.innerHTML = (bag.length ? bag.map(function (i) { return lineHTML(i, false); }).join("") : '<p class="bag-empty">Your bag is empty.</p>') + suggestHTML();''',
       '''      var gp = bag.length ? '<a class="gift-link" href="' + ROOT + 'cart.html#gift"><span aria-hidden="true">🎁</span><span>' +
        (giftSummary() ? 'Gift: <b>' + esc(giftSummary()) + '</b> · Edit' : 'Sending a gift? Add packaging &amp; a note card') + '</span></a>' : "";
      el.innerHTML = (bag.length ? bag.map(function (i) { return lineHTML(i, false); }).join("") : '<p class="bag-empty">Your bag is empty.</p>') + gp + suggestHTML();''')
sub(J, '''  /* ======================= Shop page ======================= */''', '''  /* ======================= Gift UI ======================= */
  function paintGift() {
    $$("[data-gift-pack]").forEach(function (r) { r.checked = r.value === gift.pack; });
    $$("[data-gift-note-on]").forEach(function (c) { c.checked = !!gift.noteOn; });
    $$("[data-gift-note-fields]").forEach(function (f) { f.hidden = !gift.noteOn; });
    $$("[data-gift-field]").forEach(function (i) { if (document.activeElement !== i) i.value = gift[i.getAttribute("data-gift-field")] || ""; });
    $$("[data-gift-count]").forEach(function (c) { c.textContent = (gift.note || "").length; });
    $$("[data-gift-show]").forEach(function (s) {
      var k = s.getAttribute("data-gift-show"), v = (gift[k] || "").trim();
      s.textContent = v || (k === "note" ? "Your message will appear here." : "…");
    });
    $$("[data-gift-pick]").forEach(function (b) { var on = b.getAttribute("data-gift-pick") === gift.pack; b.classList.toggle("on", on); b.setAttribute("aria-checked", on ? "true" : "false"); });
    var lg = $("#lb-gift-label");
    if (lg) { var g = GIFT_BY[gift.pack]; lg.textContent = g.key === "none" ? "No gift packaging" : g.label + " · " + (g.price ? "+ " + rs(g.price) : "Free"); }
  }
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (t.hasAttribute("data-gift-pack")) { gift.pack = t.value; saveGift(); renderAll(); }
    else if (t.hasAttribute("data-gift-note-on")) {
      gift.noteOn = t.checked; saveGift(); renderAll();
      if (t.checked) { var f = t.closest("[data-gift-ui]").querySelector("[data-gift-field=to]"); if (f) f.focus(); }
    }
  });
  document.addEventListener("input", function (e) {
    var t = e.target;
    if (t.hasAttribute("data-gift-field")) { gift[t.getAttribute("data-gift-field")] = t.value; saveGift(); renderAll(); }
  });
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-gift-pick]");
    if (b) { gift.pack = b.getAttribute("data-gift-pick"); saveGift(); renderAll(); }
  });

  /* ======================= Shop page ======================= */''')
sub(J, '''        payment: form.elements.payment.value, items: bag.slice(), total: t.total, date: new Date().toISOString()
      };''', '''        payment: form.elements.payment.value, items: bag.slice(), total: t.total, date: new Date().toISOString(),
        gift: { pack: gift.pack, label: giftSummary(), price: t.gift, to: gift.noteOn ? gift.to : "", note: gift.noteOn ? gift.note : "", from: gift.noteOn ? gift.from : "" }
      };''')
sub(J, '''      form.dataset.placed = "1"; bag = []; save(BAG, bag);''', '''      form.dataset.placed = "1"; bag = []; save(BAG, bag);
      save("genz_gift", { pack: "none", noteOn: false, to: "", note: "", from: "" });''')
sub(J, '''      $("#ty-phone").textContent = o.phone;''', '''      $("#ty-phone").textContent = o.phone;
      if (o.gift && o.gift.label) { $("#ty-gift-wrap").hidden = false; $("#ty-gift").textContent = o.gift.label + (o.gift.note ? " — “" + o.gift.note + "”" : ""); }''')
print("patched")
