"""Design A — "social" (pastel, Instagram/TikTok feel, Bricolage Grotesque). Was index-v2.html; lives at the site root."""
import json
from .common import PRODUCTS, STORE, I, e, rs

name = "social"
css = ["css/style.css", "css/pages.css"]
fonts = "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,700;12..96,800&display=swap"
theme_color = "#ffd9e2"
btn = {"primary": "btn btn-hot", "secondary": "btn btn-ghost", "accent": "btn btn-ink"}
use_lifestyle = True
about_img = "img/generated/hero-v2.webp"

NAV = [("New in", "shop.html?c=new"), ("Women", "shop.html?c=women"), ("Men", "shop.html?c=men"),
       ("Islamic", "shop.html?c=islamic"), ("Under 999", "shop.html?c=under999"), ("Earrings", "shop.html?c=earrings"),
       ("Sale", "shop.html?c=sale")]
HOT = {249, 243}


def card(pid, ctx, hot=False):
    p = PRODUCTS[pid]
    url = ctx.p(pid)
    hover = p["img2"] or (p["life"] if p["life"] else None)
    img2 = f'<img class="img-2" src="{ctx.img(hover)}" alt="" width="500" height="600" loading="lazy" decoding="async">' if hover else ""
    off = f'<span class="sticker">-{p["off"]}%</span>' if p["off"] else ""
    hotb = '<span class="sticker hot">HOT 🔥</span>' if (hot or pid in HOT) else ""
    reg = f'<del>{rs(p["regular"])}</del>' if p["off"] else ""
    return f'''<article class="card">
            <div class="card-media">
              <a class="card-img" href="{url}">
                <img src="{ctx.img(p["img"])}" alt="{e(p["name"])}" width="500" height="600" loading="lazy" decoding="async">
                {img2}
              </a>
              {off}{hotb}
              <button class="heart" type="button" data-wish="{pid}" aria-pressed="false" aria-label="Save {e(p["name"])} to wishlist">{I["heart"]}</button>
              <button class="quick" type="button" data-add="{pid}" aria-label="Add {e(p["name"])} to bag">{I["plus"]}</button>
            </div>
            <div class="card-body">
              <h3 class="card-title"><a href="{url}">{e(p["name"])}</a></h3>
              <p class="price"><ins>{rs(p["price"])}</ins>{reg}</p>
            </div>
          </article>'''


def logo(ctx):
    return f'<a class="logo" href="{ctx.R}index.html" aria-label="Gen Z Jewellery home"><span class="logo-top">GEN<em>Z</em></span><span class="logo-bottom">JEWELLERY</span></a>'


def header(ctx, page):
    R = ctx.R
    if page.get("minimal"):
        return f'''  <header class="header header-min">
    <div class="wrap header-row">
      <div class="header-left"><a class="hbtn" href="{R}cart.html">{I["left"]}<span>Bag</span></a></div>
      {logo(ctx)}
      <div class="header-right"><span class="secure">{I["lock"]}<span>Secure checkout</span></span></div>
    </div>
  </header>'''
    marquee = ["Cash on Delivery all over Pakistan", "Free delivery", f"{STORE['return_days']}-day returns", "New drops every week", "WhatsApp support"]
    track = "".join(f"<span>{m}</span>" for m in marquee) + "".join(f'<span aria-hidden="true">{m}</span>' for m in marquee)
    nav = "".join(f'<a href="{R}{h}">{n}</a>' for n, h in NAV[:4])
    return f'''  <div class="marquee" aria-label="Offers"><div class="marquee-track">{track}</div></div>

  <header class="header">
    <div class="wrap header-row">
      <div class="header-left">
        <button class="hbtn menu-toggle" type="button" aria-controls="menu" aria-expanded="false" data-open="menu">{I["menu"]}<span>Menu</span></button>
        <nav class="nav" aria-label="Main">{nav}</nav>
      </div>
      {logo(ctx)}
      <div class="header-right">
        <form class="search-bar desk-only" action="{R}shop.html" role="search">
          <label class="sr-only" for="q-desk">Search jewellery</label>
          {I["search"]}<input id="q-desk" name="q" type="search" placeholder="Search jewellery…" autocomplete="off">
        </form>
        <a class="hbtn desk-flex" href="{R}account.html">{I["user"]}<span>Account</span></a>
        <button class="hbtn" type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{I["bag"]}<span class="cart-count" data-bag-count data-count="0">0</span></span><span>Bag</span></button>
      </div>
    </div>
    <form class="search-bar mob wrap" action="{R}shop.html" role="search">
      <label class="sr-only" for="q-mob">Search jewellery</label>
      <span class="sb-inner">{I["search"]}<input id="q-mob" name="q" type="search" placeholder="Search chains, studs, bangles…" autocomplete="off"></span>
    </form>
  </header>'''


