"""Design B — "bold" (black / white / gold, Anton + Poppins). Was index-v3.html."""
import json
from .look_builder import LOOKS, look_builder
from .common import PRODUCTS, STORE, I, e, rs

name = "bold"
css = ["css/style-v3.css", "css/pages.css"]
fonts = "https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600;700&display=swap"
theme_color = "#0e0e0e"
btn = {"primary": "btn btn-dark", "secondary": "btn btn-outline", "accent": "btn btn-accent"}
use_lifestyle = False                       # pastel lifestyle shots belong to design A
about_img = "img/generated/col-women.webp"
account_img = "img/generated/col-new.webp"

NAV = [("New Arrivals", "shop.html?c=new", ""), ("Women", "shop.html?c=women", ""), ("Men", "shop.html?c=men", ""),
       ("Islamic", "shop.html?c=islamic", ""), ("Under Rs 999", "shop.html?c=under999", ""), ("Sale", "shop.html?c=sale", "hot")]


def card(pid, ctx):
    p = PRODUCTS[pid]
    url = ctx.p(pid)
    hover = next((w for w in p["worn"] if w.endswith("-model.webp")), p["img2"])
    img2 = f'<img class="img-2" src="{ctx.img(hover)}" alt="" width="500" height="600" loading="lazy" decoding="async">' if hover else ""
    badges = ('<span class="badge">Sale</span>' + f'<span class="badge off">-{p["off"]}%</span>') if p["off"] else ""
    reg = f'<del>{rs(p["regular"])}</del>' if p["off"] else ""
    return f'''<article class="card">
            <div class="card-media">
              <a class="card-img" href="{url}">
                <img src="{ctx.img(p["img"])}" alt="{e(p["name"])}" width="500" height="600" loading="lazy" decoding="async">
                {img2}
              </a>
              {badges}
              <button class="wish" type="button" data-wish="{pid}" aria-pressed="false" aria-label="Save {e(p["name"])} to wishlist">{I["heart"]}</button>
            </div>
            <div class="card-body">
              <h3 class="card-title"><a href="{url}">{e(p["name"])}</a></h3>
              <p class="price">{reg}<ins>{rs(p["price"])}</ins></p>
              <button class="add" type="button" data-add="{pid}">{I["bag"]} Add to bag</button>
            </div>
          </article>'''


def _search(ctx, sid):
    ph = "Search jewellery…" if sid == "q-desk" else "Search chains, earrings, bangles…"
    return f'''<form action="{ctx.R}shop.html" role="search">
          <label class="sr-only" for="{sid}">Search jewellery</label>
          {I["search"]}<input id="{sid}" name="q" type="search" placeholder="{ph}" autocomplete="off">
        </form>'''


def logo(ctx):
    return f'<a class="logo" href="{ctx.R}index.html" aria-label="Gen Z Jewellery home"><span class="logo-top">GEN<span>Z</span></span><span class="logo-bottom">JEWELLERY</span></a>'


def header(ctx, page):
    if page.get("minimal"):
        return f'''  <header class="header header-min">
    <div class="wrap header-row">
      <div class="h-left"><a class="hbtn" href="{ctx.R}cart.html">{I["left"]}<span>Bag</span></a></div>
      {logo(ctx)}
      <div class="h-right"><span class="secure">{I["lock"]}<span>Secure checkout</span></span></div>
    </div>
  </header>'''
    nav = "".join(f'<a href="{ctx.R}{h}"{" class=" + chr(34) + c + chr(34) if c else ""}>{n}</a>' for n, h, c in NAV)
    return f'''  <div class="announce" aria-live="off">
    <p class="on">Cash on Delivery <b>all over Pakistan</b></p>
    <p>Free delivery · <b>{STORE["return_days"]}-day returns</b></p>
    <p>Order on WhatsApp: <b>{STORE["phone"]}</b></p>
  </div>

  <header class="header">
    <div class="wrap header-row">
      <div class="h-left">
        <button class="hbtn" type="button" aria-controls="menu" aria-expanded="false" data-open="menu">{I["menu3"]}<span>Menu</span></button>
      </div>
      {logo(ctx)}
      <nav class="nav" aria-label="Main">{nav}</nav>
      <div class="h-right">
        <div class="search-bar desk-only">{_search(ctx, "q-desk")}</div>
        <a class="hbtn desk-flex" href="{ctx.R}account.html">{I["user"]}<span>Account</span></a>
        <button class="hbtn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{I["bag"]}<span class="count" data-bag-count data-count="0">0</span></span><span>Bag</span></button>
      </div>
    </div>
    <div class="search-bar mob wrap">{_search(ctx, "q-mob")}</div>
  </header>'''


