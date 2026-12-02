/* Gen Z Jewellery — shared site script for both designs.
   Bag + wishlist (localStorage demo), panels, product page, shop filters,
   cart, checkout, thank-you, account/track/contact forms, home-page widgets.
   When the site moves to WordPress, the bag/checkout parts are replaced by WooCommerce. */
(function () {
  "use strict";

  var html = document.documentElement;
  var ROOT = html.getAttribute("data-root") || "";
  var ASSETS = html.getAttribute("data-assets") || "assets/";
  var P = window.GENZ_PRODUCTS || {};
  var DELIVERY = 0;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(s, el) { return (el || document).querySelector(s); }
  function $$(s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); }
  function rs(n) { return "Rs " + Number(n).toLocaleString("en-PK"); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function load(k, fb) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? fb : v; } catch (e) { return fb; } }
  function save(k, v) {
    try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {}
    if (k === "genz_bag" || k === "genz_gift") queueSync();
  }
  function asset(u) { return /^(https?:)?\/\//.test(u) || u.charAt(0) === "/" ? u : ASSETS + u; }
  function img(p) { return asset(p.img); }
  function purl(id) { return ROOT + "product/" + P[id].slug + "/"; }
  function params() { return new URLSearchParams(location.search); }

  /* ======================= Bag & wishlist state ======================= */
  var BAG = "genz_bag", WISH = "genz_wish";
  // A bag line is either a product {id, qty} or a set from the look builder {id, type:"set", items:[ids], pack, qty}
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
  var bag = load(BAG, []).filter(validLine).map(normLine);
  var wish = load(WISH, []).map(String).filter(function (id) { return P[id]; });

  /* Gift packaging + note card (order-level) */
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

  function lineInfo(i) {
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
    bag.forEach(function (i) { var L = lineInfo(i); t.count += i.qty * L.pieces; t.subtotal += L.price * i.qty; t.regular += L.regular * i.qty; });
    t.saved = t.regular - t.subtotal; t.delivery = bag.length ? DELIVERY : 0;
    t.gift = bag.length && GIFT_BY[gift.pack] ? GIFT_BY[gift.pack].price : 0;
    t.total = t.subtotal + t.delivery + t.gift;
    // Once the server has the bag, show WooCommerce's own total (prices, fees) instead of the browser's sum.
    if (!dirty && serverTotal !== null && bag.length) t.total = serverTotal;
    return t;
  }

  function addToBag(id, qty) {
    id = String(id); qty = Math.max(1, Math.min(9, parseInt(qty, 10) || 1));
    if (!P[id]) return;
    if (P[id].out) { toast("Sorry, " + P[id].name + " is out of stock"); return; }
    var it = bag.find(function (i) { return i.id === id; });
    if (it) it.qty = Math.min(9, it.qty + qty); else bag.push({ id: id, qty: Math.min(9, qty) });
    save(BAG, bag); renderAll(); bump();
  }
  function setQty(id, q) {
    var it = bag.find(function (i) { return i.id === id; });
    if (!it) return;
    if (q < 1) bag = bag.filter(function (i) { return i.id !== id; }); else it.qty = Math.min(9, q);
    save(BAG, bag); renderAll();
    var nm = lineInfo(it).name;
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
  }
  function bump() {
    $$("[data-bag-count]").forEach(function (c) { c.classList.remove("bump"); void c.offsetWidth; c.classList.add("bump"); });
  }
  function announce(m) { var s = $("#bag-status"); if (s) s.textContent = m; }

  function qtyHTML(i) {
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
    var p = P[i.id];
    return '<div class="line-item' + (big ? " big" : "") + '">' +
      '<a href="' + purl(i.id) + '"><img src="' + esc(img(p)) + '" alt="" width="72" height="80"></a>' +
      '<div><h4><a href="' + purl(i.id) + '">' + esc(p.name) + '</a></h4>' +
      (big ? '<p class="li-price">' + rs(p.price) + (p.regular > p.price ? ' <del>' + rs(p.regular) + '</del>' : "") + '</p>' : "") +
      '<div class="qty"><button type="button" data-qty="-1" data-id="' + i.id + '" aria-label="Decrease quantity">−</button>' +
      '<span>' + i.qty + '</span><button type="button" data-qty="1" data-id="' + i.id + '" aria-label="Increase quantity">+</button></div></div>' +
      '<div class="line-price">' + rs(p.price * i.qty) +
      '<button type="button" class="line-remove" data-remove="' + i.id + '">Remove</button></div></div>';
  }
  /* Suggestions shown in the bag drawer: pieces that share categories with what's in the bag */
  var TYPES = ["necklaces", "chains", "bracelets", "bangles", "earrings"], WHO = ["women", "men", "islamic"];
  function suggestions(n) {
    // "Pair it with": same audience (women / men / islamic), but a different kind of piece than what's in the bag
    var inBag = {}, who = {}, types = {};
    bag.forEach(function (i) {
      (i.type === "set" ? i.items : [i.id]).forEach(function (pid) {
        inBag[pid] = 1;
        (P[pid].filters || []).forEach(function (f) { if (WHO.indexOf(f) > -1) who[f] = 1; if (TYPES.indexOf(f) > -1) types[f] = 1; });
      });
    });
    return Object.keys(P).filter(function (id) { return !inBag[id]; }).map(function (id) {
      var p = P[id], s = 0, f = p.filters || [];
      f.forEach(function (x) { if (who[x]) s += 2; });
      var myTypes = f.filter(function (x) { return TYPES.indexOf(x) > -1; });
      if (bag.length && myTypes.length) s += myTypes.some(function (x) { return types[x]; }) ? -1 : 2;
      var off = p.regular > p.price ? (p.regular - p.price) / p.regular : 0;
      return { id: id, s: s + off };
    }).sort(function (a, b) { return b.s - a.s || b.id - a.id; }).slice(0, n).map(function (x) { return x.id; });
  }
  function suggestHTML() {
    var ids = suggestions(6);
    if (!ids.length) return "";
    return '<div class="bag-suggest"><h3>' + (bag.length ? "Pair it with" : "Popular right now") + '</h3><div class="sg-row">' +
      ids.map(function (id) {
        var p = P[id];
        return '<div class="sg-item"><a class="sg-img" href="' + purl(id) + '"><img src="' + esc(img(p)) + '" alt="" width="140" height="140" loading="lazy"></a>' +
          '<a class="sg-name" href="' + purl(id) + '">' + esc(p.name) + '</a>' +
          '<span class="sg-price">' + rs(p.price) + (p.regular > p.price ? ' <del>' + rs(p.regular) + '</del>' : "") + '</span>' +
          '<button class="sg-add" type="button" data-add="' + id + '" aria-label="Add ' + esc(p.name) + ' to bag">+ Add</button></div>';
      }).join("") + '</div></div>';
  }
  function coLineHTML(i) {
    if (i.type === "set") {
      var L = lineInfo(i);
      return '<div class="co-line co-set"><span class="co-thumb"><img src="' + esc(L.img) + '" alt="" width="56" height="56"><i>' + i.qty + '</i></span>' +
        '<span class="co-name"><b>' + (L.gift ? "🎁 Gift set" : "✦ Your look") + '</b> · ' + i.items.map(function (x) { return esc(P[x].name); }).join(", ") +
        (L.gift ? " · " + esc(L.pack.label) : "") + '</span><b>' + rs(L.price * i.qty) + '</b></div>';
    }
    var p = P[i.id];
    return '<div class="co-line"><span class="co-thumb"><img src="' + esc(img(p)) + '" alt="" width="56" height="56"><i>' + i.qty + '</i></span>' +
      '<span class="co-name">' + esc(p.name) + '</span><b>' + rs(p.price * i.qty) + '</b></div>';
  }

  function renderAll() {
    var t = totals();
    $$("[data-bag-count]").forEach(function (el) { el.textContent = t.count; el.setAttribute("data-count", t.count); });
    $$("[data-wish-count]").forEach(function (el) { el.textContent = wish.length; el.setAttribute("data-count", wish.length); });
    $$("[data-bag-items]").forEach(function (el) {
      var gp = bag.length ? '<a class="gift-link" href="' + ROOT + 'cart/#gift"><span aria-hidden="true">🎁</span><span>' +
        (giftSummary() ? 'Gift: <b>' + esc(giftSummary()) + '</b> · Edit' : 'Sending a gift? Add packaging &amp; a note card') + '</span></a>' : "";
      el.innerHTML = (bag.length ? bag.map(function (i) { return lineHTML(i, false); }).join("") : '<p class="bag-empty">Your bag is empty.</p>') + gp + suggestHTML();
    });
    $$("[data-sum]").forEach(function (el) {
      var k = el.getAttribute("data-sum");
      el.textContent = (k === "delivery" || k === "gift") ? (t[k] ? rs(t[k]) : "Free") : rs(t[k] || 0);
    });
    $$("[data-sum-row=saved]").forEach(function (el) { el.hidden = !(t.saved > 0); });
    var gs = giftSummary();
    $$("[data-sum-row=gift]").forEach(function (el) { el.hidden = !gs || !bag.length; });
    $$("[data-gift-label]").forEach(function (el) { el.textContent = "Gift: " + gs; });
    paintGift();
    // social design: floating bag pill
    var pill = $("#bag-pill");
    if (pill) {
      $("#pill-text").textContent = t.count + (t.count === 1 ? " item · " : " items · ") + rs(t.total);
      pill.classList.toggle("show", t.count > 0);
      pill.setAttribute("aria-hidden", t.count > 0 ? "false" : "true");
      var pa = $("a", pill); if (pa) pa.setAttribute("tabindex", t.count > 0 ? "0" : "-1");
    }
    // cart page
    var ci = $("#cart-items");
    if (ci) {
      ci.innerHTML = bag.map(function (i) { return lineHTML(i, true); }).join("");
      $("#cart-page").hidden = !bag.length; $("#cart-empty").hidden = !!bag.length;
    }
    // checkout
    $$("[data-co-lines]").forEach(function (el) { el.innerHTML = bag.map(coLineHTML).join(""); });
    var cf = $("#co-form");
    if (cf && !cf.dataset.placed) {
      var empty = !bag.length;
      $(".co-layout").hidden = empty; $("#co-mobile-sum").hidden = empty; $("#co-empty").hidden = !empty;
    }
    paintWish();
  }

  function paintWish() {
    $$("[data-wish]").forEach(function (b) {
      var on = wish.indexOf(b.getAttribute("data-wish")) > -1;
      b.classList.toggle("on", on); b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    var grid = $("#wish-grid");
    if (grid) {
      $$("[data-wish-item]", grid).forEach(function (el) { el.hidden = wish.indexOf(el.getAttribute("data-wish-item")) < 0; });
      $("#wish-empty").hidden = wish.length > 0;
    }
  }
  function toggleWish(id) {
    var i = wish.indexOf(id);
    if (i > -1) wish.splice(i, 1); else wish.push(id);
    save(WISH, wish); renderAll();
    announce(P[id].name + (i > -1 ? " removed from wishlist." : " saved to wishlist."));
  }

  /* ======================= Bag <-> WooCommerce cart ======================= */
  // The bag in this browser updates instantly; every change is also sent to WooCommerce
  // (/?wc-ajax=genz_bag), which answers with the cart as it really is (stock checked).
  var SYNC_URL = ROOT + "?wc-ajax=genz_bag", syncTimer = null, syncing = null, dirty = load("genz_bag_dirty", false), serverTotal = null;
  function queueSync() {
    dirty = true; serverTotal = null; try { localStorage.setItem("genz_bag_dirty", "true"); } catch (e) {}
    clearTimeout(syncTimer); syncTimer = setTimeout(pushBag, 250);
  }
  function adopt(state) {
    if (!state) return;
    var b = (state.bag || []).filter(validLine).map(normLine);
    if (JSON.stringify(b) !== JSON.stringify(bag)) { bag = b; try { localStorage.setItem(BAG, JSON.stringify(bag)); } catch (e) {} }
    serverTotal = typeof state.total === "number" ? state.total : null;
    if (state.gift) { gift = state.gift; if (!GIFT_BY[gift.pack]) gift.pack = "none"; try { localStorage.setItem("genz_gift", JSON.stringify(gift)); } catch (e) {} }
    renderAll();
  }
  function pushBag() {
    clearTimeout(syncTimer);
    var body = JSON.stringify({ bag: bag, gift: gift });
    syncing = fetch(SYNC_URL, { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json", "X-Genz-Bag": "1" }, body: body })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (!j || !j.success) return false;
        if (JSON.stringify({ bag: bag, gift: gift }) !== body) return false; // changed meanwhile: the next sync covers it
        dirty = false; try { localStorage.removeItem("genz_bag_dirty"); } catch (e) {}
        adopt(j.data);
        return true;
      })
      .catch(function () { return false; })
      .then(function (ok) { syncing = null; return ok; });
    return syncing;
  }
  // Resolves true once the server has exactly this bag (retries a failed sync).
  function flushBag() {
    if (syncTimer) { clearTimeout(syncTimer); syncTimer = null; }
    var p = syncing ? syncing.then(function () { return dirty ? pushBag() : true; }) : (dirty ? pushBag() : Promise.resolve(true));
    return p.then(function (ok) { return ok && !dirty ? true : (dirty ? pushBag() : ok); });
  }
  // On load: send unsent changes, otherwise take the server's bag (it is empty again after an order).
  function pullBag() {
    if (dirty) return pushBag();
    return fetch(SYNC_URL, { credentials: "same-origin" }).then(function (r) { return r.json(); })
      .then(function (j) { if (j && j.success) adopt(j.data); }).catch(function () {});
  }
  // Wait for the last change to reach the server before opening the bag or checkout pages.
  document.addEventListener("click", function (e) {
    var a = e.target.closest('a[href*="/checkout"], a[href*="/cart"]');
    if (!a || (!syncTimer && !syncing) || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); flushBag().then(function () { location.href = a.href; });
  });

  /* ======================= Feedback (toast / button flash) ======================= */
  var toastTimer;
  function toast(msg) {
    var t = $("#toast");
    if (!t) return;
    $("#toast-text").textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove("show"); }, 3500);
  }
  function flash(btn) {
    if (btn.classList.contains("quick")) {
      btn.classList.add("added"); clearTimeout(btn._t);
      btn._t = setTimeout(function () { btn.classList.remove("added"); }, 1200);
      return;
    }
    if (!btn.classList.contains("add") && !btn.classList.contains("lb-add")) return;
    if (!btn._label) btn._label = btn.innerHTML;
    clearTimeout(btn._t);
    btn.classList.add("added"); btn.textContent = "Added ✓";
    btn._t = setTimeout(function () { btn.classList.remove("added"); btn.innerHTML = btn._label; }, 1300);
  }

  /* ======================= Panels ======================= */
  var current = null, lastFocus = null;
  function setExpanded(id, on) { $$('[aria-controls="' + id + '"]').forEach(function (b) { b.setAttribute("aria-expanded", on ? "true" : "false"); }); }
  function openPanel(id) {
    var el = document.getElementById(id);
    if (!el) return;
    if (!current) lastFocus = document.activeElement; else if (current !== el) closePanel(true);
    current = el; el.classList.add("open"); el.setAttribute("aria-hidden", "false"); setExpanded(id, true);
    document.body.style.overflow = "hidden";
    var t = $("#toast"); if (t) t.classList.remove("show");
    // move focus into the dialog itself (not onto the close button, which would show a focus ring)
    var box = $(".sheet, .sv-box", el);
    if (box) { box.setAttribute("tabindex", "-1"); box.focus({ preventScroll: true }); }
  }
  function closePanel(keep) {
    if (current && current.id === "story") stopStory();
    $$(".panel.open").forEach(function (el) { el.classList.remove("open"); el.setAttribute("aria-hidden", "true"); setExpanded(el.id, false); });
    current = null; document.body.style.overflow = "";
    if (!keep && lastFocus) lastFocus.focus();
  }
  function trap(e) {
    if (!current || e.key !== "Tab") return;
    var f = $$('a[href]:not([tabindex="-1"]), button:not([disabled]), input, select, textarea', current).filter(function (x) { return x.offsetParent !== null; });
    if (!f.length) return;
    var a = f[0], z = f[f.length - 1];
    if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
    else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
  }

  /* ======================= Stories (social design) ======================= */
  var HOME = (function () { var d = $("#genz-data"); try { return d ? JSON.parse(d.textContent) : {}; } catch (e) { return {}; } })();
  var sv = { items: [], i: 0, timer: null }, DUR = 4500;
  function openStory(items, label, thumb, key) {
    if (!$("#story")) return;
    sv.items = items; sv.i = 0;
    var all = $("#sv-all"), st = key && (HOME.stories || {})[key];
    if (all) { all.hidden = !(st && st.all); if (st && st.all) { all.href = st.all; all.textContent = "See all " + label; } }
    $("#sv-label").textContent = label; $("#sv-thumb").src = thumb;
    $("#sv-bars").innerHTML = items.map(function () { return "<i><b></b></i>"; }).join("");
    openPanel("story"); showSlide();
    if (key) { var b = $('[data-story="' + key + '"]'); if (b) b.classList.add("seen"); }
  }
  function showSlide() {
    clearTimeout(sv.timer);
    var it = sv.items[sv.i], p = P[it.pid];
    $("#sv-img").src = it.img || img(p); $("#sv-img").alt = p.name;
    $("#sv-name").textContent = p.name;
    $("#sv-price").innerHTML = rs(p.price) + (p.regular > p.price ? "<del>" + rs(p.regular) + "</del>" : "");
    $("#sv-add").setAttribute("data-add", it.pid);
    var lk = $("#sv-link"); if (lk) lk.href = purl(it.pid);
    $$("#sv-bars i").forEach(function (bar, n) {
      bar.className = n < sv.i ? "done" : "";
      if (n === sv.i) { void bar.offsetWidth; bar.className = "run"; bar.style.setProperty("--dur", DUR + "ms"); }
    });
    if (!reduceMotion) sv.timer = setTimeout(function () { stepStory(1); }, DUR);
  }
  function stepStory(d) { var n = Math.max(0, sv.i + d); if (n >= sv.items.length) return closePanel(); sv.i = n; showSlide(); }
  function stopStory() { clearTimeout(sv.timer); }

  /* ======================= Clicks ======================= */
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-open],[data-close],[data-add],[data-add-set],[data-add-many],[data-add-pdp],[data-buy-now],[data-pqty],[data-qty],[data-remove],[data-wish],[data-rail],[data-spot],[data-thumb],[data-filter],[data-tab],[data-story],[data-reel],[data-sv]");
    if (!t) return;
    if (t.hasAttribute("data-open")) return openPanel(t.getAttribute("data-open"));
    if (t.hasAttribute("data-close")) return closePanel();

    if (t.hasAttribute("data-add")) {
      var id = t.getAttribute("data-add");
      addToBag(id, 1); announce(P[id].name + " added to bag."); flash(t);
      if (t.id === "sv-add") { stopStory(); return openPanel("bag"); }
      if ($("#toast")) toast("✓ " + P[id].name + " added");
      return;
    }
    if (t.hasAttribute("data-add-set")) {
      var sids = t.getAttribute("data-add-set").split(",").filter(Boolean), spk = t.getAttribute("data-pack") || "none";
      if (!sids.length) return;
      if (sids.length === 1 && spk === "none") addToBag(sids[0], 1); else addSet(sids, spk);
      announce((spk !== "none" ? "Gift set" : "Look") + " added to bag.");
      return openPanel("bag");
    }
    if (t.hasAttribute("data-add-many")) {
      t.getAttribute("data-add-many").split(",").forEach(function (x) { addToBag(x, 1); });
      announce("Full look added to bag."); return openPanel("bag");
    }
    if (t.hasAttribute("data-add-pdp") || t.hasAttribute("data-buy-now")) {
      var pid = t.getAttribute("data-add-pdp") || t.getAttribute("data-buy-now");
      var q = parseInt(($("#pdp-qty") || {}).value, 10) || 1;
      addToBag(pid, q); announce(P[pid].name + " added to bag.");
      if (t.hasAttribute("data-buy-now")) { flushBag().then(function () { location.href = ROOT + "checkout/"; }); return; }
      return openPanel("bag");
    }
    if (t.hasAttribute("data-pqty")) {
      var inp = $("#pdp-qty"); inp.value = Math.max(1, Math.min(9, (parseInt(inp.value, 10) || 1) + +t.getAttribute("data-pqty"))); return;
    }
    if (t.hasAttribute("data-qty")) { var li = bag.find(function (i) { return i.id === t.getAttribute("data-id"); }); return li && setQty(li.id, li.qty + +t.getAttribute("data-qty")); }
    if (t.hasAttribute("data-remove")) return setQty(t.getAttribute("data-remove"), 0);
    if (t.hasAttribute("data-wish")) return toggleWish(t.getAttribute("data-wish"));
    if (t.hasAttribute("data-rail")) {
      var r = document.getElementById(t.getAttribute("data-rail"));
      if (r) r.scrollBy({ left: +t.getAttribute("data-dir") * r.clientWidth * 0.9, behavior: reduceMotion ? "auto" : "smooth" });
      return;
    }
    if (t.hasAttribute("data-spot")) {
      var sp = t.getAttribute("data-spot");
      $$(".look-item").forEach(function (x) { x.classList.toggle("active", x.getAttribute("data-look") === sp); });
      return;
    }
    if (t.hasAttribute("data-thumb")) {
      var tr = $("#g-track"), k = +t.getAttribute("data-thumb");
      if (tr) tr.scrollTo({ left: k * tr.clientWidth, behavior: reduceMotion ? "auto" : "smooth" });
      return;
    }
    if (t.hasAttribute("data-filter")) { shopState.c = t.getAttribute("data-filter"); shopState.q = ""; return applyShop(true); }
    if (t.hasAttribute("data-tab")) return showTab(t.getAttribute("data-tab"));
    if (t.hasAttribute("data-story")) {
      var st = (HOME.stories || {})[t.getAttribute("data-story")];
      if (st) openStory(st.items.map(function (x) { return { pid: String(x) }; }), st.label, st.thumb, t.getAttribute("data-story"));
      return;
    }
    if (t.hasAttribute("data-reel")) {
      var rp = t.getAttribute("data-pid"), ri = ASSETS + "img/generated/" + t.getAttribute("data-reel") + ".webp";
      return openStory([{ pid: rp, img: ri }, { pid: rp }], "genzjewellery_", ri, null);
    }
    if (t.hasAttribute("data-sv")) return stepStory(+t.getAttribute("data-sv"));
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && current) closePanel();
    if (current && current.id === "story") { if (e.key === "ArrowRight") stepStory(1); if (e.key === "ArrowLeft") stepStory(-1); }
    trap(e);
  });

  /* ======================= Gift UI ======================= */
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

  /* ======================= Live search (instant results while typing) ======================= */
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
    var raw = norm(q).split(" ").filter(Boolean);
    // each typed word may also match its synonym (e.g. "kada" -> bangles)
    var words = raw.map(function (w) { return SYN[w] ? [w, SYN[w]] : [w]; });
    if (!words.length) return { items: [], cats: [] };
    function wscore(r, w) {
      if (r.name.indexOf(w) === 0) return 5;
      if (r.name.indexOf(" " + w) > -1) return 4;
      if (r.name.indexOf(w) > -1) return 2;
      if (r.hay.indexOf(w) > -1) return 1;
      return 0;
    }
    var items = SIDX.map(function (r) {
      var sc = 0, ok = words.every(function (alts) {
        var best = Math.max.apply(null, alts.map(function (w) { return wscore(r, w); }));
        sc += best; return best > 0;
      });
      return ok ? { id: r.id, s: sc } : null;
    }).filter(Boolean).sort(function (a, b) { return b.s - a.s || b.id - a.id; });
    var cats = Object.keys(CAT_NAME).filter(function (k) {
      var n = norm(CAT_NAME[k] + " " + k);
      return words.some(function (alts) { return alts.some(function (w) { return w.length > 1 && n.indexOf(w) > -1; }); });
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
          POPULAR.map(function (w) { return '<a data-sopt class="sp-tag" href="' + ROOT + '?post_type=product&s=' + encodeURIComponent(w) + '">' + esc(w) + '</a>'; }).join("") + '</div></div>';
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
          html += '<a data-sopt class="sp-all" href="' + ROOT + '?post_type=product&s=' + encodeURIComponent(q) + '">See all ' + r.items.length + ' result' + (r.items.length === 1 ? "" : "s") + ' for “' + esc(q) + '” →</a>';
        } else {
          html += '<div class="sp-empty"><b>No pieces found for “' + esc(q) + '”.</b><span>Try “chain”, “earrings” or “bangle”.</span></div>';
        }
      }
      // scrollable results + a "See all" button that stays visible at the bottom
      var allIdx = html.indexOf('<a data-sopt class="sp-all"');
      pop.innerHTML = allIdx > -1 ? '<div class="sp-body">' + html.slice(0, allIdx) + '</div>' + html.slice(allIdx) : '<div class="sp-body">' + html + '</div>';
      pop.hidden = false; input.setAttribute("aria-expanded", "true"); active = -1;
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
      location.href = q ? ROOT + "?post_type=product&s=" + encodeURIComponent(q) : ROOT + "shop/";
    });
    document.addEventListener("click", function (e) { if (!form.contains(e.target)) close(); });
  });

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-seo-more]"); if (!b) return;
    var g = b.parentNode.querySelector("[data-seo-cards]"), open = g.classList.toggle("collapsed");
    b.textContent = open ? "Read more ↓" : "Show less ↑"; b.setAttribute("aria-expanded", open ? "false" : "true");
  });

  /* ======================= Hero slider (dots only, swipe, auto-play) ======================= */
  $$("[data-hero-slider]").forEach(function (box) {
    var track = $(".hs-track", box), slides = $$(".hero-slide", box), dots = $$(".hs-dot", box);
    if (slides.length < 2) return;
    var cur = 0, timer = null, paused = false, DELAY = 5500, raf;
    function mark(i) {
      cur = i;
      dots.forEach(function (d, k) { d.classList.toggle("on", k === i); if (k === i) d.setAttribute("aria-current", "true"); else d.removeAttribute("aria-current"); });
      slides.forEach(function (sl, k) {
        if (k === i) sl.removeAttribute("aria-hidden"); else sl.setAttribute("aria-hidden", "true");
        $$("a", sl).forEach(function (a) { if (k === i) a.removeAttribute("tabindex"); else a.setAttribute("tabindex", "-1"); });
      });
    }
    function go(i) { track.scrollTo({ left: slides[i].offsetLeft, behavior: reduceMotion ? "auto" : "smooth" }); mark(i); }
    function next() { if (!paused && !document.hidden) go((cur + 1) % slides.length); }
    function start() { if (reduceMotion) return; clearInterval(timer); timer = setInterval(next, DELAY); }
    dots.forEach(function (d, k) { d.addEventListener("click", function () { go(k); start(); }); });
    track.addEventListener("scroll", function () {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(function () {
        var i = Math.round(track.scrollLeft / track.clientWidth);
        if (i !== cur && slides[i]) mark(i);
      });
    }, { passive: true });
    box.addEventListener("mouseenter", function () { paused = true; });
    box.addEventListener("mouseleave", function () { paused = false; });
    box.addEventListener("focusin", function () { paused = true; });
    box.addEventListener("focusout", function () { paused = false; });
    track.addEventListener("touchstart", start, { passive: true });
    window.addEventListener("resize", function () { track.scrollTo({ left: slides[cur].offsetLeft, behavior: "auto" }); });
    start();
  });

  /* ======================= Shop page ======================= */
  var shopState = { c: "all", q: "", sort: "featured" };
  var FILTER_TESTS = {
    disc: { d60: function (d) { return d.off >= 60; }, d40: function (d) { return d.off >= 40 && d.off < 60; },
            d20: function (d) { return d.off >= 20 && d.off < 40; }, d10: function (d) { return d.off >= 10 && d.off < 20; } },
    price: { p1: function (d) { return d.price < 1000; }, p2: function (d) { return d.price >= 1000 && d.price < 1250; },
             p3: function (d) { return d.price >= 1250 && d.price < 1500; }, p4: function (d) { return d.price >= 1500; } },
    cat: "filters", who: "filters", tone: "tone"
  };
  // filters last for this browsing session only
  var fsel = (function () { try { return JSON.parse(sessionStorage.getItem("genz_shop_filters")) || null; } catch (e) { return null; } })() ||
    { disc: [], price: [], cat: [], who: [], tone: [] };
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
  function fActiveCount() { return Object.keys(fsel).reduce(function (n, g) { return n + fsel[g].length; }, 0); }
  var LABELS = { all: "All jewellery", "new": "New arrivals", women: "Women", men: "Men", islamic: "Islamic", necklaces: "Necklaces",
    chains: "Chains", bracelets: "Bracelets", bangles: "Bangles", earrings: "Earrings", gemstone: "Gemstone", under999: "Under Rs 999", sale: "Sale" };
  function applyShop(push) {
    var grid = $("#shop-grid"); if (!grid) return;
    var items = $$(".shop-item", grid), c = shopState.c, q = shopState.q.toLowerCase().trim(), shown = 0;
    if (!LABELS[c]) c = shopState.c = "all";
    items.forEach(function (it) {
      var f = " " + it.getAttribute("data-filters") + " ", price = +it.getAttribute("data-price"), off = +it.getAttribute("data-off"), rank = +it.getAttribute("data-rank");
      var ok = c === "all" || (c === "new" ? rank < 8 : c === "under999" ? price < 1000 : c === "sale" ? off > 0 : f.indexOf(" " + c + " ") > -1);
      if (ok && q) ok = q.split(/\s+/).every(function (w) { return it.getAttribute("data-name").indexOf(w) > -1; });
      it._base = ok;
      if (ok) ok = fMatch(itemData(it));
      it.hidden = !ok; if (ok) shown++;
    });
    paintFilters(items, shown);
    var key = { featured: function (x) { return +x.getAttribute("data-rank"); }, "price-asc": function (x) { return +x.getAttribute("data-price"); },
      "price-desc": function (x) { return -x.getAttribute("data-price"); }, off: function (x) { return -x.getAttribute("data-off"); } }[shopState.sort];
    items.sort(function (a, b) { return key(a) - key(b) || (+a.getAttribute("data-rank")) - (+b.getAttribute("data-rank")); }).forEach(function (x) { grid.appendChild(x); });
    $$("[data-filter]").forEach(function (b) { var on = b.getAttribute("data-filter") === c; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); });
    var h1 = $("#shop-title"); h1.textContent = q ? "Search results" : (c === shopState.preset ? h1.getAttribute("data-h1") : LABELS[c]);
    $("#shop-count").textContent = shown;
    var sn = $("#search-note"); sn.hidden = !q; if (q) sn.innerHTML = 'Showing results for “' + esc(shopState.q) + '” · <a href="' + ROOT + 'shop/">Clear search</a>';
    $("#shop-empty").hidden = shown > 0;
    if (q) $$('input[name="q"]').forEach(function (i) { i.value = shopState.q; });
    if (push) {
      try {
        var u = new URL(location.href); u.searchParams.delete("q");
        if (c === "all" || c === shopState.preset) u.searchParams.delete("c"); else u.searchParams.set("c", c);
        history.replaceState(null, "", u.pathname + u.search);
      } catch (err) { /* file:// in some browsers */ }
    }
  }
  var F_LABEL = {};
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
    if (shopState.c !== "all") chips.push('<button class="af-chip" type="button" data-cclear>' + esc(LABELS[shopState.c]) + ' <span aria-hidden="true">×</span></button>');
    Object.keys(fsel).forEach(function (g) { fsel[g].forEach(function (k) {
      chips.push('<button class="af-chip" type="button" data-fopt="' + g + ':' + k + '">' + esc(F_LABEL[g + ":" + k] || k) + ' <span aria-hidden="true">×</span></button>');
    }); });
    af.innerHTML = chips.join("") + (chips.length ? '<button class="af-clear" type="button" data-fclear>Clear all</button>' : "");
    af.hidden = !chips.length;
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-fopt],[data-fclear],[data-cclear]");
    if (!t || !$("#shop-grid")) return;
    if (t.hasAttribute("data-cclear")) { if (shopState.preset && shopState.preset !== "all") { location.href = ROOT + "shop/"; return; } shopState.c = "all"; applyShop(true); return; }
    if (t.hasAttribute("data-fclear")) { Object.keys(fsel).forEach(function (g) { fsel[g] = []; }); shopState.c = shopState.preset || "all"; applyShop(true); try { sessionStorage.setItem("genz_shop_filters", JSON.stringify(fsel)); } catch (err) {} return; }
    else {
      var kv = t.getAttribute("data-fopt").split(":"), list = fsel[kv[0]], i = list.indexOf(kv[1]);
      if (i > -1) list.splice(i, 1); else list.push(kv[1]);
    }
    try { sessionStorage.setItem("genz_shop_filters", JSON.stringify(fsel)); } catch (err) {}
    applyShop(false);
  });

  if ($("#shop-grid")) {
    var sp0 = params(), preset = $("#shop-grid").getAttribute("data-preset") || "all";
    shopState.c = preset !== "all" ? preset : (sp0.get("c") || "all"); shopState.q = sp0.get("q") || "";
    shopState.preset = preset;
    $("#shop-sort").addEventListener("change", function () { shopState.sort = this.value; applyShop(false); });
    applyShop(false);
  }

  /* ======================= Product page ======================= */
  var track = $("#g-track");
  if (track) {
    var gPaint = function () {
      var k = Math.round(track.scrollLeft / Math.max(1, track.clientWidth)), n = track.children.length;
      $$(".thumb").forEach(function (x, j) { x.classList.toggle("on", j === k); });
      $$(".g-dots i").forEach(function (x, j) { x.classList.toggle("on", j === k); });
      var c = $("#g-count"); if (c) c.textContent = (k + 1) + " / " + n;
    };
    track.addEventListener("scroll", function () { clearTimeout(track._t); track._t = setTimeout(gPaint, 60); }, { passive: true });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault(); track.scrollBy({ left: (e.key === "ArrowRight" ? 1 : -1) * track.clientWidth, behavior: "smooth" });
      }
    });
  }
  var buyRow = $(".buy-row"), sticky = $("#sticky-buy");
  if (buyRow && sticky && "IntersectionObserver" in window) {
    new IntersectionObserver(function (en) {
      var show = !en[0].isIntersecting && en[0].boundingClientRect.top < 0;
      sticky.classList.toggle("show", show); sticky.setAttribute("aria-hidden", show ? "false" : "true");
      $("button", sticky).setAttribute("tabindex", show ? "0" : "-1");
    }).observe(buyRow);
  }

  /* ======================= Checkout ======================= */
  var form = $("#co-form");
  if (form) {
    var FIELD = { phone: "billing_phone", email: "billing_email", name: "billing_first_name", city: "billing_city", address: "billing_address_1" };
    var rules = {
      phone: function (v) { return /^(\+92|0092|0)?3\d{2}[ -]?\d{7}$/.test(v.replace(/\s+/g, " ").trim()); },
      email: function (v) { return !v || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); },
      name: function (v) { return v.trim().length >= 3; },
      city: function (v) { return v.trim().length >= 2; },
      address: function (v) { return v.trim().length >= 8; }
    };
    var el = function (f) { return form.elements[FIELD[f]]; };
    function check(field) {
      var x = el(field), ok = rules[field](x.value);
      x.closest(".field").classList.toggle("invalid", !ok);
      x.setAttribute("aria-invalid", ok ? "false" : "true");
      return ok;
    }
    Object.keys(rules).forEach(function (f) {
      el(f).addEventListener("blur", function () { if (this.value) check(f); });
      el(f).addEventListener("input", function () { if (this.closest(".field").classList.contains("invalid")) check(f); });
    });
    var errBox = $("#co-error"), btn = $("#place-order");
    function showError(html) {
      errBox.innerHTML = html; errBox.hidden = false;
      errBox.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var bad = Object.keys(rules).filter(function (f) { return !check(f); });
      if (bad.length) { el(bad[0]).focus(); return; }
      if (!bag.length || btn.disabled) return;
      btn.disabled = true; btn.classList.add("busy"); errBox.hidden = true;
      flushBag().then(function (ok) {
        if (!ok) throw new Error("sync");
        return fetch(ROOT + "?wc-ajax=checkout", { method: "POST", credentials: "same-origin", body: new FormData(form) });
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (j && j.result === "success" && j.redirect) {
          form.dataset.placed = "1";
          try { localStorage.removeItem(BAG); localStorage.removeItem("genz_gift"); localStorage.removeItem("genz_bag_dirty"); } catch (err) {}
          location.href = j.redirect; return;
        }
        if (j && (j.reload || j.refresh)) pullBag();
        showError((j && j.messages) || "Something went wrong. Please try again or WhatsApp us.");
        btn.disabled = false; btn.classList.remove("busy");
      }).catch(function () {
        showError("We couldn't reach the store. Check your internet and try again.");
        btn.disabled = false; btn.classList.remove("busy");
      });
    });
  }

  /* ======================= Thank you / receipt ======================= */
  function setText(sel, v) { var el = $(sel); if (el) el.textContent = v; }
  if ($("#ty") && !$("#ty").hasAttribute("data-server")) {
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
            '</b> · ' + i.items.length + ' pieces</div><span class="rc-qty">× ' + i.qty + '</span><b class="rc-price">' + rs(Li.price * i.qty) + '</b><ul class="rc-sub">' + inner + '</ul></div>';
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
        '<a class="btn btn-dark" href="' + ROOT + 'shop/">Shop jewellery</a></div>';
    }
  }
  document.addEventListener("click", function (e) { if (e.target.closest("[data-print]")) window.print(); });

  /* ======================= Account / track / contact ======================= */
  function showTab(k) {
    $$("[data-tab]").forEach(function (b) { var on = b.getAttribute("data-tab") === k; b.classList.toggle("on", on); b.setAttribute("aria-selected", on ? "true" : "false"); });
    $$(".tab-panel").forEach(function (p) { p.hidden = p.id !== "tab-" + k; });
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-pw-toggle]");
    if (!t) return;
    var inp = document.getElementById(t.getAttribute("data-pw-toggle")), show = inp.type === "password";
    inp.type = show ? "text" : "password"; t.setAttribute("aria-pressed", show); t.setAttribute("aria-label", show ? "Hide password" : "Show password");
  });
  var cfm = $("#contact-form");
  if (cfm) cfm.addEventListener("submit", function (e) {
    e.preventDefault();
    var n = $("#c-name").value.trim(), m = $("#c-msg").value.trim(), ph = $("#c-phone").value.trim();
    if (!n || !m) { (n ? $("#c-msg") : $("#c-name")).focus(); return; }
    var text = "Hi Gen Z! I'm " + n + (ph ? " (" + ph + ")" : "") + ".\n" + m;
    window.open("https://wa.me/" + (cfm.getAttribute("data-wa") || "") + "?text=" + encodeURIComponent(text), "_blank", "noopener");
  });

  /* ======================= Look builder (design B home) ======================= */
  var LB = $("#look-builder"), lbState = { look: "her", sel: {}, pack: "none" };
  function tileImg(id) {
    var w = P[id].worn || [], c = w.filter(function (x) { return /-close[.-]/.test(x); });
    return asset(c[0] || w[0] || P[id].img);
  }
  var LB_ICON = ($(".lb-add svg") || {}).outerHTML || "";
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
            esc(P[o].name) + ', ' + rs(P[o].price) + '"><img src="' + esc(img(P[o])) + '" alt="" width="52" height="52"></button>';
        }).join("") + '</div></div>';
    }).join("");
    var ids = look.slots.map(function (s) { return lbState.sel[s.key]; }).filter(Boolean);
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
    var lg = $("#lb-gift-label"); if (lg) lg.textContent = pk.key === "none" ? "No gift packaging" : pk.label + " · " + (pk.price ? "+ " + rs(pk.price) : "Free");
    $$("[data-look-set]").forEach(function (b) { var on = b.getAttribute("data-look-set") === lbState.look; b.classList.toggle("on", on); b.setAttribute("aria-selected", on); });
  }
  if (LB && HOME.looks) {
    LB.addEventListener("click", function (e) {
      var t = e.target.closest("[data-pick],[data-look-set],[data-lb-pack]");
      if (!t) return;
      if (t.hasAttribute("data-lb-pack")) { lbState.pack = t.getAttribute("data-lb-pack"); renderLook(); return; }
      if (t.hasAttribute("data-look-set")) { lbState.look = t.getAttribute("data-look-set"); renderLook(); return; }
      var kv = t.getAttribute("data-pick").split(":");
      lbState.sel[kv[0]] = +kv[1]; renderLook();
      var again = $('[data-pick="' + kv[0] + ':' + kv[1] + '"]'); if (again) again.focus();
    });
  }

  /* ======================= Home widgets ======================= */
  $$(".rail[id]").forEach(function (r) {
    function paint() {
      var max = r.scrollWidth - r.clientWidth - 4;
      $$('[data-rail="' + r.id + '"]').forEach(function (b) { b.disabled = +b.getAttribute("data-dir") < 0 ? r.scrollLeft <= 4 : r.scrollLeft >= max; });
    }
    r.addEventListener("scroll", paint, { passive: true }); window.addEventListener("resize", paint); paint();
  });
  function rotate(sel, ms) {
    var els = $$(sel); if (els.length < 2 || reduceMotion) return;
    var k = 0; setInterval(function () { els[k].classList.remove("on"); k = (k + 1) % els.length; els[k].classList.add("on"); }, ms);
  }
  rotate(".announce p", 3500); rotate(".rotator span", 2200);
  var rev = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (en) { en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else rev.forEach(function (el) { el.classList.add("in"); });

  renderAll();
  pullBag();
})();