def footer(ctx, page):
    R = ctx.R
    if page.get("minimal"):
        return f'''  <footer class="footer footer-min"><div class="wrap footer-bottom">
    <span>© 2026 Gen Z Jewellery</span>
    <span><a href="{R}refund-policy.html">Refund policy</a> · <a href="{R}privacy-policy.html">Privacy</a> · <a href="https://wa.me/{STORE["wa"]}">WhatsApp {STORE["phone"]}</a></span>
  </div></footer>'''
    return f'''  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-about">
          {logo(ctx)}
          <p>Trendy, affordable jewellery for Gen Z, delivered all over Pakistan.</p>
        </div>
        <div><h3>Shop</h3><ul>
          <li><a href="{R}shop.html?c=new">New in</a></li><li><a href="{R}shop.html?c=women">Women</a></li>
          <li><a href="{R}shop.html?c=men">Men</a></li><li><a href="{R}shop.html?c=islamic">Islamic</a></li>
          <li><a href="{R}shop.html?c=sale">Sale</a></li></ul></div>
        <div><h3>Help</h3><ul>
          <li><a href="{R}track-order.html">Track order</a></li><li><a href="{R}refund-policy.html">Returns &amp; refunds</a></li>
          <li><a href="{R}privacy-policy.html">Privacy policy</a></li><li><a href="{R}contact.html">Contact us</a></li>
          <li><a href="{R}about.html">About us</a></li></ul></div>
        <div><h3>Say hi</h3><ul>
          <li><a href="tel:{STORE["phone_intl"]}">{STORE["phone"]}</a></li><li><a href="https://wa.me/{STORE["wa"]}">WhatsApp</a></li>
          <li><a href="mailto:{STORE["email"]}">Email us</a></li>
          <li><a href="{STORE["instagram"]}">Instagram</a></li><li><a href="{STORE["tiktok"]}">TikTok</a></li></ul></div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Gen Z Jewellery · {STORE["city"]}</span>
        <div class="pay"><span>Cash on Delivery</span><span>EasyPaisa</span></div>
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
        <button class="icon-btn" type="button" aria-label="Close story" data-close>{I["close"]}</button></div>
      <button class="sv-tap sv-prev" type="button" aria-label="Previous" data-sv="-1"></button>
      <button class="sv-tap sv-next" type="button" aria-label="Next" data-sv="1"></button>
      <div class="sv-foot">
        <h3 id="sv-name"></h3>
        <p id="sv-price"></p>
        <button class="btn btn-hot" type="button" id="sv-add">Add to bag</button>
        <div class="sv-links"><a id="sv-link" href="#">View details</a><a id="sv-all" href="#">See all</a></div>
      </div>
    </div>
  </div>
'''


