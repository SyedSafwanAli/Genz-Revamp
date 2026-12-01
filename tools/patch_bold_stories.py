"""One-off: design B category circles open Instagram-style stories (run from repo root)."""
import json

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:70])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

T = "tools/genz/theme_bold.py"

# 1) circles -> story buttons + story data
sub(T, '''    circ = "".join(f'<a class="circle{c}" href="{R}{h}"><span class="circle-img"><img src="{A}{img}" alt="" width="74" height="74" decoding="async"></span>{n}</a>' for n, h, img, c in circles)''',
'''    by_off = sorted(PRODUCTS, key=lambda i: (-PRODUCTS[i]["off"], -i))
    story_items = {"new": NEW[:6], "women": [247, 240, 244, 242, 250, 248], "men": [232, 230, 233, 231, 228],
                   "islamic": ISLAMIC, "earrings": [244, 245], "bracelets": [233, 231, 229, 250, 247, 246],
                   "necklaces": [243, 240, 242, 241, 232, 230], "sale": by_off[:6]}
    stories = {}
    circ = ""
    for n, h, img, c in circles:
        key = h.split("c=")[1]
        stories[key] = {"label": n, "thumb": A + img, "items": story_items[key], "all": R + h}
        circ += (f'<button class="circle{c}" type="button" data-story="{key}" aria-label="View {e(n)} story">'
                 f'<span class="circle-img"><img src="{A}{img}" alt="" width="74" height="74" decoding="async"></span>{n}</button>')
    story_json = json.dumps({"stories": stories}, ensure_ascii=False).replace("</", "<\\\\/")''')
sub(T, '''    <nav class="circles" aria-label="Shop by category"><div class="circles-row">{circ}</div></nav>''',
'''    <nav class="circles" aria-label="Category stories"><div class="circles-row">{circ}</div></nav>
    <script type="application/json" id="genz-data">{story_json}</script>''')
sub(T, '"""Design B — "bold" (black / white / gold, Anton + Poppins). Was index-v3.html."""\n',
       '"""Design B — "bold" (black / white / gold, Anton + Poppins). Was index-v3.html."""\nimport json\n')

# 2) story viewer panel (home page only)
sub(T, '''  <div class="toast" id="toast" role="status">''',
'''{story_panel(page)}
  <div class="toast" id="toast" role="status">''')
sub(T, '''def chrome(ctx, page):''', '''def story_panel(page):
    if page.get("nav") != "home":
        return ""
    blank = "data:image/gif;base64,R0lGODlhAQABAAAAACw="
    return f\'\'\'  <div class="panel story-view" id="story" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <div class="sv-box" role="dialog" aria-modal="true" aria-label="Story">
      <img id="sv-img" src="{blank}" alt="">
      <div class="sv-bars" id="sv-bars"></div>
      <div class="sv-head"><img id="sv-thumb" src="{blank}" alt=""><span id="sv-label"></span>
        <button class="sv-close" type="button" aria-label="Close story" data-close>{I["close"]}</button></div>
      <button class="sv-tap sv-prev" type="button" aria-label="Previous" data-sv="-1"></button>
      <button class="sv-tap sv-next" type="button" aria-label="Next" data-sv="1"></button>
      <div class="sv-foot">
        <h3 id="sv-name"></h3>
        <p id="sv-price"></p>
        <button class="btn btn-accent btn-block" type="button" id="sv-add">{I["bag"]} Add to bag</button>
        <div class="sv-links"><a id="sv-link" href="#">View details</a><a id="sv-all" href="#">See all</a></div>
      </div>
    </div>
  </div>
\'\'\'


def chrome(ctx, page):''')

# 3) JS: product link + "see all" in the story footer
J = "frontend/assets/js/app.js"
sub(J, '''  function openStory(items, label, thumb, key) {
    if (!$("#story")) return;
    sv.items = items; sv.i = 0;''', '''  function openStory(items, label, thumb, key) {
    if (!$("#story")) return;
    sv.items = items; sv.i = 0;
    var all = $("#sv-all"), st = key && (HOME.stories || {})[key];
    if (all) { all.hidden = !(st && st.all); if (st && st.all) { all.href = st.all; all.textContent = "See all " + label; } }''')
sub(J, '''    $("#sv-add").setAttribute("data-add", it.pid);''', '''    $("#sv-add").setAttribute("data-add", it.pid);
    var lk = $("#sv-link"); if (lk) lk.href = purl(it.pid);''')

