"""Builds frontend/index.html (homepage v2, social style) for Gen Z Jewellery."""
import json, html, sys, os

PRODUCTS_JSON, OUT = sys.argv[1], sys.argv[2]
IMG_DIR = os.path.join(os.path.dirname(OUT), "assets", "img", "products")
raw = {p["id"]: p for p in json.load(open(PRODUCTS_JSON, encoding="utf-8"))}

def info(pid):
    p = raw[pid]; pr = p["prices"]; d = 10 ** pr["currency_minor_unit"]
    sale, reg = int(pr["price"]) // d, int(pr["regular_price"]) // d
    return {
        "id": pid, "name": html.unescape(p["name"]), "slug": p["slug"], "price": sale, "regular": reg,
        "off": round((reg - sale) * 100 / reg) if reg > sale else 0,
        "img": f"assets/img/products/p{pid}.webp",
        "img2": f"assets/img/products/p{pid}-2.webp" if os.path.exists(os.path.join(IMG_DIR, f"p{pid}-2.webp")) else None,
    }

P = {pid: info(pid) for pid in raw}
e = lambda s: html.escape(str(s))
rs = lambda n: "Rs " + f"{n:,}"

ICON = {
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>',
 "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
 "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5" stroke-linecap="round"/></svg>',
 "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>',
 "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
 "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
 "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
 "play": '<svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>',
 "arrow": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>',
 "grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg>',
}

def add_attrs(p):
    return f'data-add="{p["id"]}"'

def card(pid, hot=False):
    p = P[pid]
    img2 = f'<img class="img-2" src="{p["img2"]}" alt="" width="500" height="600" loading="lazy" decoding="async">' if p["img2"] else ""
    off = f'<span class="sticker">-{p["off"]}%</span>' if p["off"] else ""
    hotb = '<span class="sticker hot">HOT 🔥</span>' if hot else ""
    reg = f'<del>{rs(p["regular"])}</del>' if p["off"] else ""
    return f'''          <article class="card">
            <div class="card-media">
              <a class="card-img" href="product.html?p={p["slug"]}">
                <img src="{p["img"]}" alt="{e(p["name"])}" width="500" height="600" loading="lazy" decoding="async">
                {img2}
              </a>
              {off}{hotb}
              <button class="heart" type="button" data-wish="{pid}" aria-pressed="false" aria-label="Save {e(p["name"])}">{ICON["heart"]}</button>
              <button class="quick" type="button" {add_attrs(p)} aria-label="Add {e(p["name"])} to bag">{ICON["plus"]}</button>
            </div>
            <div class="card-body">
              <h3 class="card-title"><a href="product.html?p={p["slug"]}">{e(p["name"])}</a></h3>
              <p class="price"><ins>{rs(p["price"])}</ins>{reg}</p>
            </div>
          </article>'''

TRENDING = [249, 243, 240, 244, 247, 250, 242, 248]
HOT = {249, 243}
MEN = [232, 230, 233, 231, 228, 229]
ISLAMIC = [237, 236, 234]
LOOK = [243, 244, 249]
REELS = [("reel-1", 240, "Emerald era"), ("reel-2", 232, "Chain check"), ("reel-3", 244, "Tiny but loud"), ("reel-4", 249, "Coffee + gold")]

under = sorted([p for p in P.values() if p["price"] < 1000], key=lambda p: p["price"])
mid = [p for p in P.values() if 1000 <= p["price"] < 1500]

STORIES = [
    ("new", "New in", "assets/img/generated/hero-v2-thumb.webp", [249, 243, 240]),
    ("women", "Women", P[247]["img"], [247, 250, 242, 248]),
    ("men", "Men", P[232]["img"], [232, 230, 233]),
    ("islamic", "Islamic", P[237]["img"], ISLAMIC),
    ("under999", "Under 999", P[246]["img"], [p["id"] for p in under][:6]),
    ("earrings", "Earrings", P[244]["img"], [244, 245]),
    ("bangles", "Bangles", P[249]["img"], [249, 248]),
]

def story_btn(key, label, thumb):
    return f'''      <button class="story" type="button" data-story="{key}" aria-label="View {e(label)} story">
        <span class="story-ring"><img src="{thumb}" alt="" width="70" height="70" decoding="async"></span>
        <span>{e(label)}</span>
      </button>'''

