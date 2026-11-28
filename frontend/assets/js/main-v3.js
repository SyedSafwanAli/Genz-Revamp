/* Gen Z Jewellery — homepage v3 interactions.
   Menu, bag (demo, localStorage), wishlist, product rails, shop-the-look,
   announcement rotator, add-to-bag toast, scroll reveal.
   In WordPress the bag will be replaced by WooCommerce's cart. */
(function () {
  "use strict";

  var DATA = JSON.parse(document.getElementById("genz-data").textContent);
  var P = DATA.products;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(s, el) { return (el || document).querySelector(s); }
  function $$(s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); }
  function rs(n) { return "Rs " + n.toLocaleString("en-PK"); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function load(key, fb) { try { return JSON.parse(localStorage.getItem(key)) || fb; } catch (e) { return fb; } }
  function save(key, v) { try { localStorage.setItem(key, JSON.stringify(v)); } catch (e) {} }

  /* ================= Panels ================= */
  var current = null, lastFocus = null;
  function setExpanded(id, on) {
    $$('[aria-controls="' + id + '"]').forEach(function (b) { b.setAttribute("aria-expanded", on ? "true" : "false"); });
  }
  function openPanel(id) {
    var el = document.getElementById(id);
    if (!el) return;
    if (!current) lastFocus = document.activeElement;
    else if (current !== el) closePanel(true);
    current = el;
    el.classList.add("open");
    el.setAttribute("aria-hidden", "false");
    setExpanded(id, true);
    document.body.style.overflow = "hidden";
    hideToast();
    var c = $(".close", el);
    if (c) c.focus();
  }
  function closePanel(keepFocus) {
    $$(".panel.open").forEach(function (el) {
      el.classList.remove("open");
      el.setAttribute("aria-hidden", "true");
      setExpanded(el.id, false);
    });
    current = null;
    document.body.style.overflow = "";
    if (!keepFocus && lastFocus) lastFocus.focus();
  }
  function trap(e) {
    if (!current || e.key !== "Tab") return;
    var f = $$("a[href], button:not([disabled]), input", current).filter(function (x) { return x.offsetParent !== null; });
    if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }

  /* ================= Toast ================= */
  var toastTimer;
  function showToast(msg) {
    var t = $("#toast");
    $("#toast-text").textContent = msg;
    t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(hideToast, 3500);
  }
  function hideToast() { var t = $("#toast"); if (t) t.classList.remove("show"); }

  /* ================= Bag ================= */
  var BAG = "genz_bag";
  var bag = load(BAG, []);
  function announce(msg) { $("#bag-status").textContent = msg; }

  function addToBag(id) {
    id = String(id);
    var p = P[id];
    if (!p) return;
    var item = bag.find(function (i) { return i.id === id; });
    if (item) item.qty += 1;
    else bag.push({ id: id, name: p.name, price: p.price, img: p.img, qty: 1 });
    save(BAG, bag);
    render();
    $$(".count:not(.wish-count)").forEach(function (c) { c.classList.remove("bump"); void c.offsetWidth; c.classList.add("bump"); });
  }

  function changeQty(id, delta) {
    var item = bag.find(function (i) { return i.id === id; });
    if (!item) return;
    item.qty += delta;
    var removed = !(item.qty > 0);
    if (removed) bag = bag.filter(function (i) { return i.id !== id; });
    save(BAG, bag);
    render();
    announce(removed ? item.name + " removed from bag." : item.name + ", quantity " + item.qty + ".");
  }

  function render() {
    var count = bag.reduce(function (n, i) { return n + i.qty; }, 0);
    var total = bag.reduce(function (n, i) { return n + i.qty * i.price; }, 0);
    $$(".count:not(.wish-count)").forEach(function (el) { el.textContent = count; el.setAttribute("data-count", count); });
    $("#bag-items").innerHTML = bag.length ? bag.map(function (i) {
      return '<div class="line-item"><img src="' + esc(i.img) + '" alt="" width="72" height="80">' +
        '<div><h4>' + esc(i.name) + '</h4><div class="qty">' +
          '<button type="button" data-qty="-1" data-id="' + esc(i.id) + '" aria-label="Decrease quantity">−</button>' +
          '<span>' + i.qty + '</span>' +
          '<button type="button" data-qty="1" data-id="' + esc(i.id) + '" aria-label="Increase quantity">+</button>' +
        '</div></div><div class="line-price">' + rs(i.price * i.qty) +
        '<button type="button" class="line-remove" data-remove="' + esc(i.id) + '">Remove</button></div></div>';
    }).join("") : '<p class="bag-empty">Your bag is empty.</p>';
    $("#subtotal").textContent = rs(total);
  }

  /* ================= Wishlist ================= */
  var WISH = "genz_wish";
  var wish = load(WISH, []);
  function paintWish() {
    $$("[data-wish]").forEach(function (b) {
      var on = wish.indexOf(b.getAttribute("data-wish")) > -1;
      b.classList.toggle("on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    $$(".wish-count").forEach(function (c) { c.textContent = wish.length; c.setAttribute("data-count", wish.length); });
  }

  /* ================= Rails ================= */
  function scrollRail(id, dir) {
    var r = document.getElementById(id);
    if (r) r.scrollBy({ left: dir * r.clientWidth * 0.9, behavior: reduceMotion ? "auto" : "smooth" });
  }
  function paintCtrls(r) {
    var max = r.scrollWidth - r.clientWidth - 4;
    $$('[data-rail="' + r.id + '"]').forEach(function (b) {
      var d = +b.getAttribute("data-dir");
      b.disabled = d < 0 ? r.scrollLeft <= 4 : r.scrollLeft >= max;
    });
  }
  $$(".rail[id]").forEach(function (r) {
    r.addEventListener("scroll", function () { paintCtrls(r); }, { passive: true });
    paintCtrls(r);
  });
  window.addEventListener("resize", function () { $$(".rail[id]").forEach(paintCtrls); });

  /* ================= Clicks ================= */
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-open],[data-close],[data-add],[data-add-look],[data-qty],[data-remove],[data-wish],[data-rail],[data-spot]");
    if (!t) return;
    if (t.hasAttribute("data-open")) return openPanel(t.getAttribute("data-open"));
    if (t.hasAttribute("data-close")) return closePanel();
    if (t.hasAttribute("data-add")) {
      var id = t.getAttribute("data-add");
      addToBag(id);
      announce(P[id].name + " added to bag.");
      showToast("✓ " + P[id].name + " added");
      if (!t._label) t._label = t.innerHTML;
      clearTimeout(t._timer);
      t.classList.add("added");
      t.textContent = "Added ✓";
      t._timer = setTimeout(function () { t.classList.remove("added"); t.innerHTML = t._label; }, 1300);
      return;
    }
    if (t.hasAttribute("data-add-look")) {
      DATA.look.forEach(addToBag);
      announce("Full look added to bag.");
      return openPanel("bag");
    }
    if (t.hasAttribute("data-qty")) return changeQty(t.getAttribute("data-id"), +t.getAttribute("data-qty"));
    if (t.hasAttribute("data-remove")) return changeQty(t.getAttribute("data-remove"), -Infinity);
    if (t.hasAttribute("data-wish")) {
      var w = t.getAttribute("data-wish"), i = wish.indexOf(w);
      if (i > -1) wish.splice(i, 1); else wish.push(w);
      save(WISH, wish);
      return paintWish();
    }
    if (t.hasAttribute("data-rail")) return scrollRail(t.getAttribute("data-rail"), +t.getAttribute("data-dir"));
    if (t.hasAttribute("data-spot")) {
      var pid = t.getAttribute("data-spot");
      $$(".look-item").forEach(function (li) { li.classList.toggle("active", li.getAttribute("data-look") === pid); });
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && current) closePanel();
    trap(e);
  });

  /* ================= Announcement rotator ================= */
  var msgs = $$(".announce p");
  if (msgs.length > 1 && !reduceMotion) {
    var m = 0;
    setInterval(function () {
      msgs[m].classList.remove("on");
      m = (m + 1) % msgs.length;
      msgs[m].classList.add("on");
    }, 3500);
  }

  /* ================= Reveal ================= */
  var rev = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else rev.forEach(function (el) { el.classList.add("in"); });

  render();
  paintWish();
})();