# 4) CSS: circle hover + story viewer for design B
C = "frontend/assets/css/style-v3.css"
sub(C, '''.circle { display: block; flex: none; width: 78px; text-align: center; font-size: 12.5px; font-weight: 600; }
.circle-img { display: block; width: 74px; height: 74px; margin: 0 auto 6px; border-radius: 50%; overflow: hidden; border: 2px solid var(--ink); padding: 2px; transition: border-color .2s, transform .2s; }
.circle-img img { width: 100%; height: 100%; object-fit: cover; border-radius: 50%; }
.circle:hover .circle-img { border-color: var(--accent); transform: translateY(-3px); }
.circle.sale .circle-img { border-color: var(--sale); }''',
'''.circle { display: block; flex: none; width: 80px; padding: 4px 0 0; text-align: center; font-size: 12.5px; font-weight: 600; cursor: pointer; }
.circle-img {
  display: block; width: 74px; height: 74px; margin: 0 auto 6px; border-radius: 50%; padding: 3px;
  background: conic-gradient(from 210deg, var(--accent), #fff3c4, var(--accent-dark), var(--accent));
  transition: transform .25s ease, box-shadow .25s ease;
}
.circle-img img { width: 100%; height: 100%; object-fit: cover; border-radius: 50%; border: 2.5px solid #fff; transition: transform .35s ease; }
.circle:hover .circle-img, .circle:focus-visible .circle-img { transform: scale(1.06); box-shadow: 0 6px 16px rgba(201, 154, 34, .35); }
.circle:hover .circle-img img { transform: scale(1.04); }
.circle:active .circle-img { transform: scale(.96); }
.circle.sale .circle-img { background: conic-gradient(from 210deg, var(--sale), #ff8a8f, var(--sale)); }
.circle.seen .circle-img { background: #d6d6d6; }
.circle.seen:hover .circle-img { box-shadow: 0 6px 16px rgba(0, 0, 0, .15); }

/* ---------- Story viewer ---------- */
.story-view { z-index: 80; }
.story-view .backdrop { background: rgba(0, 0, 0, .92); }
.sv-box {
  position: absolute; inset: 0; margin: auto; width: min(100vw, 430px); height: min(100dvh, 860px);
  background: #000; color: #fff; overflow: hidden; transform: scale(.94); opacity: 0; transition: transform .25s, opacity .25s;
}
.story-view.open .sv-box { transform: none; opacity: 1; }
.sv-box > img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.sv-box::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.5), transparent 22%, transparent 55%, rgba(0,0,0,.85)); pointer-events: none; }
.sv-bars { position: absolute; z-index: 3; top: 10px; left: 10px; right: 10px; display: flex; gap: 4px; }
.sv-bars i { flex: 1; height: 3px; border-radius: 3px; background: rgba(255,255,255,.35); overflow: hidden; }
.sv-bars i b { display: block; height: 100%; width: 0; background: var(--accent); }
.sv-bars i.done b { width: 100%; }
.sv-bars i.run b { animation: svfill var(--dur, 4.5s) linear forwards; }
@keyframes svfill { to { width: 100%; } }
.sv-head { position: absolute; z-index: 3; top: 22px; left: 12px; right: 8px; display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: 14px; }
.sv-head img { width: 36px; height: 36px; border-radius: 50%; object-fit: cover; border: 2px solid var(--accent); }
.sv-close { margin-left: auto; width: 42px; height: 42px; border-radius: 50%; display: grid; place-items: center; color: #fff; background: rgba(255,255,255,.12); }
.sv-close:hover { background: rgba(255,255,255,.25); }
.sv-close svg { width: 22px; height: 22px; }
.sv-tap { position: absolute; z-index: 2; top: 70px; bottom: 190px; width: 40%; }
.sv-prev { left: 0; }
.sv-next { right: 0; width: 60%; }
.sv-foot { position: absolute; z-index: 3; left: 16px; right: 16px; bottom: 18px; }
.sv-foot h3 { margin: 0 0 4px; font-family: var(--display); font-weight: 400; font-size: 28px; line-height: 1; text-transform: uppercase; letter-spacing: .01em; }
.sv-foot p { margin: 0 0 14px; font-size: 17px; font-weight: 700; }
.sv-foot p del { opacity: .65; margin-left: 8px; font-size: 14px; font-weight: 400; }
.sv-links { display: flex; justify-content: space-between; margin-top: 12px; font-size: 13px; font-weight: 600; }
.sv-links a { text-decoration: underline; text-underline-offset: 3px; }''')
print("patched")