def reel(img, pid, caption):
    p = P[pid]
    return f'''          <article class="reel">
            <img src="assets/img/generated/{img}.webp" alt="{e(p["name"])} worn" width="540" height="960" loading="lazy" decoding="async">
            <div class="reel-top"><span>{e(caption)}</span><span class="play">{ICON["play"]}</span></div>
            <button class="reel-open" type="button" data-reel="{img}" data-pid="{pid}" aria-label="Open {e(caption)}"></button>
            <div class="reel-product">
              <img src="{p["img"]}" alt="" width="40" height="40" loading="lazy">
              <div><small>{e(p["name"])}</small><b>{rs(p["price"])}</b></div>
              <button class="quick" style="position:static;width:34px;height:34px;box-shadow:none" type="button" {add_attrs(p)} aria-label="Add {e(p["name"])} to bag">{ICON["plus"]}</button>
            </div>
          </article>'''

HOTSPOTS = {243: (57, 51), 244: (70, 12), 249: (82, 61)}  # % left, % top on look.png

def look_item(i, pid):
    p = P[pid]
    return f'''            <li class="look-item" data-look="{pid}">
              <span class="num">{i}</span>
              <img src="{p["img"]}" alt="" width="56" height="56" loading="lazy">
              <h3>{e(p["name"])}</h3>
              <b>{rs(p["price"])}</b>
            </li>'''

look_sale = sum(P[i]["price"] for i in LOOK)
look_reg = sum(P[i]["regular"] for i in LOOK)

def isl(pid):
    p = P[pid]
    return f'<a href="product.html?p={p["slug"]}"><img src="{p["img"]}" alt="{e(p["name"])}" width="500" height="600" loading="lazy"><span>{e(p["name"])}<b>{rs(p["price"])}</b></span></a>'

IG = ["reel-1", "look", "reel-3", "reel-2", "hero-v2", "reel-4"]

NAV = [("New in", "new"), ("Women", "women"), ("Men", "men"), ("Islamic", "islamic"), ("Under 999", "under999"), ("Earrings", "earrings")]

# Data for JS (stories, product lookups)
js_products = {pid: {k: P[pid][k] for k in ("name", "price", "regular", "img", "slug")} for pid in P}
js_stories = {k: {"label": l, "thumb": t, "items": items} for k, l, t, items in STORIES}
js_data = json.dumps({"products": js_products, "stories": js_stories, "look": LOOK}, ensure_ascii=False).replace("</", "<\\/")

