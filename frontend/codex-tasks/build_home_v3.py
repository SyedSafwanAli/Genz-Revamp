"""Builds frontend/index.html (homepage v3, bold campaign style) for Gen Z Jewellery.

Usage: python build_home.py <products.json from /wp-json/wc/store/v1/products> <out index.html>
"""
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

def svg(body, sw="1.8", fill="none"):
    return f'<svg viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'

I = {
 "menu": svg('<path d="M3 6h18M3 12h18M3 18h18"/>', "2"),
 "close": svg('<path d="M6 6l12 12M18 6L6 18"/>', "2"),
 "search": svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>', "2"),
 "user": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>'),
 "bag": svg('<path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>'),
 "heart": svg('<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>'),
 "home": svg('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
 "grid": svg('<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>'),
 "left": svg('<path d="M15 6l-6 6 6 6"/>', "2"),
 "right": svg('<path d="M9 6l6 6-6 6"/>', "2"),
 "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>', "2"),
 "truck": svg('<path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>', "1.5"),
 "cash": svg('<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/>', "1.5"),
 "shield": svg('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', "1.5"),
 "return": svg('<path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5L4 9l4 4"/>', "1.5"),
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg>',
}

def card(pid):
    p = P[pid]
    img2 = f'<img class="img-2" src="{p["img2"]}" alt="" width="500" height="600" loading="lazy" decoding="async">' if p["img2"] else ""
    badges = ('<span class="badge">Sale</span>' + f'<span class="badge off">-{p["off"]}%</span>') if p["off"] else ""
    reg = f'<del>{rs(p["regular"])}</del>' if p["off"] else ""
    return f'''          <article class="card">
            <div class="card-media">
              <a class="card-img" href="product.html?p={p["slug"]}">
                <img src="{p["img"]}" alt="{e(p["name"])}" width="500" height="600" loading="lazy" decoding="async">
                {img2}
              </a>
              {badges}
              <button class="wish" type="button" data-wish="{pid}" aria-pressed="false" aria-label="Save {e(p["name"])} to wishlist">{I["heart"]}</button>
            </div>
            <div class="card-body">
              <h3 class="card-title"><a href="product.html?p={p["slug"]}">{e(p["name"])}</a></h3>
              <p class="price">{reg}<ins>{rs(p["price"])}</ins></p>
              <button class="add" type="button" data-add="{pid}">{I["bag"]} Add to bag</button>
            </div>
          </article>'''

def rail_section(rid, title, sub, ids, link, extra_style=""):
    return f'''    <section class="section"{extra_style}>
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2 class="display">{title}</h2><p>{sub}</p></div>
          <div class="ctrls">
            <button class="ctrl" type="button" data-rail="{rid}" data-dir="-1" aria-label="Previous products">{I["left"]}</button>
            <button class="ctrl" type="button" data-rail="{rid}" data-dir="1" aria-label="Next products">{I["right"]}</button>
          </div>
        </div>
        <div class="rail" id="{rid}">
{chr(10).join(card(i) for i in ids)}
        </div>
        <a class="view-all" href="{link}">View all</a>
      </div>
    </section>'''

NEW = [250, 249, 248, 247, 246, 245, 244, 243]
MEN = [232, 230, 233, 231, 228, 229, 239, 234]
WOMEN = [247, 240, 244, 242, 241, 250, 248, 249]
ISLAMIC = [237, 236, 234]
LOOK = [243, 244, 249]
HOTSPOTS = {243: (57, 51), 244: (70, 12), 249: (82, 61)}

CIRCLES = [
    ("New in", "shop.html?c=new", "assets/img/generated/col-new-thumb.webp", ""),
    ("Women", "shop.html?c=women", P[247]["img"], ""),
    ("Men", "shop.html?c=men", P[232]["img"], ""),
    ("Islamic", "shop.html?c=islamic", P[237]["img"], ""),
    ("Earrings", "shop.html?c=earrings", P[244]["img"], ""),
    ("Bracelets", "shop.html?c=bracelets", P[233]["img"], ""),
    ("Necklaces", "shop.html?c=necklaces", P[243]["img"], ""),
    ("Sale", "shop.html?sale=1", P[250]["img"], " sale"),
]

NAV = [("New Arrivals", "shop.html?c=new", ""), ("Women", "shop.html?c=women", ""), ("Men", "shop.html?c=men", ""),
       ("Islamic", "shop.html?c=islamic", ""), ("Under Rs 999", "shop.html?max=999", ""), ("Sale", "shop.html?sale=1", "hot")]

# Placeholder reviews: the live store has none yet. Replace with real customer reviews before launch.
REVIEWS = [
    ("A", "Customer name", "Real customer review goes here — product quality, delivery, packaging."),
    ("B", "Customer name", "Real customer review goes here — e.g. how the piece looks after a month."),
    ("C", "Customer name", "Real customer review goes here — e.g. WhatsApp feedback screenshot text."),
    ("D", "Customer name", "Real customer review goes here — e.g. gift for a friend, fast delivery."),
    ("E", "Customer name", "Real customer review goes here — e.g. Cash on Delivery experience."),
]

def review(av, name, text):
    return f'<div class="review"><span class="av">{av}</span><div><b>{e(name)}</b><span class="stars" aria-label="5 stars">★★★★★</span><p>{e(text)}</p></div></div>'

rev_row = "".join(review(*r) for r in REVIEWS)
rev_row_b = "".join(review(*r) for r in REVIEWS[::-1])

look_sale = sum(P[i]["price"] for i in LOOK)
look_reg = sum(P[i]["regular"] for i in LOOK)

js_products = {pid: {k: P[pid][k] for k in ("name", "price", "img")} for pid in P}
js_data = json.dumps({"products": js_products, "look": LOOK}, ensure_ascii=False).replace("</", "<\\/")

search_form = lambda sid: f'''<form action="shop.html" role="search">
          <label class="sr-only" for="{sid}">Search jewellery</label>
          {I["search"]}<input id="{sid}" name="q" type="search" placeholder="Search chains, earrings, bangles…" autocomplete="off">
        </form>'''

page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Gen Z Jewellery | Trendy Jewellery Online in Pakistan | Cash on Delivery</title>
  <meta name="description" content="Trendy gold &amp; silver-tone jewellery for Gen Z. Necklaces, bracelets, earrings &amp; Islamic pendants from Rs 400. Cash on delivery all over Pakistan.">
  <meta name="theme-color" content="#0e0e0e">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700&display=swap">
  <link rel="preload" as="image" href="assets/img/generated/hero-v3-mobile.webp" media="(max-width: 699px)">
  <link rel="preload" as="image" href="assets/img/generated/hero-v3-desktop.webp" media="(min-width: 700px)">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>

  <div class="announce" aria-live="off">
    <p class="on">Cash on Delivery <b>all over Pakistan</b></p>
    <p>Up to <b>60% off</b> — limited time</p>
    <p>Order on WhatsApp: <b>0335 3210988</b></p>
  </div>

  <header class="header">
    <div class="wrap header-row">
      <div class="h-left">
        <button class="hbtn" type="button" aria-controls="menu" aria-expanded="false" data-open="menu">{I["menu"]}<span>Menu</span></button>
      </div>
      <a class="logo" href="index.html" aria-label="Gen Z Jewellery home"><span class="logo-top">GEN<span>Z</span></span><span class="logo-bottom">JEWELLERY</span></a>
      <nav class="nav" aria-label="Main">
        {"".join(f'<a href="{h}"{" class=" + chr(34) + c + chr(34) if c else ""}>{n}</a>' for n, h, c in NAV)}
      </nav>
      <div class="h-right">
        <div class="search-bar desk-only">{search_form("q-desk")}</div>
        <a class="hbtn desk-flex" href="account.html">{I["user"]}<span>Account</span></a>
        <button class="hbtn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{I["bag"]}<span class="count" data-count="0">0</span></span><span>Bag</span></button>
      </div>
    </div>
    <div class="search-bar mob wrap">{search_form("q-mob")}</div>
  </header>

  <main>
    <nav class="circles" aria-label="Shop by category">
      <div class="circles-row">
        {"".join(f'<a class="circle{c}" href="{h}"><span class="circle-img"><img src="{img}" alt="" width="74" height="74" decoding="async"></span>{n}</a>' for n, h, img, c in CIRCLES)}
      </div>
    </nav>

    <section class="hero">
      <picture>
        <source media="(min-width: 700px)" srcset="assets/img/generated/hero-v3-desktop.webp" width="1920" height="823">
        <img src="assets/img/generated/hero-v3-mobile.webp" alt="Two models wearing Gen Z gold and silver jewellery" width="900" height="1125" fetchpriority="high">
      </picture>
      <div class="hero-text">
        <div>
          <span class="dash"></span>
          <span class="hero-kicker">New collection</span>
          <h1 class="display">Made for<br><em>Gen Z</em></h1>
          <p>Trendy gold &amp; silver jewellery from Rs 400. Cash on delivery all over Pakistan.</p>
          <a class="btn btn-accent" href="shop.html?c=new">Shop now {I["arrow"]}</a>
        </div>
      </div>
      <span class="hero-tag">@genzjewellery_</span>
    </section>

    <section class="trust" aria-label="Why shop with us">
      <ul>
        <li>{I["truck"]}<strong>All Pakistan delivery</strong><span>Door to door, every city</span></li>
        <li>{I["cash"]}<strong>Cash on delivery</strong><span>Pay when it arrives</span></li>
        <li>{I["shield"]}<strong>Quality checked</strong><span>Every piece, before dispatch</span></li>
        <li>{I["return"]}<strong>Easy returns</strong><span>Hassle-free exchange</span></li>
      </ul>
    </section>

{rail_section("rail-new", "New arrivals", "Fresh drops, just landed.", NEW, "shop.html?c=new")}

    <section class="section" style="padding-top:0">
      <div class="wrap posters">
        <a class="poster reveal" href="shop.html?c=new"><img src="assets/img/generated/col-new.webp" alt="Model wearing the emerald pendant" width="800" height="1000" loading="lazy" decoding="async">
          <div class="poster-text"><span class="dash"></span><h3 class="display">New <em>arrival</em></h3><span>Shop now {I["arrow"]}</span></div></a>
        <a class="poster reveal" href="shop.html?c=men"><img src="assets/img/generated/col-men.webp" alt="Model wearing a silver rope chain and bracelet" width="800" height="1000" loading="lazy" decoding="async">
          <div class="poster-text"><span class="dash"></span><h3 class="display">Men's <em>collection</em></h3><span>Shop men {I["arrow"]}</span></div></a>
        <a class="poster reveal" href="shop.html?c=women"><img src="assets/img/generated/col-women.webp" alt="Model wearing onyx studs, pendant and bangle" width="800" height="1000" loading="lazy" decoding="async">
          <div class="poster-text"><span class="dash"></span><h3 class="display">Women's <em>collection</em></h3><span>Shop women {I["arrow"]}</span></div></a>
      </div>
    </section>

{rail_section("rail-men", "Men", "Stainless steel chains &amp; bracelets.", MEN, "shop.html?c=men", ' style="padding-top:0"')}

{rail_section("rail-women", "Women", "Pendants, studs &amp; bangles.", WOMEN, "shop.html?c=women", ' style="padding-top:0"')}

    <section class="section" style="padding-top:0">
      <div class="wrap look">
        <div class="look-media reveal">
          <img src="assets/img/generated/look.webp" alt="Model wearing the onyx pendant, onyx studs and Roman numeral bangle" width="800" height="1000" loading="lazy" decoding="async">
          {"".join(f'<button class="spot" type="button" style="left:{HOTSPOTS[pid][0]}%;top:{HOTSPOTS[pid][1]}%" data-spot="{pid}" aria-label="{e(P[pid]["name"])}">{n}</button>' for n, pid in enumerate(LOOK, 1))}
        </div>
        <div class="look-copy reveal">
          <span class="dash"></span>
          <h2 class="display">Shop the look</h2>
          <p>Three pieces that go with everything. Add the full set in one tap.</p>
          <ul class="look-items">
            {"".join(f'<li class="look-item" data-look="{pid}"><span class="num">{n}</span><img src="{P[pid]["img"]}" alt="" width="60" height="60" loading="lazy"><h3>{e(P[pid]["name"])}</h3><b>{rs(P[pid]["price"])}</b></li>' for n, pid in enumerate(LOOK, 1))}
          </ul>
          <div class="look-total"><span>Full look</span><span><del>{rs(look_reg)}</del><b>{rs(look_sale)}</b></span></div>
          <button class="btn btn-dark btn-block" type="button" data-add-look>Add full look to bag</button>
        </div>
      </div>
    </section>

    <section class="section reviews">
      <h2 class="display reveal">Our customers love us</h2>
      <p class="sub">Real reviews from real customers</p>
      <div class="rev-row"><div class="rev-track">{rev_row}{rev_row}</div></div>
      <div class="rev-row"><div class="rev-track">{rev_row_b}{rev_row_b}</div></div>
      <span class="sample">Design sample — real customer reviews will be shown here.</span>
    </section>

    <section class="section band">
      <div class="wrap band-grid">
        <div class="reveal">
          <span class="dash"></span>
          <h2 class="display">Islamic <em>collection</em></h2>
          <p>Ayatul Kursi, Naad-e-Ali and Zulfiqar pendants, finely detailed in stainless steel.</p>
          <a class="btn btn-white" href="shop.html?c=islamic">Shop Islamic {I["arrow"]}</a>
        </div>
        <div class="rail" id="rail-islamic">
{chr(10).join(card(i) for i in ISLAMIC)}
        </div>
      </div>
    </section>

    <section class="editorial">
      <img src="assets/img/generated/editorial.webp" alt="Man wearing silver chain bracelets" width="1600" height="900" loading="lazy" decoding="async">
      <div class="editorial-text reveal">
        <small>Stylish jewellery</small>
        <h2 class="display">Stack it.<br>Style it.</h2>
        <p>Chains and bracelets that go from campus to Eid. Built to last, priced for you.</p>
        <a class="btn btn-dark" href="shop.html?c=bracelets">Shop bracelets {I["arrow"]}</a>
      </div>
    </section>
    <div class="editorial-strip"></div>

    <section class="section insta">
      <div class="wrap">
        <h2 class="display reveal">@genzjewellery_</h2>
        <p>Follow us for new drops, offers and styling ideas.</p>
        <div class="insta-links">
          <a class="btn btn-dark" href="https://www.instagram.com/genzjewellery_" rel="noopener">Instagram</a>
          <a class="btn btn-outline" href="https://www.tiktok.com/@genzjewellery_" rel="noopener">TikTok</a>
          <a class="btn btn-outline" href="https://www.facebook.com/genzjewellery" rel="noopener">Facebook</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-about">
          <a class="logo" href="index.html"><span class="logo-top">GEN<span>Z</span></span><span class="logo-bottom">JEWELLERY</span></a>
          <p>Trendy, affordable jewellery for Gen Z, delivered all over Pakistan.</p>
        </div>
        <div><h3>Shop</h3><ul>
          <li><a href="shop.html?c=new">New arrivals</a></li><li><a href="shop.html?c=women">Women</a></li>
          <li><a href="shop.html?c=men">Men</a></li><li><a href="shop.html?c=islamic">Islamic</a></li></ul></div>
        <div><h3>Help</h3><ul>
          <li><a href="track.html">Track order</a></li><li><a href="shipping.html">Shipping</a></li>
          <li><a href="returns.html">Returns</a></li><li><a href="contact.html">Contact</a></li></ul></div>
        <div><h3>Contact</h3><ul>
          <li><a href="tel:+923353210988">0335 3210988</a></li><li><a href="https://wa.me/923353210988">WhatsApp</a></li>
          <li><a href="https://www.instagram.com/genzjewellery_">Instagram</a></li></ul></div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Gen Z Jewellery</span>
        <div class="pay"><span>Cash on Delivery</span><span>EasyPaisa</span></div>
      </div>
    </div>
  </footer>

  <nav class="bottom-nav" aria-label="Quick links">
    <a class="current" href="index.html" aria-current="page">{I["home"]}Home</a>
    <a href="shop.html">{I["grid"]}Shop</a>
    <a href="wishlist.html"><span class="count-wrap">{I["heart"]}<span class="count wish-count" data-count="0">0</span></span>Wishlist</a>
    <a href="account.html">{I["user"]}Account</a>
    <button class="bag-btn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{I["bag"]}<span class="count" data-count="0">0</span></span>Bag</button>
  </nav>

  <div class="panel" id="menu" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <div class="sheet sheet-left" role="dialog" aria-modal="true" aria-label="Menu">
      <div class="sheet-head"><h2>Menu</h2><button class="close" type="button" data-close>{I["close"]} Close</button></div>
      <div class="menu-body">
        <ul>{"".join(f'<li><a href="{h}"{" class=" + chr(34) + c + chr(34) if c else ""}>{n} {I["right"].replace("<svg", "<svg width=20 height=20")}</a></li>' for n, h, c in NAV)}</ul>
        <div class="menu-help">Need help?<a href="https://wa.me/923353210988">WhatsApp: 0335 3210988</a><a href="track.html">Track your order</a><a href="account.html">My account</a></div>
      </div>
    </div>
  </div>

  <div class="panel" id="bag" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <aside class="sheet sheet-right" role="dialog" aria-modal="true" aria-label="Your bag">
      <div class="sheet-head"><h2>Your bag</h2><button class="close" type="button" data-close>{I["close"]} Close</button></div>
      <div class="bag-items" id="bag-items"></div>
      <div class="bag-foot">
        <div class="subtotal"><span>Subtotal</span><b id="subtotal">Rs 0</b></div>
        <p class="bag-note">Delivery calculated at checkout · Cash on Delivery available</p>
        <a class="btn btn-dark btn-block" href="checkout.html">Checkout {I["arrow"]}</a>
      </div>
    </aside>
  </div>

  <div class="toast" id="toast" role="status"><span id="toast-text">Added to bag</span><a href="checkout.html">Checkout</a></div>
  <p class="sr-only" id="bag-status" aria-live="polite"></p>
  <a class="wa" href="https://wa.me/923353210988" aria-label="Chat on WhatsApp" rel="noopener">{I["wa"]}</a>

  <script type="application/json" id="genz-data">{js_data}</script>
  <script src="assets/js/main.js" defer></script>
</body>
</html>
'''
open(OUT, "w", encoding="utf-8", newline="\n").write(page)
print("wrote", OUT, len(page) // 1024, "KB")
