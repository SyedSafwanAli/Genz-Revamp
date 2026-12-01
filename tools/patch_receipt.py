"""One-off: thank-you page becomes a full order receipt with Print / Save as PDF (run from repo root)."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:80])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

P = "tools/genz/pages.py"
s = open(P, encoding="utf-8").read()
a = s.index("def thank_you(T, ctx):")
b = s.index("# ---------------------------------------------------------------- Wishlist")
NEW = '''def thank_you(T, ctx):
    printer = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
               '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/></svg>')
    body = f\'\'\'
  <div class="wrap pg">
    <div class="ty" id="ty">
      <div class="ty-hero no-print">
        <span class="ty-ic">{I["check"]}</span>
        <h1 class="pg-title">Thank you<span id="ty-name"></span>!</h1>
        <p class="pg-sub">Your order has been placed. We'll keep you posted on <b id="ty-phone-top">your phone</b>.</p>
        <div class="ty-actions">
          <button class="{T.btn["primary"]}" type="button" data-print>{printer} Print / Save as PDF</button>
          <a class="{T.btn["secondary"]}" href="shop.html">Continue shopping</a>
        </div>
      </div>

      <article class="receipt" id="receipt" aria-label="Order receipt">
        <header class="rc-head">
          <div class="rc-brand"><span class="rc-logo">GEN <b>Z</b></span><small>JEWELLERY</small></div>
          <div class="rc-meta">
            <span class="rc-tag">Order receipt</span>
            <b id="ty-number">#—</b>
            <small id="ty-date">—</small>
          </div>
        </header>

        <div class="rc-status no-print-hide">
          <span class="rc-dot"></span> <b>Order placed</b> · <span id="ty-pay-status">Pay cash when your order arrives</span>
        </div>

        <div class="rc-grid">
          <section><h3>Deliver to</h3>
            <p><b id="ty-cust">—</b><br><span id="ty-addr">—</span><br><span id="ty-phone">—</span><span id="ty-email-wrap" hidden><br><span id="ty-email"></span></span></p>
            <p class="rc-notes" id="ty-notes-wrap" hidden><small>Notes:</small> <span id="ty-notes"></span></p>
          </section>
          <section><h3>Payment</h3>
            <p><b id="ty-pay">Cash on Delivery</b><br><span id="ty-pay-note">Pay in cash when your order arrives</span></p>
            <h3>Delivery</h3>
            <p>Free delivery · {STORE["delivery_days"]}</p>
          </section>
        </div>

        <section class="rc-items">
          <h3>Items</h3>
          <div id="ty-items"></div>
        </section>

        <section class="rc-gift" id="ty-gift-wrap" hidden>
          <h3>Gift</h3>
          <p id="ty-gift-pack"></p>
          <div class="gn-card rc-card" id="ty-card" hidden>
            <span class="gn-to">To <b id="ty-card-to">…</b></span>
            <p id="ty-card-note"></p>
            <span class="gn-from">— <b id="ty-card-from">…</b></span>
          </div>
        </section>

        <section class="rc-totals">
          <div><span>Subtotal</span><b id="ty-sub">Rs 0</b></div>
          <div><span>Delivery</span><b>Free</b></div>
          <div id="ty-giftrow" hidden><span id="ty-giftrow-label">Gift packaging</span><b id="ty-giftrow-val"></b></div>
          <div class="rc-save" id="ty-saverow" hidden><span>You saved</span><b id="ty-saved"></b></div>
          <div class="rc-total"><span>Total <small id="ty-total-note">to pay on delivery</small></span><b id="ty-total">Rs 0</b></div>
        </section>

        <footer class="rc-foot">
          <p>Questions about your order? WhatsApp <b>{STORE["phone"]}</b> or email <b>{STORE["email"]}</b>.</p>
          <p>Returns accepted within {STORE["return_days"]} days of delivery for unused items in original packaging.</p>
        </footer>
      </article>

      <ol class="ty-steps no-print">
        <li><b>Order placed</b><span>We've received your order.</span></li>
        <li><b>Packed with care</b><span>Quality-checked and packed for delivery.</span></li>
        <li><b>On its way</b><span>Delivered to your door in {STORE["delivery_days"]}.</span></li>
      </ol>
      <div class="ty-actions no-print">
        <a class="{T.btn["secondary"]}" href="https://wa.me/{STORE["wa"]}" rel="noopener">{I["wa"]} Questions? WhatsApp us</a>
        <a class="{T.btn["secondary"]}" href="track-order.html">Track order</a>
      </div>
      <p class="demo-note no-print">Prototype: this order is saved only in your browser. Real orders will go to WooCommerce.</p>
    </div>
  </div>\'\'\'
    return dict(title="Order placed | Gen Z Jewellery", desc="Thank you for your order.", body=body, cls="page-thanks", noindex=True)


'''
s = s[:a] + NEW + s[b:]
open(P, "w", encoding="utf-8", newline="\n").write(s)

J = "frontend/assets/js/app.js"
s = open(J, encoding="utf-8").read()
a = s.index("  /* ======================= Thank you ======================= */")
b = s.index("  /* ======================= Account / track / contact ======================= */")
NEWJS = r'''  /* ======================= Thank you / receipt ======================= */
  function setText(sel, v) { var el = $(sel); if (el) el.textContent = v; }
  if ($("#ty")) {
    var o = load("genz_last_order", null);
    if (o) {
      var items = (o.items || []).filter(validLine).map(normLine);
      var sub = 0, reg = 0;
      var rows = items.map(function (i) {
        var Li = lineInfo(i); sub += Li.price * i.qty; reg += Li.regular * i.qty;
        if (i.type === "set") {
          var inner = i.items.map(function (x) { return '<li><span>' + esc(P[x].name) + '</span><span>' + rs(P[x].price) + '</span></li>'; }).join("") +
            (Li.gift ? '<li><span>🎁 ' + esc(Li.pack.label) + '</span><span>' + (Li.pack.price ? rs(Li.pack.price) : "Free") + '</span></li>' : "");
          return '<div class="rc-row"><img src="' + esc(Li.img) + '" alt="" width="56" height="56"><div class="rc-name"><b>' + (Li.gift ? "🎁 Gift set" : "✦ Your look") +
            '</b> · ' + i.items.length + ' pieces<ul>' + inner + '</ul></div><span class="rc-qty">× ' + i.qty + '</span><b class="rc-price">' + rs(Li.price * i.qty) + '</b></div>';
        }
        return '<div class="rc-row"><img src="' + esc(Li.img) + '" alt="" width="56" height="56"><div class="rc-name"><b>' + esc(Li.name) + '</b>' +
          '<small>' + rs(Li.price) + ' each' + (Li.regular > Li.price ? ' · <del>' + rs(Li.regular) + '</del>' : "") + '</small></div>' +
          '<span class="rc-qty">× ' + i.qty + '</span><b class="rc-price">' + rs(Li.price * i.qty) + '</b></div>';
      }).join("");
      var gp = (o.gift && o.gift.price) || 0, isEP = o.payment === "easypaisa";
      setText("#ty-number", "#" + o.number);
      setText("#ty-date", new Date(o.date).toLocaleString("en-PK", { day: "numeric", month: "short", year: "numeric", hour: "numeric", minute: "2-digit" }));
      setText("#ty-name", o.name ? ", " + o.name.split(" ")[0] : "");
      setText("#ty-phone-top", o.phone);
      setText("#ty-cust", o.name); setText("#ty-addr", o.address + ", " + o.city); setText("#ty-phone", o.phone);
      if (o.email) { $("#ty-email-wrap").hidden = false; setText("#ty-email", o.email); }
      if (o.notes) { $("#ty-notes-wrap").hidden = false; setText("#ty-notes", o.notes); }
      setText("#ty-pay", isEP ? "EasyPaisa" : "Cash on Delivery");
      setText("#ty-pay-note", isEP ? "Pay from your EasyPaisa account" : "Pay in cash when your order arrives");
      setText("#ty-pay-status", isEP ? "Payment via EasyPaisa" : "Pay cash when your order arrives");
      setText("#ty-total-note", isEP ? "via EasyPaisa" : "to pay on delivery");
      $("#ty-items").innerHTML = rows;
      setText("#ty-sub", rs(sub));
      if (gp) { $("#ty-giftrow").hidden = false; setText("#ty-giftrow-label", "Gift packaging (" + GIFT_BY[o.gift.pack].label + ")"); setText("#ty-giftrow-val", rs(gp)); }
      if (reg > sub) { $("#ty-saverow").hidden = false; setText("#ty-saved", rs(reg - sub)); }
      setText("#ty-total", rs(o.total));
      if (o.gift && (o.gift.label || o.gift.note)) {
        $("#ty-gift-wrap").hidden = false;
        setText("#ty-gift-pack", o.gift.pack && o.gift.pack !== "none" ? "Packed in: " + GIFT_BY[o.gift.pack].label : "Standard packaging");
        if (o.gift.note) {
          $("#ty-card").hidden = false;
          setText("#ty-card-to", o.gift.to || "…"); setText("#ty-card-note", o.gift.note); setText("#ty-card-from", o.gift.from || "…");
        }
      }
    } else {
      $("#ty").innerHTML = '<div class="empty big"><h1 class="pg-title">No recent order</h1>' +
        '<p>We couldn\'t find an order placed from this browser.</p>' +
        '<a class="btn btn-dark" href="shop.html">Shop jewellery</a></div>';
    }
  }
  document.addEventListener("click", function (e) { if (e.target.closest("[data-print]")) window.print(); });

'''
s = s[:a] + NEWJS + s[b:]
open(J, "w", encoding="utf-8", newline="\n").write(s)

C = "frontend/assets/css/pages.css"
s = open(C, encoding="utf-8").read()
s += '''
/* ---------- Thank you: order receipt ---------- */
.ty { max-width: 760px; }
.ty-hero { text-align: center; margin-bottom: 24px; }
.ty-hero .ty-actions { margin-top: 18px; }
.receipt { text-align: left; background: #fff; border: 1px solid var(--pg-line); border-radius: var(--pg-radius-lg); box-shadow: 0 12px 40px rgba(0,0,0,.06); overflow: hidden; margin-bottom: 26px; }
.rc-head { display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 20px 22px; background: var(--pg-ink); color: #fff; }
.rc-logo { font-family: var(--pg-head-font); font-weight: 800; font-size: 26px; letter-spacing: .04em; line-height: 1; }
.rc-logo b { color: var(--pg-accent); }
.rc-brand small { display: block; font-size: 9px; letter-spacing: .45em; margin-top: 3px; opacity: .8; }
.rc-meta { text-align: right; }
.rc-meta b { display: block; font-size: 20px; }
.rc-meta small { opacity: .75; font-size: 12px; }
.rc-tag { display: inline-block; font-size: 10px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; background: rgba(255,255,255,.14); padding: 3px 8px; border-radius: 999px; margin-bottom: 4px; }
.rc-status { display: flex; align-items: center; gap: 8px; padding: 12px 22px; background: #eaf8f0; color: #126c43; font-size: 13.5px; }
.rc-dot { width: 9px; height: 9px; border-radius: 50%; background: #1fa86a; box-shadow: 0 0 0 4px rgba(31,168,106,.2); }
.receipt section { padding: 18px 22px; border-top: 1px solid var(--pg-line); }
.receipt h3 { margin: 0 0 8px; font-size: 11.5px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: var(--pg-muted); }
.receipt p { margin: 0 0 12px; font-size: 14px; line-height: 1.55; }
.rc-grid { display: grid; gap: 0; }
.rc-grid section + section { border-top: 1px solid var(--pg-line); }
.rc-notes small { color: var(--pg-muted); }
.rc-row { display: grid; grid-template-columns: 56px 1fr auto auto; gap: 12px; align-items: start; padding: 10px 0; border-bottom: 1px dashed var(--pg-line); }
.rc-row:last-child { border-bottom: 0; }
.rc-row img { width: 56px; height: 56px; object-fit: cover; border-radius: 8px; }
.rc-name { font-size: 14px; line-height: 1.35; }
.rc-name small { display: block; color: var(--pg-muted); font-size: 12px; margin-top: 2px; }
.rc-name ul { list-style: none; margin: 6px 0 0; padding: 6px 10px; background: var(--pg-soft); border-radius: 8px; font-size: 12.5px; }
.rc-name li { display: flex; justify-content: space-between; gap: 10px; padding: 2px 0; }
.rc-qty { color: var(--pg-muted); font-size: 13px; padding-top: 2px; }
.rc-price { font-size: 14px; padding-top: 2px; white-space: nowrap; }
.rc-gift p { margin-bottom: 10px; }
.rc-card { max-width: 360px; transform: none; }
.rc-totals div { display: flex; justify-content: space-between; padding: 5px 0; font-size: 14px; }
.rc-save b { color: var(--pg-ok); }
.rc-total { margin-top: 8px; padding-top: 12px !important; border-top: 2px solid var(--pg-ink); font-weight: 700; }
.rc-total small { font-weight: 400; color: var(--pg-muted); font-size: 12px; margin-left: 4px; }
.rc-total b { font-size: 24px; }
.rc-foot { padding: 16px 22px; background: var(--pg-soft); font-size: 12.5px; color: var(--pg-muted); }
.rc-foot p { margin: 0 0 4px; font-size: 12.5px; }
@media (min-width: 700px) {
  .rc-grid { grid-template-columns: 1fr 1fr; }
  .rc-grid section + section { border-top: 0; border-left: 1px solid var(--pg-line); }
}

/* ---------- Print: only the receipt ---------- */
@media print {
  @page { margin: 12mm; }
  body { background: #fff !important; padding: 0 !important; }
  body.page-thanks > *:not(main), .no-print, .announce, .marquee, .header, .footer, .bottom-nav, .wa, .toast, .bag-pill, .panel, .crumbs { display: none !important; }
  .page-thanks main, .page-thanks .wrap, .page-thanks .pg, .page-thanks .ty { padding: 0 !important; margin: 0 !important; max-width: none !important; }
  .receipt { box-shadow: none; border: 1px solid #ccc; border-radius: 0; }
  .rc-head { background: #fff !important; color: #000 !important; border-bottom: 2px solid #000; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .rc-logo b { color: #000; }
  .rc-tag { background: #eee; color: #000; }
  .rc-status, .rc-foot, .rc-name ul { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .rc-row { break-inside: avoid; }
}
'''
open(C, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
