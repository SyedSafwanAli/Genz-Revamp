/* Gen Z Jewellery — homepage prototype interactions.
   Menu, search toggle and a demo bag (saved in localStorage).
   In WordPress the bag will be replaced by WooCommerce's cart. */
(function () {
  "use strict";

  var KEY = "genz_bag";
  var bag = load();

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; }
  }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(bag)); } catch (e) {}
  }
  function rs(n) { return "Rs " + n.toLocaleString("en-PK"); }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ---------- Panels (menu + bag) ---------- */
  var lastFocus = null;
  var current = null;

  function setExpanded(id, state) {
    document.querySelectorAll('[aria-controls="' + id + '"]').forEach(function (b) {
      b.setAttribute("aria-expanded", state ? "true" : "false");
    });
  }
  function open(id) {
    var el = document.getElementById(id);
    if (!el) return;
    if (current && current !== el) closeAll(true);
    if (!current) lastFocus = document.activeElement;
    current = el;
    el.classList.add("open");
    el.setAttribute("aria-hidden", "false");
    setExpanded(id, true);
    document.body.style.overflow = "hidden";
    var btn = el.querySelector("[data-close].icon-btn");
    if (btn) btn.focus();
  }
  function closeAll(keepFocus) {
    document.querySelectorAll(".menu.open, .drawer.open").forEach(function (el) {
      el.classList.remove("open");
      el.setAttribute("aria-hidden", "true");
      setExpanded(el.id, false);
    });
    current = null;
    document.body.style.overflow = "";
    if (!keepFocus && lastFocus) lastFocus.focus();
  }

  /* Keep Tab inside the open panel */
  function trap(e) {
    if (!current || e.key !== "Tab") return;
    var f = current.querySelectorAll('a[href], button:not([disabled]), input, [tabindex]:not([tabindex="-1"])');
    if (!f.length) return;
    var first = f[0], last = f[f.length - 1];
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }

  function announce(msg) {
    var s = document.getElementById("bag-status");
    if (s) s.textContent = msg;
  }

  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-open],[data-close],[data-toggle],.add,[data-qty],[data-remove]");
    if (!t) return;

    if (t.hasAttribute("data-open")) { open(t.getAttribute("data-open")); return; }
    if (t.hasAttribute("data-close")) { closeAll(); return; }
    if (t.hasAttribute("data-toggle")) {
      var id = t.getAttribute("data-toggle");
      var s = document.getElementById(id);
      var on = s.classList.toggle("open");
      setExpanded(id, on);
      if (on) s.querySelector("input").focus();
      return;
    }
    if (t.classList.contains("add")) { add(t); return; }
    if (t.hasAttribute("data-qty")) { qty(t.getAttribute("data-id"), +t.getAttribute("data-qty")); return; }
    if (t.hasAttribute("data-remove")) { qty(t.getAttribute("data-remove"), -Infinity); }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeAll();
    trap(e);
  });

  /* ---------- Bag ---------- */
  function add(btn) {
    var id = btn.getAttribute("data-id");
    var item = bag.find(function (i) { return i.id === id; });
    if (item) item.qty += 1;
    else bag.push({
      id: id,
      name: btn.getAttribute("data-name"),
      price: +btn.getAttribute("data-price"),
      img: btn.getAttribute("data-img"),
      qty: 1
    });
    save(); render();
    announce(btn.getAttribute("data-name") + " added to bag.");
    btn.classList.add("added");
    btn.textContent = "Added ✓";
    setTimeout(function () { btn.classList.remove("added"); btn.textContent = "Add to bag"; }, 1400);
    open("drawer");
  }

  function qty(id, delta) {
    var item = bag.find(function (i) { return i.id === id; });
    if (!item) return;
    item.qty += delta;
    var removed = !(item.qty > 0);
    if (removed) bag = bag.filter(function (i) { return i.id !== id; });
    save(); render();
    announce(removed ? item.name + " removed from bag." : item.name + ", quantity " + item.qty + ".");
  }

  function render() {
    var count = bag.reduce(function (n, i) { return n + i.qty; }, 0);
    var total = bag.reduce(function (n, i) { return n + i.qty * i.price; }, 0);

    document.querySelectorAll(".cart-count").forEach(function (el) {
      el.textContent = count;
      el.setAttribute("data-count", count);
    });

    var list = document.getElementById("drawer-items");
    if (!list) return;
    if (!bag.length) {
      list.innerHTML = '<p class="drawer-empty">Your bag is empty.</p>';
    } else {
      list.innerHTML = bag.map(function (i) {
        return '<div class="line-item">' +
          '<img src="' + esc(i.img) + '" alt="" width="72" height="86">' +
          '<div><h4>' + esc(i.name) + '</h4>' +
          '<div class="qty">' +
            '<button type="button" data-qty="-1" data-id="' + esc(i.id) + '" aria-label="Decrease quantity">−</button>' +
            '<span>' + i.qty + '</span>' +
            '<button type="button" data-qty="1" data-id="' + esc(i.id) + '" aria-label="Increase quantity">+</button>' +
          '</div></div>' +
          '<div class="line-price">' + rs(i.price * i.qty) +
            '<button type="button" class="line-remove" data-remove="' + esc(i.id) + '">Remove</button></div>' +
        '</div>';
      }).join("");
    }
    document.getElementById("subtotal").textContent = rs(total);
  }

  render();
})();