def chrome(ctx, page):
    R = ctx.R
    cur = page.get("nav", "")
    def bn(key, href, icon, label):
        c = ' class="current" aria-current="page"' if cur == key else ""
        return f'<a{c} href="{R}{href}">{icon}{label}</a>'
    bottom = "" if page.get("minimal") else f'''  <nav class="bottom-nav" aria-label="Quick links">
    {bn("home", "index.html", I["home"], "Home")}
    {bn("shop", "shop.html", I["grid"], "Shop")}
    <a{' class="current" aria-current="page"' if cur == "wishlist" else ""} href="{R}wishlist.html"><span class="count-wrap">{I["heart"]}<span class="cart-count wish-count" data-wish-count data-count="0">0</span></span>Wishlist</a>
    {bn("account", "account.html", I["user"], "Account")}
    <button type="button" aria-controls="bag" aria-expanded="false" data-open="bag"><span class="count-wrap">{I["bag"]}<span class="cart-count" data-bag-count data-count="0">0</span></span>Bag</button>
  </nav>'''
    arrow = I["arrow"].replace("<svg", '<svg width="18" height="18"')
    menu_links = "".join(f'<li><a href="{R}{h}">{n} {arrow}</a></li>' for n, h in NAV)
    pill = "" if page.get("minimal") else f'''  <div class="bag-pill" id="bag-pill" aria-hidden="true"><span id="pill-text">0 items · Rs 0</span><a href="{R}checkout.html" tabindex="-1">Checkout →</a></div>'''
    return f'''{bottom}

  <div class="panel" id="menu" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <div class="sheet sheet-left" role="dialog" aria-modal="true" aria-label="Menu">
      <div class="sheet-head"><h2>Menu</h2><button class="icon-btn" type="button" aria-label="Close menu" data-close>{I["close"]}</button></div>
      <div class="menu-body">
        <ul>{menu_links}</ul>
        <div class="menu-help">Need help?<a href="https://wa.me/{STORE["wa"]}">WhatsApp: {STORE["phone"]}</a><a href="{R}track-order.html">Track your order</a><a href="{R}account.html">My account</a><a href="{R}wishlist.html">Wishlist</a></div>
      </div>
    </div>
  </div>

  <div class="panel" id="bag" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <aside class="sheet sheet-right" role="dialog" aria-modal="true" aria-label="Your bag">
      <div class="sheet-head"><h2>Your bag</h2><button class="icon-btn" type="button" aria-label="Close bag" data-close>{I["close"]}</button></div>
      <div class="bag-items" data-bag-items></div>
      <div class="bag-foot">
        <div class="subtotal"><span>Subtotal</span><b data-sum="subtotal">Rs 0</b></div>
        <p class="bag-note">Free delivery · Cash on Delivery available</p>
        <a class="btn btn-hot btn-block" href="{R}checkout.html">Checkout {I["arrow"]}</a>
        <a class="bag-view" href="{R}cart.html">View bag</a>
      </div>
    </aside>
  </div>

{story_panel(page)}
  <p class="sr-only" id="bag-status" aria-live="polite"></p>
{pill}
  <a class="wa" href="https://wa.me/{STORE["wa"]}" aria-label="Chat on WhatsApp" rel="noopener">{I["wa"]}</a>'''


# ------------------------------------------------------------------ Home
TRENDING = [249, 243, 240, 244, 247, 250, 242, 248]
MEN = [232, 230, 233, 231, 228, 229]
ISLAMIC = [237, 236, 234]
LOOK = [243, 244, 249]
HOTSPOTS = {243: (57, 51), 244: (70, 12), 249: (82, 61)}
REELS = [("reel-1", 240, "Emerald era"), ("reel-2", 232, "Chain check"), ("reel-3", 244, "Tiny but loud"), ("reel-4", 249, "Coffee + gold")]
IG = ["reel-1", "look", "reel-3", "reel-2", "hero-v2", "reel-4"]