page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Gen Z Jewellery | Trendy Jewellery Online in Pakistan | Cash on Delivery</title>
  <meta name="description" content="Trendy gold &amp; silver-tone jewellery for Gen Z. Necklaces, bracelets, earrings &amp; Islamic pendants from Rs 400. Cash on delivery all over Pakistan.">
  <meta name="theme-color" content="#ffd9e2">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,700;12..96,800&display=swap">
  <link rel="preload" as="image" href="assets/img/generated/hero-v2.webp">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>

  <div class="marquee" aria-label="Offers">
    <div class="marquee-track">
      <span>Cash on Delivery all over Pakistan</span><span>Up to 60% off</span><span>New drops every week</span><span>Easy returns</span><span>WhatsApp support</span>
      <span aria-hidden="true">Cash on Delivery all over Pakistan</span><span aria-hidden="true">Up to 60% off</span><span aria-hidden="true">New drops every week</span><span aria-hidden="true">Easy returns</span><span aria-hidden="true">WhatsApp support</span>
    </div>
  </div>

  <header class="header">
    <div class="wrap header-row">
      <div class="header-left">
        <button class="hbtn menu-toggle" type="button" aria-controls="menu" aria-expanded="false" data-open="menu">{ICON["menu"]}<span>Menu</span></button>
        <nav class="nav" aria-label="Main">
          {"".join(f'<a href="shop.html?c={s}">{n}</a>' for n, s in NAV[:4])}
        </nav>
      </div>
      <a class="logo" href="index.html" aria-label="Gen Z Jewellery home"><span class="logo-top">GEN<em>Z</em></span><span class="logo-bottom">JEWELLERY</span></a>
      <div class="header-right">
        <form class="search-bar desk-only" action="shop.html" role="search">
          <label class="sr-only" for="q-desk">Search jewellery</label>
          {ICON["search"]}<input id="q-desk" name="q" type="search" placeholder="Search jewellery…" autocomplete="off">
        </form>
        <a class="hbtn desk-flex" href="account.html">{ICON["user"]}<span>Account</span></a>
        <button class="hbtn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{ICON["bag"]}<span class="cart-count" data-count="0">0</span></span><span>Bag</span></button>
      </div>
    </div>
    <form class="search-bar mob wrap" action="shop.html" role="search">
      <label class="sr-only" for="q-mob">Search jewellery</label>
      <span class="sb-inner">{ICON["search"]}<input id="q-mob" name="q" type="search" placeholder="Search chains, studs, bangles…" autocomplete="off"></span>
    </form>
  </header>

  <main>
    <nav class="stories" aria-label="Stories">
      <div class="stories-row">
{chr(10).join(story_btn(k, l, t) for k, l, t, _ in STORIES)}
      </div>
    </nav>

    <section class="hero">
      <div class="wrap">
        <div class="hero-card">
          <div class="hero-copy">
            <span class="chip"><i></i> New drop is live</span>
            <h1>Glow up your<br><span class="rotator" aria-live="off"><span class="on">stack.</span><span>fit.</span><span>Eid look.</span><span>everyday.</span></span></h1>
            <p>Trendy jewellery from Rs 400. Order today, pay cash when it arrives.</p>
            <div class="hero-ctas">
              <a class="btn btn-hot" href="shop.html?c=new">Shop the drop {ICON["arrow"]}</a>
              <a class="btn btn-ghost" href="#reels">{ICON["play"]} Watch reels</a>
            </div>
          </div>
          <div class="hero-media">
            <img src="assets/img/generated/hero-v2.webp" alt="Girl wearing a gold Roman numeral bangle and black onyx pendant" width="800" height="1000" fetchpriority="high">
            <div class="sticker-spin" aria-hidden="true">
              <svg viewBox="0 0 100 100"><defs><path id="c" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs><text font-size="10.5" font-weight="700" letter-spacing="2.2" fill="#17121a"><textPath href="#c">CASH ON DELIVERY • ALL PAKISTAN • </textPath></text></svg>
              <b>COD<br>✓</b>
            </div>
            <span class="float-tag" aria-hidden="true">-50%</span>
            <a class="float-card" href="product.html?p={P[243]["slug"]}">
              <img src="{P[243]["img"]}" alt="" width="52" height="52">
              <span><small>{e(P[243]["name"])}</small><b>{rs(P[243]["price"])}</b></span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="reels">
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2>Watch &amp; shop</h2><p>See it on, then add it to your bag.</p></div>
          <a class="see-all" href="https://www.tiktok.com/@genzjewellery_" rel="noopener">TikTok</a>
        </div>
        <div class="scroller reels">
{chr(10).join(reel(*r) for r in REELS)}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2>Trending rn 🔥</h2><p>What everyone's adding to their bag.</p></div>
          <a class="see-all" href="shop.html">See all</a>
        </div>
        <div class="scroller products">
{chr(10).join(card(i, i in HOT) for i in TRENDING)}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="look reveal">
          <div class="look-media">
            <img src="assets/img/generated/look.webp" alt="Model wearing the onyx pendant, onyx studs and Roman numeral bangle" width="800" height="1000" loading="lazy" decoding="async">
            {"".join(f'<button class="hotspot" type="button" style="left:{HOTSPOTS[pid][0]}%;top:{HOTSPOTS[pid][1]}%" data-spot="{pid}" aria-label="{e(P[pid]["name"])}">{i}</button>' for i, pid in enumerate(LOOK, 1))}
          </div>
          <div class="look-list">
            <span class="chip">✦ Shop the look</span>
            <h2>The everyday gold set</h2>
            <p>Three pieces that go with everything. Add the full look in one tap.</p>
            <ul class="look-items">
{chr(10).join(look_item(i, pid) for i, pid in enumerate(LOOK, 1))}
            </ul>
            <div class="look-total"><span>Full look</span><span><s>{rs(look_reg)}</s><b>{rs(look_sale)}</b></span></div>
            <button class="btn btn-ink btn-block" type="button" data-add-look>Add full look to bag</button>
          </div>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="sec-head reveal"><div><h2>Shop by budget</h2></div></div>
        <div class="tiles reveal">
          <a class="tile tile-1" href="shop.html?max=999"><small>{len(under)} pieces</small><strong>Under<br>Rs 999</strong><span>Shop now →</span><img src="{P[244]["img"]}" alt="" width="96" height="96" loading="lazy"></a>
          <a class="tile tile-2" href="shop.html?min=1000&amp;max=1499"><small>{len(mid)} pieces</small><strong>Rs 1000<br>– 1499</strong><span>Shop now →</span><img src="{P[240]["img"]}" alt="" width="96" height="96" loading="lazy"></a>
          <a class="tile tile-3" href="shop.html?sale=1"><small>Limited time</small><strong>Up to<br>60% off</strong><span>Grab the deals →</span><img src="{P[250]["img"]}" alt="" width="120" height="120" loading="lazy"></a>
        </div>
      </div>
    </section>

    <section class="section dark">
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2>For the boys</h2><p>Stainless steel chains &amp; bracelets that don't fade.</p></div>
          <a class="see-all" href="shop.html?c=men">Shop men</a>
        </div>
        <div class="scroller products">
{chr(10).join(card(i) for i in MEN)}
        </div>
      </div>
    </section>

    <section class="section islamic">
      <div class="wrap">
        <div class="isl-card reveal">
          <div>
            <span class="chip">☾ Islamic collection</span>
            <h2>Faith you can wear every day</h2>
            <p>Ayatul Kursi, Naad-e-Ali and Zulfiqar pendants in stainless steel.</p>
          </div>
          <div class="isl-grid">{"".join(isl(i) for i in ISLAMIC)}</div>
        </div>
      </div>
    </section>

    <section class="section community">
      <div class="wrap">
        <h2 class="reveal">Tag us, get featured ✨</h2>
        <p>Post your Gen Z pieces with <b>@genzjewellery_</b> and you could be on our page.</p>
        <div class="ig-grid reveal">
          {"".join(f'<a href="https://www.instagram.com/genzjewellery_" rel="noopener" aria-label="Gen Z Jewellery on Instagram"><img src="assets/img/generated/{n}-sq.webp" alt="" width="300" height="300" loading="lazy" decoding="async"></a>' for n in IG)}
        </div>
        <div class="socials">
          <a class="btn btn-ink" href="https://www.instagram.com/genzjewellery_" rel="noopener">Instagram</a>
          <a class="btn btn-ghost" href="https://www.tiktok.com/@genzjewellery_" rel="noopener">TikTok</a>
          <a class="btn btn-ghost" href="https://www.facebook.com/genzjewellery" rel="noopener">Facebook</a>
        </div>
      </div>
    </section>

    <section class="trust" aria-label="Why shop with us">
      <div class="wrap">
        <ul>
          <li><span class="t-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="6" width="19" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v.01M18 14.5v.01"/></svg></span><strong>Cash on Delivery</strong>Pay when it arrives</li>
          <li><span class="t-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 6.5h11v9h-11z"/><path d="M13.5 9.5h4l3 3.2v2.8h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/></svg></span><strong>All over Pakistan</strong>Every city, door to door</li>
          <li><span class="t-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5L4 9l4 4"/></svg></span><strong>Easy returns</strong>Hassle-free exchange</li>
          <li><span class="t-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg></span><strong>WhatsApp us</strong>Real people, quick replies</li>
        </ul>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-about">
          <a class="logo" href="index.html"><span class="logo-top">GEN<em>Z</em></span><span class="logo-bottom">JEWELLERY</span></a>
          <p>Trendy, affordable jewellery for Gen Z, delivered all over Pakistan.</p>
        </div>
        <div><h3>Shop</h3><ul>
          <li><a href="shop.html?c=new">New in</a></li><li><a href="shop.html?c=women">Women</a></li>
          <li><a href="shop.html?c=men">Men</a></li><li><a href="shop.html?c=islamic">Islamic</a></li></ul></div>
        <div><h3>Help</h3><ul>
          <li><a href="track.html">Track order</a></li><li><a href="shipping.html">Shipping</a></li>
          <li><a href="returns.html">Returns</a></li><li><a href="contact.html">Contact</a></li></ul></div>
        <div><h3>Say hi</h3><ul>
          <li><a href="tel:+923353210988">0335 3210988</a></li><li><a href="https://wa.me/923353210988">WhatsApp</a></li>
          <li><a href="https://www.instagram.com/genzjewellery_">Instagram</a></li></ul></div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Gen Z Jewellery</span>
        <div class="pay"><span>Cash on Delivery</span><span>EasyPaisa</span></div>
      </div>
    </div>
  </footer>

  <!-- Menu -->
  <div class="panel" id="menu" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <div class="sheet sheet-left" role="dialog" aria-modal="true" aria-label="Menu">
      <div class="sheet-head"><h2>Menu</h2><button class="icon-btn" type="button" aria-label="Close menu" data-close>{ICON["close"]}</button></div>
      <div class="menu-body">
        <ul>{"".join(f'<li><a href="shop.html?c={s}">{n} {ICON["arrow"]}</a></li>' for n, s in NAV)}</ul>
        <div class="menu-help">Need help?<a href="https://wa.me/923353210988">WhatsApp: 0335 3210988</a><a href="track.html">Track your order</a><a href="account.html">My account</a></div>
      </div>
    </div>
  </div>

  <!-- Bag -->
  <div class="panel" id="bag" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <aside class="sheet sheet-right" role="dialog" aria-modal="true" aria-label="Your bag">
      <div class="sheet-head"><h2>Your bag</h2><button class="icon-btn" type="button" aria-label="Close bag" data-close>{ICON["close"]}</button></div>
      <div class="bag-items" id="bag-items"></div>
      <div class="bag-foot">
        <div class="subtotal"><span>Subtotal</span><b id="subtotal">Rs 0</b></div>
        <p class="bag-note">Delivery calculated at checkout · Cash on Delivery available</p>
        <a class="btn btn-hot btn-block" href="checkout.html">Checkout {ICON["arrow"]}</a>
      </div>
    </aside>
  </div>

  <!-- Story viewer -->
  <div class="panel story-view" id="story" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <div class="sv-box" role="dialog" aria-modal="true" aria-label="Story">
      <img id="sv-img" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="">
      <div class="sv-bars" id="sv-bars"></div>
      <div class="sv-head"><img id="sv-thumb" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt=""><span id="sv-label"></span>
        <button class="icon-btn" type="button" aria-label="Close story" data-close>{ICON["close"]}</button></div>
      <button class="sv-tap sv-prev" type="button" aria-label="Previous" data-sv="-1"></button>
      <button class="sv-tap sv-next" type="button" aria-label="Next" data-sv="1"></button>
      <div class="sv-foot">
        <h3 id="sv-name"></h3>
        <p id="sv-price"></p>
        <button class="btn btn-hot" type="button" id="sv-add">Add to bag</button>
      </div>
    </div>
  </div>

  <nav class="bottom-nav" aria-label="Quick links">
    <a class="current" href="index.html" aria-current="page">{ICON["home"]}Home</a>
    <a href="shop.html">{ICON["grid"]}Shop</a>
    <a href="wishlist.html"><span class="count-wrap">{ICON["heart"]}<span class="cart-count wish-count" data-count="0">0</span></span>Wishlist</a>
    <a href="account.html">{ICON["user"]}Account</a>
    <button type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{ICON["bag"]}<span class="cart-count" data-count="0">0</span></span>Bag</button>
  </nav>

  <p class="sr-only" id="bag-status" aria-live="polite"></p>
  <div class="bag-pill" id="bag-pill" aria-hidden="true"><span id="pill-text">1 item · Rs 0</span><a href="checkout.html" tabindex="-1">Checkout →</a></div>
  <a class="wa" href="https://wa.me/923353210988" aria-label="Chat on WhatsApp" rel="noopener">{ICON["wa"]}</a>

  <script type="application/json" id="genz-data">{js_data}</script>
  <script src="assets/js/main.js" defer></script>
</body>
</html>
'''
open(OUT, "w", encoding="utf-8", newline="\n").write(page)
print("wrote", OUT, len(page) // 1024, "KB")