def footer(ctx, page):
    if page.get("minimal"):
        return f'''  <footer class="footer footer-min"><div class="wrap footer-bottom">
    <span>© 2026 Gen Z Jewellery · Developed by <a href="https://www.thetechio.com/" rel="noopener" target="_blank">The Tech IO</a></span>
    <span><a href="{ctx.R}refund-policy.html">Refund policy</a> · <a href="{ctx.R}privacy-policy.html">Privacy</a> · <a href="https://wa.me/{STORE["wa"]}">WhatsApp {STORE["phone"]}</a></span>
  </div></footer>'''
    R = ctx.R
    return f'''  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-about">
          {logo(ctx)}
          <p>Trendy, affordable jewellery for Gen Z, delivered all over Pakistan.</p>
        </div>
        <div><h3>Shop</h3><ul>
          <li><a href="{R}shop.html?c=new">New arrivals</a></li><li><a href="{R}shop.html?c=women">Women</a></li>
          <li><a href="{R}shop.html?c=men">Men</a></li><li><a href="{R}shop.html?c=islamic">Islamic</a></li>
          <li><a href="{R}shop.html?c=sale">Sale</a></li></ul></div>
        <div><h3>Help</h3><ul>
          <li><a href="{R}track-order.html">Track order</a></li><li><a href="{R}refund-policy.html">Returns &amp; refunds</a></li>
          <li><a href="{R}privacy-policy.html">Privacy policy</a></li><li><a href="{R}contact.html">Contact us</a></li>
          <li><a href="{R}about.html">About us</a></li></ul></div>
        <div><h3>Contact</h3><ul>
          <li><a href="tel:{STORE["phone_intl"]}">{STORE["phone"]}</a></li><li><a href="https://wa.me/{STORE["wa"]}">WhatsApp</a></li>
          <li><a href="mailto:{STORE["email"]}">Email us</a></li>
          <li><a href="{STORE["instagram"]}">Instagram</a></li><li><a href="{STORE["tiktok"]}">TikTok</a></li></ul></div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Gen Z Jewellery · {STORE["city"]}</span>
        <span class="dev-credit">Developed by <a href="https://www.thetechio.com/" rel="noopener" target="_blank">The Tech IO</a></span>
        <div class="pay"><span>Cash on Delivery</span></div>
      </div>
    </div>
  </footer>'''


def story_panel(page):
    if page.get("nav") != "home":
        return ""
    blank = "data:image/gif;base64,R0lGODlhAQABAAAAACw="
    return f'''  <div class="panel story-view" id="story" aria-hidden="true">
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
'''