def home(ctx):
    R, A = ctx.R, ctx.A
    under = sorted([p for p in PRODUCTS.values() if p["price"] < 1000], key=lambda p: p["price"])
    mid = [p for p in PRODUCTS.values() if 1000 <= p["price"] < 1500]
    by_off = sorted(PRODUCTS, key=lambda i: (-PRODUCTS[i]["off"], -i))
    stories_def = [
        ("new", "New in", "img/generated/hero-v2-thumb.webp", [250, 249, 248, 247, 246, 245]),
        ("women", "Women", PRODUCTS[247]["img"], [247, 240, 244, 242, 250, 248]),
        ("men", "Men", PRODUCTS[232]["img"], [232, 230, 233, 231, 228]),
        ("islamic", "Islamic", PRODUCTS[237]["img"], ISLAMIC),
        ("under999", "Under 999", PRODUCTS[246]["img"], [p["id"] for p in under][:6]),
        ("earrings", "Earrings", PRODUCTS[244]["img"], [244, 245]),
        ("sale", "Sale", PRODUCTS[250]["img"], by_off[:6]),
    ]
    stories = {k: {"label": l, "thumb": A + t, "items": items, "all": f"{R}shop.html?c={k}"} for k, l, t, items in stories_def}
    data = json.dumps({"stories": stories}, ensure_ascii=False).replace("</", "<\\/")
    story_btns = "".join(
        f'<button class="story" type="button" data-story="{k}" aria-label="View {e(l)} story"><span class="story-ring"><img src="{A}{t}" alt="" width="70" height="70" decoding="async"></span><span>{e(l)}</span></button>'
        for k, l, t, _ in stories_def)
    reels = "".join(f'''
          <article class="reel">
            <img src="{A}img/generated/{img}.webp" alt="{e(PRODUCTS[pid]["name"])} worn" width="540" height="960" loading="lazy" decoding="async">
            <div class="reel-top"><span>{e(cap)}</span><span class="play">{I["play"]}</span></div>
            <button class="reel-open" type="button" data-reel="{img}" data-pid="{pid}" aria-label="Open {e(cap)}"></button>
            <div class="reel-product">
              <img src="{A}{PRODUCTS[pid]["img"]}" alt="" width="40" height="40" loading="lazy">
              <div><small>{e(PRODUCTS[pid]["name"])}</small><b>{rs(PRODUCTS[pid]["price"])}</b></div>
              <button class="quick" style="position:static;width:34px;height:34px;box-shadow:none" type="button" data-add="{pid}" aria-label="Add {e(PRODUCTS[pid]["name"])} to bag">{I["plus"]}</button>
            </div>
          </article>''' for img, pid, cap in REELS)
    look_sale = sum(PRODUCTS[i]["price"] for i in LOOK)
    look_reg = sum(PRODUCTS[i]["regular"] for i in LOOK)
    spots = "".join(f'<button class="hotspot" type="button" style="left:{HOTSPOTS[pid][0]}%;top:{HOTSPOTS[pid][1]}%" data-spot="{pid}" aria-label="{e(PRODUCTS[pid]["name"])}">{n}</button>' for n, pid in enumerate(LOOK, 1))
    look_items = "".join(f'''<li class="look-item" data-look="{pid}">
              <span class="num">{n}</span>
              <img src="{A}{PRODUCTS[pid]["img"]}" alt="" width="56" height="56" loading="lazy">
              <h3><a href="{ctx.p(pid)}">{e(PRODUCTS[pid]["name"])}</a><b>{rs(PRODUCTS[pid]["price"])}</b></h3>
              <button class="quick look-add" type="button" data-add="{pid}" aria-label="Add {e(PRODUCTS[pid]["name"])} to bag">{I["plus"]}</button>
            </li>''' for n, pid in enumerate(LOOK, 1))
    isl = "".join(f'<a href="{ctx.p(pid)}"><img src="{A}{PRODUCTS[pid]["img"]}" alt="{e(PRODUCTS[pid]["name"])}" width="500" height="600" loading="lazy"><span>{e(PRODUCTS[pid]["name"])}<b>{rs(PRODUCTS[pid]["price"])}</b></span></a>' for pid in ISLAMIC)
    ig = "".join(f'<a href="{STORE["instagram"]}" rel="noopener" aria-label="Gen Z Jewellery on Instagram"><img src="{A}img/generated/{n}-sq.webp" alt="" width="300" height="300" loading="lazy" decoding="async"></a>' for n in IG)
    t_ic = lambda key: f'<span class="t-ic" aria-hidden="true">{I[key]}</span>'
    return f'''
    <script type="application/json" id="genz-data">{data}</script>
    <nav class="stories" aria-label="Category stories"><div class="stories-row">{story_btns}</div></nav>

    <section class="hero">
      <div class="wrap">
        <div class="hero-card">
          <div class="hero-copy">
            <span class="chip"><i></i> New drop is live</span>
            <h1>Glow up your<br><span class="rotator" aria-live="off"><span class="on">stack.</span><span>fit.</span><span>Eid look.</span><span>everyday.</span></span></h1>
            <p>Trendy jewellery from Rs 400. Order today, pay cash when it arrives.</p>
            <div class="hero-ctas">
              <a class="btn btn-hot" href="{R}shop.html?c=new">Shop the drop {I["arrow"]}</a>
              <a class="btn btn-ghost" href="#reels">{I["play"]} Watch reels</a>
            </div>
          </div>
          <div class="hero-media">
            <img src="{A}img/generated/hero-v2.webp" alt="Girl wearing a gold Roman numeral bangle and black onyx pendant" width="800" height="1000" fetchpriority="high">
            <div class="sticker-spin" aria-hidden="true">
              <svg viewBox="0 0 100 100"><defs><path id="c" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs><text font-size="10.5" font-weight="700" letter-spacing="2.2" fill="#17121a"><textPath href="#c">CASH ON DELIVERY • ALL PAKISTAN • </textPath></text></svg>
              <b>COD<br>✓</b>
            </div>
            <span class="float-tag" aria-hidden="true">-50%</span>
            <a class="float-card" href="{ctx.p(243)}">
              <img src="{A}{PRODUCTS[243]["img"]}" alt="" width="52" height="52">
              <span><small>{e(PRODUCTS[243]["name"])}</small><b>{rs(PRODUCTS[243]["price"])}</b></span>
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="reels">
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2>Watch &amp; shop</h2><p>See it on, then add it to your bag.</p></div>
          <a class="see-all" href="{STORE["tiktok"]}" rel="noopener">TikTok</a>
        </div>
        <div class="scroller reels">{reels}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2>Trending rn 🔥</h2><p>What everyone's adding to their bag.</p></div>
          <a class="see-all" href="{R}shop.html">See all</a>
        </div>
        <div class="scroller products">
{chr(10).join(card(i, ctx) for i in TRENDING)}
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="look reveal">
          <div class="look-media">
            <img src="{A}img/generated/look.webp" alt="Model wearing the onyx pendant, onyx studs and Roman numeral bangle" width="800" height="1000" loading="lazy" decoding="async">
            {spots}
          </div>
          <div class="look-list">
            <span class="chip">✦ Shop the look</span>
            <h2>The everyday gold set</h2>
            <p>Three pieces that go with everything. Add one, or the full look in one tap.</p>
            <ul class="look-items">{look_items}</ul>
            <div class="look-total"><span>Full look</span><span><s>{rs(look_reg)}</s><b>{rs(look_sale)}</b></span></div>
            <button class="btn btn-ink btn-block" type="button" data-add-many="{",".join(map(str, LOOK))}">Add full look to bag</button>
          </div>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:0">
      <div class="wrap">
        <div class="sec-head reveal"><div><h2>Shop by budget</h2></div></div>
        <div class="tiles reveal">
          <a class="tile tile-1" href="{R}shop.html?c=under999"><small>{len(under)} pieces</small><strong>Under<br>Rs 999</strong><span>Shop now →</span><img src="{A}{PRODUCTS[244]["img"]}" alt="" width="96" height="96" loading="lazy"></a>
          <a class="tile tile-2" href="{R}shop.html?c=all"><small>{len(mid)} pieces</small><strong>Rs 1000<br>– 1499</strong><span>Shop now →</span><img src="{A}{PRODUCTS[240]["img"]}" alt="" width="96" height="96" loading="lazy"></a>
          <a class="tile tile-3" href="{R}shop.html?c=sale"><small>Limited time</small><strong>Up to<br>60% off</strong><span>Grab the deals →</span><img src="{A}{PRODUCTS[250]["img"]}" alt="" width="120" height="120" loading="lazy"></a>
        </div>
      </div>
    </section>

    <section class="section dark">
      <div class="wrap">
        <div class="sec-head reveal">
          <div><h2>For the boys</h2><p>Stainless steel chains &amp; bracelets that don't fade.</p></div>
          <a class="see-all" href="{R}shop.html?c=men">Shop men</a>
        </div>
        <div class="scroller products">
{chr(10).join(card(i, ctx) for i in MEN)}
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
          <div class="isl-grid">{isl}</div>
        </div>
      </div>
    </section>

    <section class="section community">
      <div class="wrap">
        <h2 class="reveal">Tag us, get featured ✨</h2>
        <p>Post your Gen Z pieces with <b>@genzjewellery_</b> and you could be on our page.</p>
        <div class="ig-grid reveal">{ig}</div>
        <div class="socials">
          <a class="btn btn-ink" href="{STORE["instagram"]}" rel="noopener">Instagram</a>
          <a class="btn btn-ghost" href="{STORE["tiktok"]}" rel="noopener">TikTok</a>
          <a class="btn btn-ghost" href="{STORE["facebook"]}" rel="noopener">Facebook</a>
        </div>
      </div>
    </section>

    <section class="trust" aria-label="Why shop with us">
      <div class="wrap">
        <ul>
          <li>{t_ic("cash")}<strong>Cash on Delivery</strong>Pay when it arrives</li>
          <li>{t_ic("truck")}<strong>Free delivery</strong>All over Pakistan, {STORE["delivery_days"]}</li>
          <li>{t_ic("return")}<strong>{STORE["return_days"]}-day returns</strong>Unused, in original packaging</li>
          <li>{t_ic("wa")}<strong>WhatsApp us</strong>Real people, quick replies</li>
        </ul>
      </div>
    </section>'''
