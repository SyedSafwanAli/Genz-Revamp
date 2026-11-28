/* Gen Z Jewellery — homepage v2 interactions.
   Menu, search, bag (demo, localStorage), stories viewer, wishlist,
   shop-the-look, rotating headline, scroll reveal.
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
  function store(key, fallback) {
    try { return JSON.parse(localStorage.getItem(key)) || fallback; } catch (e) { return fallback; }
  }
  function persist(key, val) { try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {} }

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
    var c = $("[data-close].icon-btn", el);
    if (c) c.focus();
  }
  function closePanel(keepFocus) {
    if (current && current.id === "story") stopStory();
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
    var f = $$('a[href]:not([tabindex="-1"]), button:not([disabled]), input', current)
      .filter(function (x) { return x.offsetParent !== null; });
    if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }

  /* ================= Bag ================= */
  var BAG_KEY = "genz_bag";
  var bag = store(BAG_KEY, []);

  function announce(msg) { var s = $("#bag-status"); if (s) s.textContent = msg; }

  function addToBag(id, opts) {
    id = String(id);
    var p = P[id];
    if (!p) return;
    var item = bag.find(function (i) { return i.id === id; });
    if (item) item.qty += 1;
    else bag.push({ id: id, name: p.name, price: p.price, img: p.img, qty: 1 });
    persist(BAG_KEY, bag);
    render();
    announce(p.name + " added to bag.");
    $$(".cart-count:not(.wish-count)").forEach(function (c) { c.classList.remove("bump"); void c.offsetWidth; c.classList.add("bump"); });
    if (!opts || !opts.silent) openPanel("bag");
  }

  function changeQty(id, delta) {
    var item = bag.find(function (i) { return i.id === id; });
    if (!item) return;
    item.qty += delta;
    var removed = !(item.qty > 0);
    if (removed) bag = bag.filter(function (i) { return i.id !== id; });
    persist(BAG_KEY, bag);
    render();
    announce(removed ? item.name + " removed from bag." : item.name + ", quantity " + item.qty + ".");
  }

  function render() {
    var count = bag.reduce(function (n, i) { return n + i.qty; }, 0);
    var total = bag.reduce(function (n, i) { return n + i.qty * i.price; }, 0);
    $$(".cart-count:not(.wish-count)").forEach(function (el) { el.textContent = count; el.setAttribute("data-count", count); });

    var list = $("#bag-items");
    list.innerHTML = bag.length ? bag.map(function (i) {
      return '<div class="line-item">' +
        '<img src="' + esc(i.img) + '" alt="" width="70" height="84">' +
        '<div><h4>' + esc(i.name) + '</h4><div class="qty">' +
          '<button type="button" data-qty="-1" data-id="' + esc(i.id) + '" aria-label="Decrease quantity">−</button>' +
          '<span>' + i.qty + '</span>' +
          '<button type="button" data-qty="1" data-id="' + esc(i.id) + '" aria-label="Increase quantity">+</button>' +
        '</div></div>' +
        '<div class="line-price">' + rs(i.price * i.qty) +
          '<button type="button" class="line-remove" data-remove="' + esc(i.id) + '">Remove</button></div></div>';
    }).join("") : '<div class="bag-empty"><b>🛍️</b>Your bag is empty.<br>Go find something cute.</div>';
    $("#subtotal").textContent = rs(total);

    var pill = $("#bag-pill");
    $("#pill-text").textContent = count + (count === 1 ? " item · " : " items · ") + rs(total);
    pill.classList.toggle("show", count > 0);
    pill.setAttribute("aria-hidden", count > 0 ? "false" : "true");
    $("a", pill).setAttribute("tabindex", count > 0 ? "0" : "-1");
  }

  function flashAdded(btn) {
    if (!btn.classList.contains("quick")) return;
    btn.classList.add("added");
    setTimeout(function () { btn.classList.remove("added"); }, 1200);
  }

  /* ================= Wishlist ================= */
  var WISH_KEY = "genz_wish";
  var wish = store(WISH_KEY, []);
  function paintWish() {
    $$("[data-wish]").forEach(function (b) {
      var on = wish.indexOf(b.getAttribute("data-wish")) > -1;
      b.classList.toggle("on", on);
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
    $$(".wish-count").forEach(function (c) { c.textContent = wish.length; c.setAttribute("data-count", wish.length); });
  }
  function toggleWish(id) {
    var i = wish.indexOf(id);
    if (i > -1) wish.splice(i, 1); else wish.push(id);
    persist(WISH_KEY, wish);
    paintWish();
  }

  /* ================= Stories ================= */
  var sv = { items: [], i: 0, timer: null, key: null };
  var DUR = 4500;

  function openStory(items, label, thumb, key) {
    sv.items = items; sv.i = 0; sv.key = key;
    $("#sv-label").textContent = label;
    $("#sv-thumb").src = thumb;
    $("#sv-bars").innerHTML = items.map(function () { return "<i><b></b></i>"; }).join("");
    openPanel("story");
    showSlide();
    if (key) {
      var b = $('[data-story="' + key + '"]');
      if (b) b.classList.add("seen");
    }
  }
  function showSlide() {
    clearTimeout(sv.timer);
    var it = sv.items[sv.i];
    var p = P[it.pid];
    $("#sv-img").src = it.img || p.img;
    $("#sv-img").alt = p.name;
    $("#sv-name").textContent = p.name;
    $("#sv-price").innerHTML = rs(p.price) + (p.regular > p.price ? "<del>" + rs(p.regular) + "</del>" : "");
    $("#sv-add").setAttribute("data-add", it.pid);
    $$("#sv-bars i").forEach(function (bar, n) {
      bar.className = n < sv.i ? "done" : "";
      if (n === sv.i) { void bar.offsetWidth; bar.className = "run"; bar.style.setProperty("--dur", DUR + "ms"); }
    });
    if (!reduceMotion) sv.timer = setTimeout(function () { stepStory(1); }, DUR);
  }
  function stepStory(d) {
    var n = sv.i + d;
    if (n < 0) n = 0;
    if (n >= sv.items.length) { closePanel(); return; }
    sv.i = n; showSlide();
  }
  function stopStory() { clearTimeout(sv.timer); }

  /* ================= Shop the look ================= */
  function highlightLook(pid) {
    $$(".look-item").forEach(function (li) { li.classList.toggle("active", li.getAttribute("data-look") === pid); });
  }

  /* ================= Clicks ================= */
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-open],[data-close],[data-toggle],[data-add],[data-add-look],[data-qty],[data-remove],[data-wish],[data-story],[data-reel],[data-sv],[data-spot]");
    if (!t) return;

    if (t.hasAttribute("data-open")) return openPanel(t.getAttribute("data-open"));
    if (t.hasAttribute("data-close")) return closePanel();
    if (t.hasAttribute("data-toggle")) {
      var id = t.getAttribute("data-toggle"), s = document.getElementById(id);
      var on = s.classList.toggle("open");
      setExpanded(id, on);
      if (on) $("input", s).focus();
      return;
    }
    if (t.hasAttribute("data-add")) {
      var fromStory = t.id === "sv-add";
      addToBag(t.getAttribute("data-add"), { silent: !fromStory && t.classList.contains("quick") });
      flashAdded(t);
      if (fromStory) { stopStory(); }
      return;
    }
    if (t.hasAttribute("data-add-look")) {
      DATA.look.forEach(function (pid) { addToBag(pid, { silent: true }); });
      announce("Full look added to bag.");
      openPanel("bag");
      return;
    }
    if (t.hasAttribute("data-qty")) return changeQty(t.getAttribute("data-id"), +t.getAttribute("data-qty"));
    if (t.hasAttribute("data-remove")) return changeQty(t.getAttribute("data-remove"), -Infinity);
    if (t.hasAttribute("data-wish")) return toggleWish(t.getAttribute("data-wish"));
    if (t.hasAttribute("data-story")) {
      var st = DATA.stories[t.getAttribute("data-story")];
      return openStory(st.items.map(function (pid) { return { pid: pid }; }), st.label, st.thumb, t.getAttribute("data-story"));
    }
    if (t.hasAttribute("data-reel")) {
      var pid = t.getAttribute("data-pid");
      var img = "assets/img/generated/" + t.getAttribute("data-reel") + ".webp";
      return openStory([{ pid: pid, img: img }, { pid: pid }], "genzjewellery_", img, null);
    }
    if (t.hasAttribute("data-sv")) return stepStory(+t.getAttribute("data-sv"));
    if (t.hasAttribute("data-spot")) return highlightLook(t.getAttribute("data-spot"));
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (current) closePanel();
      else {
        var s = $(".search.open");
        if (s) { s.classList.remove("open"); setExpanded(s.id, false); $('[aria-controls="search"]').focus(); }
      }
    }
    if (current && current.id === "story") {
      if (e.key === "ArrowRight") stepStory(1);
      if (e.key === "ArrowLeft") stepStory(-1);
    }
    trap(e);
  });

  /* ================= Rotating headline ================= */
  var words = $$(".rotator span");
  if (words.length > 1 && !reduceMotion) {
    var w = 0;
    setInterval(function () {
      words[w].classList.remove("on");
      w = (w + 1) % words.length;
      words[w].classList.add("on");
    }, 2200);
  }

  /* ================= Reveal on scroll ================= */
  var rev = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else {
    rev.forEach(function (el) { el.classList.add("in"); });
  }

  render();
  paintWish();
})();