def chrome(ctx, page):
    """Bottom nav, menu + bag panels, toast, WhatsApp button."""
    R = ctx.R
    cur = page.get("nav", "")
    def bn(key, href, icon, label, extra=""):
        c = ' class="current" aria-current="page"' if cur == key else ""
        return f'<a{c} href="{R}{href}">{icon}{extra}{label}</a>'
    bottom = "" if page.get("minimal") else f'''  <nav class="bottom-nav" aria-label="Quick links">
    {bn("home", "index.html", I["home"], "Home")}
    {bn("shop", "shop.html", I["grid"], "Shop")}
    <a{' class="current" aria-current="page"' if cur == "wishlist" else ""} href="{R}wishlist.html"><span class="count-wrap">{I["heart"]}<span class="count wish-count" data-wish-count data-count="0">0</span></span>Wishlist</a>
    {bn("account", "account.html", I["user"], "Account")}
    <button class="bag-btn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{I["bag"]}<span class="count" data-bag-count data-count="0">0</span></span>Bag</button>
  </nav>'''
    menu_links = "".join(f'<li><a href="{R}{h}"{" class=" + chr(34) + c + chr(34) if c else ""}>{n} {I["right"].replace("<svg", "<svg width=20 height=20")}</a></li>' for n, h, c in NAV)
    return f'''{bottom}

  <div class="panel" id="menu" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <div class="sheet sheet-left" role="dialog" aria-modal="true" aria-label="Menu">
      <div class="sheet-head"><h2>Menu</h2><button class="close" type="button" data-close>{I["close"]} Close</button></div>
      <div class="menu-body">
        <ul>{menu_links}</ul>
        <div class="menu-help">Need help?<a href="https://wa.me/{STORE["wa"]}">WhatsApp: {STORE["phone"]}</a><a href="{R}track-order.html">Track your order</a><a href="{R}account.html">My account</a><a href="{R}wishlist.html">Wishlist</a></div>
      </div>
    </div>
  </div>

  <div class="panel" id="bag" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <aside class="sheet sheet-right" role="dialog" aria-modal="true" aria-label="Your bag">
      <div class="sheet-head"><h2>Your bag</h2><button class="close" type="button" data-close>{I["close"]} Close</button></div>
      <div class="bag-items" data-bag-items></div>
      <div class="bag-foot">
        <div class="subtotal"><span>Subtotal</span><b data-sum="subtotal">Rs 0</b></div>
        <p class="bag-note">Free delivery · Cash on Delivery available</p>
        <a class="btn btn-dark btn-block" href="{R}checkout.html">Checkout {I["arrow"]}</a>
        <a class="bag-view" href="{R}cart.html">View bag</a>
      </div>
    </aside>
  </div>

{story_panel(page)}
  <div class="toast" id="toast" role="status"><span id="toast-text">Added to bag</span><a href="{R}checkout.html">Checkout</a></div>
  <p class="sr-only" id="bag-status" aria-live="polite"></p>
  <a class="wa" href="https://wa.me/{STORE["wa"]}" aria-label="Chat on WhatsApp" rel="noopener">{I["wa"]}</a>'''


# ------------------------------------------------------------------ Home
NEW = [250, 249, 248, 247, 246, 245, 244, 243]
MEN = [232, 230, 233, 231, 228, 229, 239, 234]
WOMEN = [247, 240, 244, 242, 241, 250, 248, 249]
ISLAMIC = [237, 236, 234]
LOOK = [243, 244, 249]
HOTSPOTS = {243: (57, 51), 244: (70, 12), 249: (82, 61)}


def _rail(ctx, rid, title, sub, ids, link, style=""):
    cards = "\n".join(card(i, ctx) for i in ids)
    return f'''    <section class="section"{style}>
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2 class="display">{title}</h2><p>{sub}</p></div>
          <div class="ctrls">
            <button class="ctrl" type="button" data-rail="{rid}" data-dir="-1" aria-label="Previous products">{I["left"]}</button>
            <button class="ctrl" type="button" data-rail="{rid}" data-dir="1" aria-label="Next products">{I["right"]}</button>
          </div>
        </div>
        <div class="rail" id="{rid}">
{cards}
        </div>
        <a class="view-all" href="{ctx.R}{link}">View all</a>
      </div>
    </section>'''


HERO_SLIDES = [
    # (image stem, alt, kicker, line 1, line 2 (gold), text, button, shop link)
    ("hero-v3", "Two models wearing Gen Z gold and silver jewellery", "New collection", "Made for", "Gen Z",
     "Trendy gold &amp; silver jewellery from Rs 400. Cash on delivery all over Pakistan.", "Shop now", "shop.html?c=new"),
    ("hero-v3-2", "Model wearing a green emerald pendant necklace and gold stud earrings", "For her", "Shine", "every day",
     "Necklaces, earrings and bangles that go with everything. Cash on delivery all over Pakistan.", "Shop women", "shop.html?c=women"),
    ("hero-v3-3", "Model wearing layered silver chains and a silver chain bracelet", "For him", "Bold in", "silver",
     "Chains and bracelets for men, made to layer. Free delivery all over Pakistan.", "Shop men", "shop.html?c=men"),
]


