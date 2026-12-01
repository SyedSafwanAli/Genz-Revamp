"""One-off: multi-image product gallery (swipe slider + thumbs) with on-model photos (run from repo root)."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:70])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

C = "tools/genz/common.py"
sub(C, '''        img2 = f"img/products/p{pid}-2.webp"''', '''        img2 = f"img/products/p{pid}-2.webp"
        worn = [w for w in (f"img/worn/p{pid}-model.webp", f"img/worn/p{pid}-close.webp")
                if os.path.exists(os.path.join(FRONTEND, "assets", w))]''')
sub(C, '''            "life": LIFESTYLE.get(pid),''', '''            "life": LIFESTYLE.get(pid),
            "worn": worn,''')

P = "tools/genz/pages.py"
sub(P, '''    gallery = [(ctx.img(p["img"]), p["name"])]
    if p["img2"]:
        gallery.append((ctx.img(p["img2"]), p["name"] + " — second view"))
    if p["life"]:
        gallery.append((ctx.img(p["life"]), p["name"] + " worn"))''', '''    gallery = [(ctx.img(p["img"]), p["name"])]
    labels = {"model": " worn by a model", "close": " worn, close-up"}
    for w in p["worn"]:
        gallery.append((ctx.img(w), p["name"] + labels["model" if w.endswith("-model.webp") else "close"]))
    if p["img2"]:
        gallery.append((ctx.img(p["img2"]), p["name"] + " — second view"))
    if p["life"] and getattr(T, "use_lifestyle", True):
        gallery.append((ctx.img(p["life"]), p["name"] + " worn"))''')
sub(P, '''    thumbs = "".join(
        f'<button class="thumb{" on" if i == 0 else ""}" type="button" data-thumb="{src}" aria-label="Show image {i + 1}"><img src="{src}" alt="" width="80" height="96" loading="lazy"></button>'
        for i, (src, _) in enumerate(gallery)) if len(gallery) > 1 else ""''', '''    thumbs = "".join(
        f'<button class="thumb{" on" if i == 0 else ""}" type="button" data-thumb="{i}" aria-label="Show image {i + 1} of {len(gallery)}"><img src="{src}" alt="" width="80" height="100" loading="lazy"></button>'
        for i, (src, _) in enumerate(gallery)) if len(gallery) > 1 else ""
    slides = "".join(
        f'<div class="g-slide"><img src="{src}" alt="{e(alt)}" width="800" height="1000"{" fetchpriority=" + chr(34) + "high" + chr(34) if i == 0 else " loading=" + chr(34) + "lazy" + chr(34)}></div>'
        for i, (src, alt) in enumerate(gallery))
    dots = "".join(f'<i{" class=" + chr(34) + "on" + chr(34) if i == 0 else ""}></i>' for i in range(len(gallery))) if len(gallery) > 1 else ""''')
sub(P, '''        <div class="gallery-main">
          <img id="gallery-main" src="{main_img[0]}" alt="{e(main_img[1])}" width="800" height="960" fetchpriority="high">''',
'''        <div class="gallery-main">
          <div class="g-track" id="g-track" tabindex="0" aria-label="Product images, swipe for more">{slides}</div>
          {f'<div class="g-dots" aria-hidden="true">{dots}</div>' if dots else ""}
          {f'<span class="g-count" id="g-count">1 / {len(gallery)}</span>' if dots else ""}''')
sub(P, '''    main_img = gallery[0]\n''', "")
sub(P, '''    <img src="{ctx.img("img/generated/look.webp")}" alt="Model wearing Gen Z jewellery" width="800" height="1000">''',
       '''    <img src="{ctx.img(getattr(T, "about_img", "img/generated/look.webp"))}" alt="Model wearing Gen Z jewellery" width="800" height="1000">''')

B = "tools/genz/theme_bold.py"
sub(B, '''btn = {"primary": "btn btn-dark", "secondary": "btn btn-outline", "accent": "btn btn-accent"}''',
       '''btn = {"primary": "btn btn-dark", "secondary": "btn btn-outline", "accent": "btn btn-accent"}
use_lifestyle = False                       # pastel lifestyle shots belong to design A
about_img = "img/generated/col-women.webp"''')
sub(B, '''    img2 = f'<img class="img-2" src="{ctx.img(p["img2"])}" alt="" width="500" height="600" loading="lazy" decoding="async">' if p["img2"] else ""''',
       '''    hover = next((w for w in p["worn"] if w.endswith("-model.webp")), p["img2"])
    img2 = f'<img class="img-2" src="{ctx.img(hover)}" alt="" width="500" height="600" loading="lazy" decoding="async">' if hover else ""''')

J = "frontend/assets/js/app.js"
sub(J, '''    if (t.hasAttribute("data-thumb")) {
      var m = $("#gallery-main"); m.src = t.getAttribute("data-thumb");
      $$(".thumb").forEach(function (x) { x.classList.toggle("on", x === t); }); return;
    }''', '''    if (t.hasAttribute("data-thumb")) {
      var tr = $("#g-track"), k = +t.getAttribute("data-thumb");
      if (tr) tr.scrollTo({ left: k * tr.clientWidth, behavior: reduceMotion ? "auto" : "smooth" });
      return;
    }''')
sub(J, '''  /* ======================= Product page ======================= */''', '''  /* ======================= Product page ======================= */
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
  }''')

S = "frontend/assets/css/pages.css"
sub(S, '''.gallery-main img { width: 100%; aspect-ratio: 5 / 6; object-fit: cover; }''',
'''.g-track { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; scroll-behavior: smooth; }
.g-track::-webkit-scrollbar { display: none; }
.g-track:focus-visible { outline: 2.5px solid var(--pg-accent); outline-offset: -3px; }
.g-slide { flex: 0 0 100%; scroll-snap-align: start; }
.g-slide img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block; }
.g-dots { position: absolute; left: 0; right: 0; bottom: 12px; display: flex; justify-content: center; gap: 6px; pointer-events: none; }
.g-dots i { width: 7px; height: 7px; border-radius: 50%; background: rgba(255,255,255,.55); box-shadow: 0 0 0 1px rgba(0,0,0,.15); transition: width .2s, background .2s; }
.g-dots i.on { width: 20px; border-radius: 4px; background: #fff; }
.g-count { position: absolute; right: 12px; bottom: 10px; font-size: 12px; font-weight: 600; color: #fff; background: rgba(0,0,0,.45); padding: 3px 9px; border-radius: 999px; }''')
sub(S, '''.thumb img { width: 100%; aspect-ratio: 5 / 6; object-fit: cover; }''', '''.thumb img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; }''')
sub(S, '''  .pdp { grid-template-columns: 1.1fr 1fr; gap: 48px; align-items: start; }''', '''  .pdp { grid-template-columns: 1.1fr 1fr; gap: 48px; align-items: start; }
  .g-dots { display: none; }''')
print("patched")
