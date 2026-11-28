"""One-off patch: labelled header buttons, search bar and bottom nav for homepage v2 (run from frontend/)."""

j = 'assets/js/main.js'
t = open(j, encoding='utf-8').read()
rep = [
    ('$$(".cart-count").forEach(function (el) { el.textContent = count; el.setAttribute("data-count", count); });',
     '$$(".cart-count:not(.wish-count)").forEach(function (el) { el.textContent = count; el.setAttribute("data-count", count); });'),
    ('    var c = $(".cart-count");\n    c.classList.remove("bump"); void c.offsetWidth; c.classList.add("bump");',
     '    $$(".cart-count:not(.wish-count)").forEach(function (c) { c.classList.remove("bump"); void c.offsetWidth; c.classList.add("bump"); });'),
    ('      b.setAttribute("aria-pressed", on ? "true" : "false");\n    });\n  }',
     '      b.setAttribute("aria-pressed", on ? "true" : "false");\n    });\n    $$(".wish-count").forEach(function (c) { c.textContent = wish.length; c.setAttribute("data-count", wish.length); });\n  }'),
]
for a, b in rep:
    assert a in t, a
    t = t.replace(a, b)
open(j, 'w', encoding='utf-8', newline='\n').write(t)

c = 'assets/css/style.css'
s = open(c, encoding='utf-8').read()
block = '''/* ---------- Labelled header buttons, search bar, bottom nav ---------- */
.hbtn { display: inline-flex; flex-direction: column; align-items: center; gap: 2px; min-width: 46px; padding: 4px 6px; border-radius: 12px; font-size: 11px; font-weight: 600; transition: background .2s; }
.hbtn svg { width: 23px; height: 23px; }
.hbtn:hover { background: var(--pink); }
.count-wrap { position: relative; display: inline-flex; }
.count-wrap .cart-count { top: -7px; right: -11px; border: 2px solid var(--bg); box-sizing: content-box; }
.search-bar { position: relative; display: block; }
.search-bar svg { position: absolute; left: 14px; top: 50%; width: 19px; height: 19px; transform: translateY(-50%); pointer-events: none; color: var(--ink-2); }
.search-bar input { width: 100%; height: 44px; border: 1.5px solid var(--line); border-radius: 999px; background: #fff; padding: 0 16px 0 42px; font: inherit; font-size: 14px; }
.search-bar input:focus { outline: none; border-color: var(--ink); }
.search-bar.mob { padding-bottom: 10px; }
.sb-inner { position: relative; display: block; }
.desk-only, .desk-flex { display: none; }
body { padding-bottom: 64px; }
.bottom-nav {
  position: fixed; left: 0; right: 0; bottom: 0; z-index: 45; height: 64px; background: #fff;
  border-top: 1px solid var(--line); display: grid; grid-template-columns: repeat(5, 1fr); padding-bottom: env(safe-area-inset-bottom);
}
.bottom-nav a, .bottom-nav button { position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 3px; font-size: 11px; font-weight: 600; color: var(--ink-2); }
.bottom-nav svg { width: 23px; height: 23px; }
.bottom-nav .current { color: var(--hot); }
.bottom-nav .current::before { content: ""; position: absolute; top: 0; width: 28px; height: 3px; border-radius: 0 0 3px 3px; background: var(--hot); }
.bag-pill { bottom: 76px; }
.wa { bottom: 136px; }

@media (min-width: 700px) {'''
assert '@media (min-width: 700px) {' in s
s = s.replace('@media (min-width: 700px) {', block, 1)
desk = '''  .hide-mobile { display: grid; }
  body { padding-bottom: 0; }
  .bottom-nav { display: none; }
  .bag-pill { bottom: 14px; }
  .wa { bottom: 76px; }
  .search-bar.mob { display: none; }
  .desk-only { display: block; }
  .desk-flex { display: inline-flex; }
  .header-right { gap: 6px; }
  .header-right .search-bar { width: 220px; }
  .hbtn { flex-direction: row; gap: 7px; font-size: 13.5px; padding: 8px 12px; border-radius: 999px; }'''
assert '  .hide-mobile { display: grid; }' in s
s = s.replace('  .hide-mobile { display: grid; }', desk, 1)
open(c, 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