def hero_slider(R, A):
    """Full-width hero banner as an auto-playing slider: swipe or dots only, no arrows. Only slide 1 holds the page's h1."""
    slides, dots, n = [], [], len(HERO_SLIDES)
    for i, (img, alt, kick, l1, l2, txt, cta, href) in enumerate(HERO_SLIDES):
        first = i == 0
        load = 'fetchpriority="high"' if first else 'loading="lazy" decoding="async"'
        tag = "h1" if first else "h2"
        slides.append(f'''<div class="hero-slide" role="group" aria-roledescription="slide" aria-label="{i + 1} of {n}"{"" if first else ' aria-hidden="true"'}>
          <picture>
            <source media="(min-width: 700px)" srcset="{A}img/generated/{img}-desktop.webp" width="1920" height="823">
            <img src="{A}img/generated/{img}-mobile.webp" alt="{alt}" width="900" height="1125" {load}>
          </picture>
          <div class="hero-text">
            <div>
              <span class="dash"></span>
              <span class="hero-kicker">{kick}</span>
              <{tag} class="display">{l1}<br><em>{l2}</em></{tag}>
              <p>{txt}</p>
              <a class="btn btn-accent" href="{R}{href}"{"" if first else ' tabindex="-1"'}>{cta} {I["arrow"]}</a>
            </div>
          </div>
        </div>''')
        cur = ' aria-current="true"' if first else ""
        dots.append(f'<button type="button" class="hs-dot{" on" if first else ""}" aria-label="Show slide {i + 1}"{cur}></button>')
    return f'''<section class="hero" data-hero-slider aria-roledescription="carousel" aria-label="Featured collections">
      <div class="hs-track">
        {"".join(slides)}
      </div>
      <div class="hs-dots">{"".join(dots)}</div>
      <span class="hero-tag">@genzjewellery_</span>
    </section>'''


def home(ctx):
    R, A = ctx.R, ctx.A
    circles = [("New in", "shop.html?c=new", "img/generated/col-new-thumb.webp", ""),
               ("Women", "shop.html?c=women", PRODUCTS[247]["img"], ""), ("Men", "shop.html?c=men", PRODUCTS[232]["img"], ""),
               ("Islamic", "shop.html?c=islamic", PRODUCTS[237]["img"], ""), ("Earrings", "shop.html?c=earrings", PRODUCTS[244]["img"], ""),
               ("Bracelets", "shop.html?c=bracelets", PRODUCTS[233]["img"], ""), ("Necklaces", "shop.html?c=necklaces", PRODUCTS[243]["img"], ""),
               ("Sale", "shop.html?c=sale", PRODUCTS[250]["img"], " sale")]
    by_off = sorted(PRODUCTS, key=lambda i: (-PRODUCTS[i]["off"], -i))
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
    story_json = json.dumps({"stories": stories, "looks": LOOKS}, ensure_ascii=False).replace("</", "<\\/")
    look_sale = sum(PRODUCTS[i]["price"] for i in LOOK)
    look_reg = sum(PRODUCTS[i]["regular"] for i in LOOK)
    spots = "".join(f'<button class="spot" type="button" style="left:{HOTSPOTS[pid][0]}%;top:{HOTSPOTS[pid][1]}%" data-spot="{pid}" aria-label="{e(PRODUCTS[pid]["name"])}">{n}</button>' for n, pid in enumerate(LOOK, 1))
    look_items = "".join(f'<li class="look-item" data-look="{pid}"><span class="num">{n}</span><img src="{A}{PRODUCTS[pid]["img"]}" alt="" width="60" height="60" loading="lazy"><h3><a href="{ctx.p(pid)}">{e(PRODUCTS[pid]["name"])}</a></h3><b>{rs(PRODUCTS[pid]["price"])}</b></li>' for n, pid in enumerate(LOOK, 1))
    reviews = [("A", "Customer name", "Real customer review goes here — product quality, delivery, packaging."),
               ("B", "Customer name", "Real customer review goes here — how the piece looks after a month."),
               ("C", "Customer name", "Real customer review goes here — WhatsApp feedback text."),
               ("D", "Customer name", "Real customer review goes here — gift for a friend, fast delivery."),
               ("E", "Customer name", "Real customer review goes here — Cash on Delivery experience.")]
    rv = lambda rows: "".join(f'<div class="review"><span class="av">{a}</span><div><b>{e(n)}</b><span class="stars" aria-label="5 stars">★★★★★</span><p>{e(t)}</p></div></div>' for a, n, t in rows)
    row_a, row_b = rv(reviews), rv(reviews[::-1])
    poster = lambda href, img, alt, t1, t2, cta: f'''<a class="poster reveal" href="{R}{href}"><img src="{A}{img}" alt="{alt}" width="800" height="1000" loading="lazy" decoding="async">
          <div class="poster-text"><span class="dash"></span><h3 class="display">{t1} <em>{t2}</em></h3><span>{cta} {I["arrow"]}</span></div></a>'''
    return f'''
    <nav class="circles" aria-label="Category stories"><div class="circles-row">{circ}</div></nav>
    <script type="application/json" id="genz-data">{story_json}</script>

    {hero_slider(R, A)}

    <section class="trust" aria-label="Why shop with us">
      <ul>
        <li>{I["truck"]}<strong>Free delivery</strong><span>All over Pakistan, {STORE["delivery_days"]}</span></li>
        <li>{I["cash"]}<strong>Cash on delivery</strong><span>Pay when it arrives</span></li>
        <li>{I["shield"]}<strong>Quality checked</strong><span>Every piece, before dispatch</span></li>
        <li>{I["return"]}<strong>{STORE["return_days"]}-day returns</strong><span>Unused, in original packaging</span></li>
      </ul>
    </section>

{_rail(ctx, "rail-new", "New arrivals", "Fresh drops, just landed.", NEW, "shop.html?c=new")}

    <section class="section" style="padding-top:0">
      <div class="wrap posters">
        {poster("shop.html?c=new", "img/generated/col-new.webp", "Model wearing the emerald pendant", "New", "arrival", "Shop now")}
        {poster("shop.html?c=men", "img/generated/col-men.webp", "Model wearing a silver rope chain and bracelet", "Men's", "collection", "Shop men")}
        {poster("shop.html?c=women", "img/generated/col-women.webp", "Model wearing onyx studs, pendant and bangle", "Women's", "collection", "Shop women")}
      </div>
    </section>

{_rail(ctx, "rail-men", "Men", "Stainless steel chains &amp; bracelets.", MEN, "shop.html?c=men", ' style="padding-top:0"')}

{_rail(ctx, "rail-women", "Women", "Pendants, studs &amp; bangles.", WOMEN, "shop.html?c=women", ' style="padding-top:0"')}

{look_builder(ctx)}

    <section class="section reviews">
      <h2 class="display reveal">Our customers love us</h2>
      <p class="sub">Real reviews from real customers</p>
      <div class="rev-row"><div class="rev-track">{row_a}{row_a}</div></div>
      <div class="rev-row"><div class="rev-track">{row_b}{row_b}</div></div>
      <span class="sample">Design sample — real customer reviews will be shown here.</span>
    </section>

    <section class="section band">
      <div class="wrap band-grid">
        <div class="reveal">
          <span class="dash"></span>
          <h2 class="display">Islamic <em>collection</em></h2>
          <p>Ayatul Kursi, Naad-e-Ali and Zulfiqar pendants, finely detailed in stainless steel.</p>
          <a class="btn btn-white" href="{R}shop.html?c=islamic">Shop Islamic {I["arrow"]}</a>
        </div>
        <div class="rail" id="rail-islamic">
{chr(10).join(card(i, ctx) for i in ISLAMIC)}
        </div>
      </div>
    </section>

    <section class="editorial">
      <img src="{A}img/generated/editorial.webp" alt="Man wearing silver chain bracelets" width="1600" height="900" loading="lazy" decoding="async">
      <div class="editorial-text reveal">
        <small>Stylish jewellery</small>
        <h2 class="display">Stack it.<br>Style it.</h2>
        <p>Chains and bracelets that go from campus to Eid. Built to last, priced for you.</p>
        <a class="btn btn-dark" href="{R}shop.html?c=bracelets">Shop bracelets {I["arrow"]}</a>
      </div>
    </section>
    <div class="editorial-strip"></div>

    <section class="section insta">
      <div class="wrap">
        <h2 class="display reveal">@genzjewellery_</h2>
        <p>Follow us for new drops, offers and styling ideas.</p>
        <div class="insta-links">
          <a class="btn btn-dark" href="{STORE["instagram"]}" rel="noopener">Instagram</a>
          <a class="btn btn-outline" href="{STORE["tiktok"]}" rel="noopener">TikTok</a>
          <a class="btn btn-outline" href="{STORE["facebook"]}" rel="noopener">Facebook</a>
        </div>
      </div>
    </section>'''
