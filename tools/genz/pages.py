"""Inner page bodies shared by both designs. Each function returns a dict:
title, desc, body (HTML inside <main>), head (extra <head> HTML), cls (body class)."""
import html as htmllib
import json
import re
from urllib.parse import quote
from .gift import gift_ui, SUM_ROW
from .urls import CATS as CAT_SLUG
from .common import (PRODUCTS, BY_NEWEST, FILTERS, FILTER_LABEL, STORE, PK_CITIES, I, e, rs, related, content)


def crumbs(ctx, items):
    parts = [f'<a href="{ctx.R}index.html">Home</a>']
    for label, href in items:
        parts.append(f'<a href="{href}">{e(label)}</a>' if href else f'<span aria-current="page">{e(label)}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + '</nav>'


def page_head(T, title, sub=None, kicker=None):
    k = f'<span class="pg-kicker">{e(kicker)}</span>' if kicker else ""
    s = f'<p class="pg-sub">{sub}</p>' if sub else ""
    return f'<header class="pg-head">{k}<h1 class="pg-title">{title}</h1>{s}</header>'


def trust_list(compact=False):
    items = [
        (I["cash"], "Cash on Delivery", "Pay when your order arrives"),
        (I["truck"], "Free delivery", f"All over Pakistan in {STORE['delivery_days']}"),
        (I["return"], f"{STORE['return_days']}-day returns", "Unused items in original packaging"),
        (I["wa"], "WhatsApp support", STORE["phone"]),
    ]
    cls = "trust-list compact" if compact else "trust-list"
    return f'<ul class="{cls}">' + "".join(
        f'<li><span class="tl-ic" aria-hidden="true">{ic}</span><span><strong>{t}</strong><small>{s}</small></span></li>'
        for ic, t, s in items) + '</ul>'


# ---------------------------------------------------------------- Shop
FILTER_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
               '<path d="M4 6h16M7 12h10M10 18h4"/></svg>')

# group, option key, label, sub label  (tests live in app.js: FILTER_TESTS)
FILTER_GROUPS = [
    ("disc", "Discount", "tiles", [("d60", "60%+", "and above"), ("d40", "40%", "up to 59%"), ("d20", "20%", "up to 39%"), ("d10", "10%", "up to 19%")]),
    ("price", "Price", "pills", [("p1", "Under Rs 1,000", ""), ("p2", "Rs 1,000 – 1,249", ""), ("p3", "Rs 1,250 – 1,499", ""), ("p4", "Rs 1,500+", "")]),
    ("cat", "Category", "cards", [("necklaces", "Necklaces", 243), ("chains", "Chains", 232), ("bracelets", "Bracelets", 250), ("bangles", "Bangles", 249),
                                  ("earrings", "Earrings", 244), ("gemstone", "Gemstone", 240), ("islamic", "Islamic", 237)]),
    ("who", "Shop for", "pills", [("women", "Women", ""), ("men", "Men", "")]),
    ("tone", "Colour", "swatch", [("gold", "Gold", ""), ("silver", "Silver", ""), ("leather", "Leather", "")]),
]


def filter_drawer(T, ctx):
    secs = []
    for gk, title, kind, opts in FILTER_GROUPS:
        btns = []
        for o in opts:
            key, label = o[0], o[1]
            base = f'class="fopt fopt-{kind}" type="button" data-fopt="{gk}:{key}" aria-pressed="false"'
            if kind == "tiles":
                big = f'<b class="fo-big">{e(label)}</b>' if gk == "disc" else f'<b class="fo-mid">{e(label)}</b>'
                btns.append(f'<button {base}>{big}<small>{e(o[2])}</small><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
            elif kind == "cards":
                btns.append(f'<button {base}><img src="{ctx.img(PRODUCTS[o[2]]["img"])}" alt="" width="44" height="44" loading="lazy">'
                            f'<span>{e(label)}</span><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
            elif kind == "swatch":
                btns.append(f'<button {base}><span class="fo-sw sw-{key}" aria-hidden="true"></span><span>{e(label)}</span><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
            else:
                btns.append(f'<button {base}><span>{e(label)}</span><i class="fo-n" data-fn="{gk}:{key}">0</i></button>')
        secs.append(f'''<details class="fsec" open><summary>{e(title)} {I["down"]}</summary>
          <div class="fopts fopts-{kind}">{"".join(btns)}</div></details>''')
    return f'''  <div class="panel" id="filters" aria-hidden="true">
    <div class="backdrop" data-close></div>
    <aside class="sheet sheet-right fdrawer" role="dialog" aria-modal="true" aria-label="Filter products">
      <div class="fd-head">
        <div><h2>Filter</h2><p><b data-fmatch>0</b> products match</p></div>
        <button class="fd-close" type="button" aria-label="Close filters" data-close>{I["close"]}</button>
      </div>
      <div class="fd-body">{"".join(secs)}</div>
      <div class="fd-foot">
        <button class="fd-clear" type="button" data-fclear>Clear all</button>
        <button class="{T.btn["primary"]} fd-show" type="button" data-close>Show&nbsp;<span data-fmatch>0</span>&nbsp;products</button>
      </div>
    </aside>
  </div>'''


CAT_LABEL = {"all": "All jewellery", "new": "New arrivals", "women": "Women's jewellery", "men": "Men's jewellery",
             "islamic": "Islamic jewellery", "necklaces": "Necklaces", "chains": "Chains", "bracelets": "Bracelets",
             "bangles": "Bangles", "earrings": "Earrings", "gemstone": "Stone jewellery", "under999": "Under Rs 1,000", "sale": "Sale"}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + '</script>'


def faq_ld(faq):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq]}) if faq else ""


def faq_html(faq):
    return "".join(f'<details><summary>{e(f["q"])}</summary><p>{e(f["a"])}</p></details>' for f in faq)


def seo_block(T, ctx, s, home=False):
    """SEO copy shown as cards (one per <h2> section), category links and a 2-column FAQ."""
    if not s:
        return ""
    body = s.get("body_html", "")
    parts = re.split(r"<h2>(.*?)</h2>", body)
    lead = parts[0].strip()
    secs = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]
    cards = "".join(
        f'<article class="seo-card"><span class="seo-num">{n:02d}</span><h3>{t}</h3>{c}</article>'
        for n, (t, c) in enumerate(secs, 1))
    title = s.get("h2") or ("About this collection" if not home else "About Gen Z Jewellery")
    cats = [("new", "New arrivals"), ("women", "Women"), ("men", "Men"), ("islamic", "Islamic"), ("necklaces", "Necklaces"),
            ("chains", "Chains"), ("bracelets", "Bracelets"), ("bangles", "Bangles"), ("earrings", "Earrings"),
            ("under999", "Under Rs 1,000"), ("sale", "Sale")]
    links = ('<div class="seo-links-wrap"><span class="seo-links-h">Shop by category</span><nav class="seo-links" aria-label="Shop by category">'
             + "".join(f'<a href="{ctx.R}shop.html?c={k}">{e(l)}</a>' for k, l in cats) + '</nav></div>')
    faq = s.get("faq", [])
    faq_html_ = (f'''<div class="seo-faq">
          <h2 class="pg-title sm">Frequently asked questions</h2>
          <div class="seo-faq-grid">{faq_html(faq)}</div>
        </div>''' if faq else "")
    return f'''
    <section class="seo-block">
      <div class="wrap">
        <header class="seo-head">
          <span class="pg-kicker">{"Gen Z Jewellery" if home else "Buying guide"}</span>
          <h2 class="pg-title">{e(title)}</h2>
          {f'<div class="seo-lead">{lead}</div>' if lead else ""}
        </header>
        <div class="seo-cards{" collapsed" if len(secs) > 2 else ""}" data-seo-cards>{cards}</div>
        {'<button class="seo-more" type="button" data-seo-more aria-expanded="false">Read more ↓</button>' if len(secs) > 2 else ""}
        {links}
        {faq_html_}
      </div>
    </section>'''


def home_ld(ctx, hs):
    org = {"@context": "https://schema.org", "@type": "OnlineStore", "name": STORE["name"], "url": ctx.abs_root,
           "telephone": STORE["phone_intl"], "email": STORE["email"],
           "address": {"@type": "PostalAddress", "addressLocality": "Karachi", "addressCountry": "PK"},
           "sameAs": [STORE["instagram"], STORE["tiktok"], STORE["facebook"]],
           "paymentAccepted": "Cash on Delivery, EasyPaisa", "currenciesAccepted": "PKR"}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": STORE["name"], "url": ctx.abs_root,
            "potentialAction": {"@type": "SearchAction", "target": ctx.abs_root + "shop/?q={search_term_string}",
                                "query-input": "required name=search_term_string"}}
    return ld(org) + "\n  " + ld(site) + "\n  " + faq_ld(hs.get("faq", []))


def shop(T, ctx, c=None, seo=None):
    seo = seo or {}
    key = c or "all"
    cards = []
    for rank, pid in enumerate(BY_NEWEST):
        p = PRODUCTS[pid]
        attrs = (f'data-id="{pid}" data-price="{p["price"]}" data-off="{p["off"]}" data-rank="{rank}" data-tone="{p["tone"]}" '
                 f'data-filters="{" ".join(p["filters"])}" data-name="{e(p["name"].lower())}"')
        cards.append(f'<div class="shop-item" {attrs}>{T.card(pid, ctx)}</div>')
    h1 = seo.get("h1") or CAT_LABEL.get(key, "All jewellery")
    intro = seo.get("intro") or "Trendy gold & silver-tone jewellery for Gen Z. Cash on Delivery all over Pakistan."
    crumb = [("Shop", f"{ctx.R}shop.html"), (h1, None)] if c else [("Shop", None)]
    page_url = ctx.abs_root + (CAT_SLUG.get(c, "shop/") if c else "shop/")
    ld_items = [{"@type": "ListItem", "position": i + 1, "url": ctx.abs_root + "product/" + PRODUCTS[pid]["slug"] + "/", "name": PRODUCTS[pid]["name"]}
                for i, pid in enumerate(BY_NEWEST)]
    head = (ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": h1, "url": page_url, "description": seo.get("meta", intro),
                "mainEntity": {"@type": "ItemList", "itemListElement": ld_items}})
            + "\n  " + ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": ctx.abs_root},
                {"@type": "ListItem", "position": 2, "name": "Shop", "item": ctx.abs_root + "shop/"}]
                + ([{"@type": "ListItem", "position": 3, "name": h1, "item": page_url}] if c else [])})
            + "\n  " + faq_ld(seo.get("faq", [])))
    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, crumb)}
    <header class="pg-head">
      <h1 class="pg-title" id="shop-title" data-h1="{e(h1)}">{e(h1)}</h1>
      <p class="pg-sub shop-intro">{e(intro)}</p>
      <p class="pg-sub"><span id="shop-count">{len(PRODUCTS)}</span> pieces · Cash on Delivery all over Pakistan</p>
    </header>
    <div class="shop-bar">
      <button class="filter-btn" type="button" aria-controls="filters" aria-expanded="false" data-open="filters">{FILTER_ICON} Filter <span class="fb-count" data-fcount hidden>0</span></button>
      <span class="shop-bar-gap"></span>
      <label class="sort"><span>Sort</span>
        <select id="shop-sort" aria-label="Sort products">
          <option value="featured">Newest first</option>
          <option value="price-asc">Price: low to high</option>
          <option value="price-desc">Price: high to low</option>
          <option value="off">Biggest discount</option>
        </select>
      </label>
    </div>
    <div class="active-filters" id="active-filters" hidden></div>
    <p class="search-note" id="search-note" hidden></p>
    <div class="shop-grid" id="shop-grid" data-preset="{key}">
{chr(10).join(cards)}
    </div>
    <div class="empty" id="shop-empty" hidden>
      <p><strong>No pieces found.</strong> Try removing a filter or another search.</p>
      <button class="{T.btn["secondary"]}" type="button" data-fclear>Clear filters</button>
    </div>
  </div>
{seo_block(T, ctx, seo)}
{filter_drawer(T, ctx)}'''
    title = seo.get("title") or (f"{h1} | Gen Z Jewellery" if c else "Shop all jewellery | Gen Z Jewellery")
    desc = seo.get("meta") or "Shop trendy gold & silver-tone necklaces, bracelets, earrings and Islamic pendants. Cash on delivery all over Pakistan."
    return dict(title=title, desc=desc, body=body, head=head, cls="page-shop")


# ---------------------------------------------------------------- Product
def product(T, ctx, pid, care=None):
    p = PRODUCTS[pid]
    gallery = [(ctx.img(p["img"]), p["name"])]
    labels = {"model": " worn by a model", "close": " worn, close-up"}
    for w in p["worn"]:
        gallery.append((ctx.img(w), p["name"] + labels["model" if w.endswith("-model.webp") else "close"]))
    if p["img2"]:
        gallery.append((ctx.img(p["img2"]), p["name"] + " — second view"))
    if p["life"] and getattr(T, "use_lifestyle", True):
        gallery.append((ctx.img(p["life"]), p["name"] + " worn"))
    thumbs = "".join(
        f'<button class="thumb{" on" if i == 0 else ""}" type="button" data-thumb="{i}" aria-label="Show image {i + 1} of {len(gallery)}"><img src="{src}" alt="" width="80" height="100" loading="lazy"></button>'
        for i, (src, _) in enumerate(gallery)) if len(gallery) > 1 else ""
    slides = "".join(
        f'<div class="g-slide"><img src="{src}" alt="{e(alt)}" width="800" height="1000"{" fetchpriority=" + chr(34) + "high" + chr(34) if i == 0 else " loading=" + chr(34) + "lazy" + chr(34)}></div>'
        for i, (src, alt) in enumerate(gallery))
    dots = "".join(f'<i{" class=" + chr(34) + "on" + chr(34) if i == 0 else ""}></i>' for i in range(len(gallery))) if len(gallery) > 1 else ""
    first_filter = next((k for k in ("women", "men", "islamic", "necklaces", "bracelets", "earrings") if k in p["filters"]), "all")
    cat_label = FILTER_LABEL.get(first_filter, "Shop")
    save = f'<span class="save">Save {rs(p["regular"] - p["price"])} ({p["off"]}%)</span>' if p["off"] else ""
    reg = f'<del>{rs(p["regular"])}</del>' if p["off"] else ""
    wa_text = f"Hi Gen Z! I want to order: {p['name']} ({rs(p['price'])})"
    wa_link = "https://wa.me/" + STORE["wa"] + "?text=" + quote(wa_text)
    rel = "".join(f'<div class="rel-item">{T.card(oid, ctx)}</div>' for oid in related(pid))
    tags = "".join(f'<a class="tag" href="{ctx.R}shop.html?c={k}">{e(FILTER_LABEL[k])}</a>' for k in p["filters"])

    short_plain = htmllib.unescape(re.sub(r"<[^>]+>", "", p["short"])).strip()
    ld = {
        "@context": "https://schema.org", "@type": "Product", "name": p["name"], "sku": p["sku"] or str(pid),
        "image": [ctx.abs_assets + p["img"]], "description": short_plain, "url": ctx.abs_root + "product/" + p["slug"] + ".html",
        "brand": {"@type": "Brand", "name": STORE["name"]},
        "offers": {"@type": "Offer", "priceCurrency": "PKR", "price": str(p["price"]),
                   "availability": "https://schema.org/InStock" if p["in_stock"] else "https://schema.org/OutOfStock",
                   "itemCondition": "https://schema.org/NewCondition"},
    }
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": ctx.abs_root},
        {"@type": "ListItem", "position": 2, "name": cat_label, "item": f"{ctx.abs_root}shop.html?c={first_filter}"},
        {"@type": "ListItem", "position": 3, "name": p["name"]}]}
    head = ('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
            '  <script type="application/ld+json">' + json.dumps(crumb_ld, ensure_ascii=False) + '</script>\n'
            f'  <meta property="og:type" content="product">\n  <meta property="og:title" content="{e(p["name"])}">\n'
            f'  <meta property="og:image" content="{ctx.abs_assets}{p["img"]}">\n'
            f'  <meta property="og:url" content="{ctx.abs_root}product/{p["slug"]}.html">\n'
            f'  <meta property="product:price:amount" content="{p["price"]}">\n  <meta property="product:price:currency" content="PKR">')

    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [(cat_label, f"{ctx.R}shop.html?c={first_filter}"), (p["name"], None)])}
    <div class="pdp" data-product="{pid}">
      <div class="gallery{"" if thumbs else " single"}">
        <div class="gallery-main">
          <div class="g-track" id="g-track" tabindex="0" aria-label="Product images, swipe for more">{slides}</div>
          {f'<div class="g-dots" aria-hidden="true">{dots}</div>' if dots else ""}
          {f'<span class="g-count" id="g-count">1 / {len(gallery)}</span>' if dots else ""}
          {f'<span class="pdp-off">-{p["off"]}%</span>' if p["off"] else ""}
          <button class="pdp-wish" type="button" data-wish="{pid}" aria-pressed="false" aria-label="Save to wishlist">{I["heart"]}</button>
        </div>
        {f'<div class="thumbs">{thumbs}</div>' if thumbs else ""}
      </div>
      <div class="pdp-info">
        <div class="tags">{tags}</div>
        <h1 class="pdp-title">{e(p["name"])}</h1>
        <p class="pdp-price"><ins>{rs(p["price"])}</ins>{reg}{save}</p>
        <div class="pdp-short">{p["short"]}</div>
        <p class="stock{" out" if not p["in_stock"] else ""}"><i></i>{"In stock — ready to ship" if p["in_stock"] else "Out of stock"}</p>
        <div class="buy-row">
          <div class="qty-lg" role="group" aria-label="Quantity">
            <button type="button" data-pqty="-1" aria-label="Decrease quantity">{I["minus"]}</button>
            <input id="pdp-qty" type="number" inputmode="numeric" min="1" max="9" value="1" aria-label="Quantity">
            <button type="button" data-pqty="1" aria-label="Increase quantity">{I["plus"]}</button>
          </div>
          <button class="{T.btn["primary"]} grow" type="button" data-add-pdp="{pid}">{I["bag"]} Add to bag</button>
        </div>
        <button class="{T.btn["secondary"]} btn-block" type="button" data-buy-now="{pid}">Buy now — Cash on Delivery</button>
        <a class="wa-order" href="{wa_link}" rel="noopener">{I["wa"]} Order on WhatsApp</a>
        {trust_list(compact=True)}
        <div class="acc">
          <details open><summary>Description {I["down"]}</summary><div class="acc-body">{p["desc"]}</div></details>
          <details><summary>Delivery &amp; payment {I["down"]}</summary><div class="acc-body">
            <p>Free delivery all over Pakistan. Orders reach you in {STORE["delivery_days"]}.</p>
            <p>Pay with Cash on Delivery when your order arrives, or with EasyPaisa.</p></div></details>
          {f'<details><summary>Care tips {I["down"]}</summary><div class="acc-body"><p>{e((care or {}).get(p["tone"] + "-tone" if p["tone"] in ("gold", "silver") else p["tone"], ""))}</p></div></details>' if (care or {}).get(p["tone"] + "-tone" if p["tone"] in ("gold", "silver") else p["tone"]) else ""}
          <details><summary>Returns &amp; exchange {I["down"]}</summary><div class="acc-body">
            <p>Not happy? Request a return within {STORE["return_days"]} days of delivery. The item must be unused, unworn and in its original packaging.</p>
            <p>Received a damaged or wrong item? Tell us within 48 hours with photos and we'll replace or refund it. <a href="{ctx.R}refund-policy.html">Read the full policy</a>.</p></div></details>
        </div>
        <p class="sku">SKU: {e(p["sku"] or pid)} · {", ".join(e(n) for n in p["cat_names"])}</p>
      </div>
    </div>

    <section class="rel">
      <h2 class="pg-title sm">You may also like</h2>
      <div class="rel-scroll">{rel}</div>
    </section>
  </div>
  <div class="sticky-buy" id="sticky-buy" aria-hidden="true">
    <img src="{ctx.img(p["img"])}" alt="" width="44" height="44">
    <span><small>{e(p["name"])}</small><b>{rs(p["price"])}</b></span>
    <button class="{T.btn["primary"]}" type="button" data-add-pdp="{pid}" tabindex="-1">Add to bag</button>
  </div>'''
    return dict(title=f'{p["name"]} | {rs(p["price"])} | Gen Z Jewellery', desc=short_plain[:155], body=body, head=head, cls="page-product")


# ---------------------------------------------------------------- Cart
def cart(T, ctx):
    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [("Bag", None)])}
    {page_head(T, "Your bag")}
    <div class="cart-layout" id="cart-page">
      <div class="cart-main">
        <div class="cart-items" id="cart-items"></div>
        {gift_ui(ctx, "cg")}
      </div>
      <aside class="summary" id="cart-summary">
        <h2 class="sum-title">Order summary</h2>
        <div class="sum-row"><span>Subtotal</span><b data-sum="subtotal">Rs 0</b></div>
        <div class="sum-row"><span>Delivery</span><b data-sum="delivery">Free</b></div>
        {SUM_ROW}
        <div class="sum-row save-row" data-sum-row="saved" hidden><span>You save</span><b data-sum="saved"></b></div>
        <div class="sum-total"><span>Total</span><b data-sum="total">Rs 0</b></div>
        <a class="{T.btn["primary"]} btn-block" href="checkout.html">Checkout {I["arrow"]}</a>
        <a class="cont" href="shop.html">or continue shopping</a>
        {trust_list(compact=True)}
      </aside>
    </div>
    <div class="empty big" id="cart-empty" hidden>
      <span class="empty-ic">{I["bag"]}</span>
      <h2>Your bag is empty</h2>
      <p>Find something you'll love — new pieces from Rs 400.</p>
      <a class="{T.btn["primary"]}" href="shop.html">Start shopping</a>
    </div>
    <section class="rel">
      <h2 class="pg-title sm">Trending now</h2>
      <div class="rel-scroll">{"".join(f'<div class="rel-item">{T.card(pid, ctx)}</div>' for pid in [249, 243, 240, 244, 232, 247])}</div>
    </section>
  </div>'''
    return dict(title="Your bag | Gen Z Jewellery", desc="Review your bag and check out with Cash on Delivery.", body=body, cls="page-cart")


# ---------------------------------------------------------------- Checkout
def checkout(T, ctx):
    cities = "".join(f'<option value="{e(c)}">' for c in PK_CITIES)
    body = f'''
  <div class="wrap pg narrow-top">
    {crumbs(ctx, [("Bag", "cart.html"), ("Checkout", None)])}
    {page_head(T, "Checkout", f'{I["lock"]} Secure checkout · No account needed')}
    <details class="co-mobile-sum" id="co-mobile-sum">
      <summary><span>{I["bag"]} Show order summary {I["down"]}</span><b data-sum="total">Rs 0</b></summary>
      <div class="co-lines" data-co-lines></div>
    </details>
    <div class="co-layout">
      <form class="co-form" id="co-form" novalidate>
        <section class="co-sec">
          <h2><span class="num">1</span> Contact</h2>
          <div class="field">
            <label for="co-phone">Mobile number <i>*</i></label>
            <input id="co-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="03XX XXXXXXX" required pattern="^(\\+92|0092|0)?3[0-9]{{2}}[ -]?[0-9]{{7}}$">
            <small class="hint">We'll use this to confirm and deliver your order.</small>
            <small class="err" data-err="phone">Enter a valid Pakistani mobile number, e.g. 0335 3210988.</small>
          </div>
          <div class="field">
            <label for="co-email">Email <span class="opt">(optional, for your receipt)</span></label>
            <input id="co-email" name="email" type="email" autocomplete="email" placeholder="you@example.com">
            <small class="err" data-err="email">Enter a valid email or leave it empty.</small>
          </div>
        </section>
        <section class="co-sec">
          <h2><span class="num">2</span> Delivery address</h2>
          <div class="field">
            <label for="co-name">Full name <i>*</i></label>
            <input id="co-name" name="name" type="text" autocomplete="name" required minlength="3">
            <small class="err" data-err="name">Please enter your full name.</small>
          </div>
          <div class="field">
            <label for="co-city">City <i>*</i></label>
            <input id="co-city" name="city" type="text" list="pk-cities" autocomplete="address-level2" required placeholder="Start typing your city">
            <datalist id="pk-cities">{cities}</datalist>
            <small class="err" data-err="city">Please enter your city.</small>
          </div>
          <div class="field">
            <label for="co-address">Full address <i>*</i></label>
            <textarea id="co-address" name="address" rows="2" autocomplete="street-address" required minlength="8" placeholder="House no., street, area, nearby landmark"></textarea>
            <small class="err" data-err="address">Please enter your complete address.</small>
          </div>
          <div class="field">
            <label for="co-notes">Order notes <span class="opt">(optional)</span></label>
            <input id="co-notes" name="notes" type="text" placeholder="e.g. call before delivery, gift wrap">
          </div>
        </section>
        <div class="co-sec">{gift_ui(ctx, "kg", numbered=3)}</div>
        <section class="co-sec">
          <h2><span class="num">4</span> Payment</h2>
          <div class="pay-opts" role="radiogroup" aria-label="Payment method">
            <label class="pay-opt"><input type="radio" name="payment" value="cod" checked>
              <span class="po-box"><span class="po-ic po-cod">{I["cod"]}</span><span><strong>Cash on Delivery</strong><small>Pay in cash when your order arrives</small></span></span></label>
            <label class="pay-opt"><input type="radio" name="payment" value="easypaisa">
              <span class="po-box"><span class="po-ic po-ep">{I["mwallet"]}</span><span><strong>EasyPaisa</strong><small>Pay from your EasyPaisa account</small></span></span></label>
          </div>
        </section>
        <button class="{T.btn["primary"]} btn-block place" type="submit" id="place-order">Place order · <span data-sum="total">Rs 0</span></button>
        <p class="co-legal">By placing your order you agree to our <a href="refund-policy.html">refund policy</a> and <a href="privacy-policy.html">privacy policy</a>.</p>
      </form>
      <aside class="summary co-summary">
        <h2 class="sum-title">Your order</h2>
        <div class="co-lines" data-co-lines></div>
        <div class="sum-row"><span>Subtotal</span><b data-sum="subtotal">Rs 0</b></div>
        <div class="sum-row"><span>Delivery</span><b data-sum="delivery">Free</b></div>
        {SUM_ROW}
        <div class="sum-row save-row" data-sum-row="saved" hidden><span>You save</span><b data-sum="saved"></b></div>
        <div class="sum-total"><span>Total</span><b data-sum="total">Rs 0</b></div>
        {trust_list(compact=True)}
      </aside>
    </div>
    <div class="empty big" id="co-empty" hidden>
      <span class="empty-ic">{I["bag"]}</span>
      <h2>Your bag is empty</h2>
      <p>Add something to your bag to check out.</p>
      <a class="{T.btn["primary"]}" href="shop.html">Shop jewellery</a>
    </div>
  </div>'''
    return dict(title="Checkout | Gen Z Jewellery", desc="Fast checkout with Cash on Delivery.", body=body, cls="page-checkout", minimal=True)


# ---------------------------------------------------------------- Thank you
def thank_you(T, ctx):
    printer = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
               '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/></svg>')
    body = f'''
  <div class="wrap pg">
    <div class="ty" id="ty">
      <div class="ty-hero no-print">
        <span class="ty-ic">{I["check"]}</span>
        <h1 class="pg-title">Thank you<span id="ty-name"></span>!</h1>
        <p class="pg-sub">Your order has been placed. We'll keep you posted on <b id="ty-phone-top">your phone</b>.</p>
        <div class="ty-actions">
          <button class="{T.btn["primary"]}" type="button" data-print>{printer} Print / Save as PDF</button>
          <a class="{T.btn["secondary"]}" href="shop.html">Continue shopping</a>
        </div>
      </div>

      <article class="receipt" id="receipt" aria-label="Order receipt">
        <header class="rc-head">
          <div class="rc-brand"><span class="rc-logo">GEN <b>Z</b></span><small>JEWELLERY</small></div>
          <div class="rc-meta">
            <span class="rc-tag">Order receipt</span>
            <b id="ty-number">#—</b>
            <small id="ty-date">—</small>
          </div>
        </header>

        <div class="rc-status no-print-hide">
          <span class="rc-dot"></span> <b>Order placed</b> · <span id="ty-pay-status">Pay cash when your order arrives</span>
        </div>

        <div class="rc-grid">
          <section><h3>Deliver to</h3>
            <p><b id="ty-cust">—</b><br><span id="ty-addr">—</span><br><span id="ty-phone">—</span><span id="ty-email-wrap" hidden><br><span id="ty-email"></span></span></p>
            <p class="rc-notes" id="ty-notes-wrap" hidden><small>Notes:</small> <span id="ty-notes"></span></p>
          </section>
          <section><h3>Payment</h3>
            <p><b id="ty-pay">Cash on Delivery</b><br><span id="ty-pay-note">Pay in cash when your order arrives</span></p>
            <h3>Delivery</h3>
            <p>Free delivery · {STORE["delivery_days"]}</p>
          </section>
        </div>

        <section class="rc-items">
          <h3>Items</h3>
          <div id="ty-items"></div>
        </section>

        <section class="rc-gift" id="ty-gift-wrap" hidden>
          <h3>Gift</h3>
          <p id="ty-gift-pack"></p>
          <div class="gn-card rc-card" id="ty-card" hidden>
            <span class="gn-to">To <b id="ty-card-to">…</b></span>
            <p id="ty-card-note"></p>
            <span class="gn-from">— <b id="ty-card-from">…</b></span>
          </div>
        </section>

        <section class="rc-totals">
          <div><span>Subtotal</span><b id="ty-sub">Rs 0</b></div>
          <div><span>Delivery</span><b>Free</b></div>
          <div id="ty-giftrow" hidden><span id="ty-giftrow-label">Gift packaging</span><b id="ty-giftrow-val"></b></div>
          <div class="rc-save" id="ty-saverow" hidden><span>You saved</span><b id="ty-saved"></b></div>
          <div class="rc-total"><span>Total <small id="ty-total-note">to pay on delivery</small></span><b id="ty-total">Rs 0</b></div>
        </section>

        <footer class="rc-foot">
          <p>Questions about your order? WhatsApp <b>{STORE["phone"]}</b> or email <b>{STORE["email"]}</b>.</p>
          <p>Returns accepted within {STORE["return_days"]} days of delivery for unused items in original packaging.</p>
        </footer>
      </article>

      <ol class="ty-steps no-print">
        <li><b>Order placed</b><span>We've received your order.</span></li>
        <li><b>Packed with care</b><span>Quality-checked and packed for delivery.</span></li>
        <li><b>On its way</b><span>Delivered to your door in {STORE["delivery_days"]}.</span></li>
      </ol>
      <div class="ty-actions no-print">
        <a class="{T.btn["secondary"]}" href="https://wa.me/{STORE["wa"]}" rel="noopener">{I["wa"]} Questions? WhatsApp us</a>
        <a class="{T.btn["secondary"]}" href="track-order.html">Track order</a>
      </div>
      <p class="demo-note no-print">Prototype: this order is saved only in your browser. Real orders will go to WooCommerce.</p>
    </div>
  </div>'''
    return dict(title="Order placed | Gen Z Jewellery", desc="Thank you for your order.", body=body, cls="page-thanks", noindex=True)


# ---------------------------------------------------------------- Wishlist
def wishlist(T, ctx):
    cards = "".join(f'<div class="shop-item" data-wish-item="{pid}" hidden>{T.card(pid, ctx)}</div>' for pid in BY_NEWEST)
    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [("Wishlist", None)])}
    {page_head(T, "Wishlist", "Pieces you saved. Tap the heart on any product to add it here.")}
    <div class="shop-grid" id="wish-grid">{cards}</div>
    <div class="empty big" id="wish-empty" hidden>
      <span class="empty-ic">{I["heart"]}</span>
      <h2>No saved pieces yet</h2>
      <p>Tap the heart on anything you like and it will show up here.</p>
      <a class="{T.btn["primary"]}" href="shop.html">Browse jewellery</a>
    </div>
  </div>'''
    return dict(title="Wishlist | Gen Z Jewellery", desc="Your saved pieces.", body=body, cls="page-wishlist", noindex=True)


# ---------------------------------------------------------------- Account
def account(T, ctx):
    eye = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>')
    visual = getattr(T, "account_img", "img/generated/col-women.webp")

    def pw(fid, ac):
        return (f'<div class="pw-wrap"><input id="{fid}" type="password" autocomplete="{ac}" required minlength="6">'
                f'<button class="pw-eye" type="button" data-pw-toggle="{fid}" aria-label="Show password" aria-pressed="false">{eye}</button></div>')

    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [("My account", None)])}
    <h1 class="sr-only">My account</h1>

    <section class="acct" id="acct-auth">
      <div class="acct-visual">
        <img src="{ctx.img(visual)}" alt="" width="800" height="1000" loading="lazy">
        <div class="acct-visual-text">
          <span class="pg-kicker">Gen Z club</span>
          <h2 class="pg-title">Your jewellery, your account.</h2>
          <ul class="ticks light">
            <li>{I["check"]} Track every order in one place</li>
            <li>{I["check"]} Faster checkout, address saved</li>
            <li>{I["check"]} Wishlist on all your devices</li>
            <li>{I["check"]} First to know about new drops</li>
          </ul>
        </div>
      </div>

      <div class="acct-card">
        <div class="tabs" role="tablist">
          <button class="tab on" type="button" role="tab" aria-selected="true" aria-controls="tab-login" id="t-login" data-tab="login">Log in</button>
          <button class="tab" type="button" role="tab" aria-selected="false" aria-controls="tab-register" id="t-register" data-tab="register">Create account</button>
        </div>

        <form class="tab-panel" id="tab-login" role="tabpanel" aria-labelledby="t-login" data-acct-form="login" novalidate>
          <h2 class="acct-h">Welcome back 👋</h2>
          <p class="acct-sub">Log in with the mobile number you order with.</p>
          <div class="field"><label for="l-user">Mobile number or email</label><input id="l-user" type="text" autocomplete="username" placeholder="03XX XXXXXXX" required></div>
          <div class="field"><label for="l-pass">Password</label>{pw("l-pass", "current-password")}</div>
          <div class="acct-row">
            <label class="chk"><input type="checkbox" checked> Keep me logged in</label>
            <button class="link-btn" type="button" data-forgot>Forgot password?</button>
          </div>
          <button class="{T.btn["primary"]} btn-block" type="submit">Log in</button>
          <p class="acct-err" data-acct-err hidden></p>
        </form>

        <form class="tab-panel" id="tab-register" role="tabpanel" aria-labelledby="t-register" data-acct-form="register" novalidate hidden>
          <h2 class="acct-h">Join Gen Z ✨</h2>
          <p class="acct-sub">Takes 20 seconds. No spam, promise.</p>
          <div class="field"><label for="r-name">Full name</label><input id="r-name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="r-phone">Mobile number</label><input id="r-phone" type="tel" autocomplete="tel" placeholder="03XX XXXXXXX" required></div>
          <div class="field"><label for="r-email">Email <span class="opt">(optional)</span></label><input id="r-email" type="email" autocomplete="email"></div>
          <div class="field"><label for="r-pass">Password <span class="opt">(6+ characters)</span></label>{pw("r-pass", "new-password")}</div>
          <button class="{T.btn["primary"]} btn-block" type="submit">Create account</button>
          <p class="acct-err" data-acct-err hidden></p>
        </form>

        <div class="acct-or"><span>or</span></div>
        <a class="wa-order" href="https://wa.me/{STORE["wa"]}" rel="noopener">{I["wa"]} Need help? WhatsApp us</a>
        <p class="acct-guest">Just want to order? <a href="shop.html">Check out as a guest</a> — no account needed.</p>
        <p class="notice" data-demo-notice hidden></p>
      </div>
    </section>

    <section class="my-dash" id="acct-dash" hidden>
      <div class="dash-head">
        <div><span class="pg-kicker">My account</span><h2 class="pg-title">Hi, <span data-user-name>there</span>!</h2>
          <p class="pg-sub" data-user-phone></p></div>
        <button class="{T.btn["secondary"]}" type="button" data-logout>Log out</button>
      </div>
      <div class="dash-grid">
        <div class="dash-card dash-orders">
          <h3>{I["box"]} Recent order</h3>
          <div data-dash-order><p class="muted">No orders yet. <a href="shop.html">Start shopping</a></p></div>
        </div>
        <a class="dash-card dash-link" href="wishlist.html"><h3>{I["heart"]} Wishlist</h3><p><b data-dash-wish>0</b> saved pieces</p><span class="dash-go">View {I["arrow"]}</span></a>
        <a class="dash-card dash-link" href="cart.html"><h3>{I["bag"]} Bag</h3><p><b data-dash-bag>0</b> <span data-dash-bag-word>items</span> waiting</p><span class="dash-go">Checkout {I["arrow"]}</span></a>
        <div class="dash-card"><h3>{I["pin"]} Saved address</h3><p data-dash-addr class="muted">Your address will be saved after your first order.</p></div>
        <a class="dash-card dash-link" href="track-order.html"><h3>{I["truck"]} Track an order</h3><p>Check where your parcel is.</p><span class="dash-go">Track {I["arrow"]}</span></a>
        <a class="dash-card dash-link" href="https://wa.me/{STORE["wa"]}" rel="noopener"><h3>{I["wa"]} Help</h3><p>Chat with us on WhatsApp.</p><span class="dash-go">{STORE["phone"]} {I["arrow"]}</span></a>
      </div>
      <p class="demo-note">Prototype: this account lives only in your browser. Real accounts will use WooCommerce.</p>
    </section>
  </div>'''
    return dict(title="My account | Gen Z Jewellery", desc="Log in or create an account.", body=body, cls="page-account", noindex=True)


# ---------------------------------------------------------------- Track order
def track(T, ctx):
    faq = content("track-faq.html") or ""
    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [("Track order", None)])}
    {page_head(T, "Track your order", "Enter the order number from your confirmation and the phone number you ordered with.")}
    <div class="track">
      <form class="track-form" id="track-form" novalidate>
        <div class="field"><label for="t-order">Order number</label><input id="t-order" type="text" placeholder="e.g. 1042" required></div>
        <div class="field"><label for="t-phone">Phone or email</label><input id="t-phone" type="text" placeholder="03XX XXXXXXX" required></div>
        <button class="{T.btn["primary"]} btn-block" type="submit">Track order</button>
        <p class="notice" id="track-result" hidden></p>
      </form>
      <div class="track-help">
        <h2 class="pg-title sm">Need help with an order?</h2>
        <p>Message us on WhatsApp with your order number and we'll update you.</p>
        <a class="wa-order" href="https://wa.me/{STORE["wa"]}" rel="noopener">{I["wa"]} WhatsApp {STORE["phone"]}</a>
      </div>
    </div>
    {f'<section class="faq"><h2 class="pg-title sm">Questions</h2>{faq}</section>' if faq else ""}
  </div>'''
    return dict(title="Track your order | Gen Z Jewellery", desc="Track your Gen Z Jewellery order.", body=body, cls="page-track")


# ---------------------------------------------------------------- Contact
def contact(T, ctx):
    info = content("contact.html") or ""
    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [("Contact", None)])}
    {page_head(T, "Contact us", "Questions about an order, a product or a gift? We're happy to help.")}
    <div class="contact">
      <div class="contact-info">
        <a class="contact-wa" href="https://wa.me/{STORE["wa"]}" rel="noopener">
          <span class="cw-ic">{I["wa"]}</span><span><strong>Chat on WhatsApp</strong><small>Fastest way to reach us · {STORE["phone"]}</small></span>{I["arrow"]}
        </a>
        <div class="prose">{info}</div>
        <div class="socials-row">
          <a class="{T.btn["secondary"]}" href="{STORE["instagram"]}" rel="noopener">Instagram</a>
          <a class="{T.btn["secondary"]}" href="{STORE["tiktok"]}" rel="noopener">TikTok</a>
          <a class="{T.btn["secondary"]}" href="{STORE["facebook"]}" rel="noopener">Facebook</a>
        </div>
      </div>
      <form class="contact-form" id="contact-form" novalidate>
        <h2 class="pg-title sm">Send a message</h2>
        <div class="field"><label for="c-name">Name</label><input id="c-name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="c-phone">Phone <span class="opt">(optional)</span></label><input id="c-phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" rows="4" required></textarea></div>
        <button class="{T.btn["primary"]} btn-block" type="submit">{I["wa"]} Send on WhatsApp</button>
        <small class="hint">Opens WhatsApp with your message ready to send.</small>
      </form>
    </div>
  </div>'''
    return dict(title="Contact us | Gen Z Jewellery", desc="Contact Gen Z Jewellery on WhatsApp, phone or email.", body=body, cls="page-contact")


# ---------------------------------------------------------------- About
def about(T, ctx):
    text = content("about.html") or ""
    body = f'''
  <div class="about-hero">
    <img src="{ctx.img(getattr(T, "about_img", "img/generated/look.webp"))}" alt="Model wearing Gen Z jewellery" width="800" height="1000">
    <div class="about-hero-text wrap">
      <span class="pg-kicker">Our story</span>
      <h1 class="pg-title">Jewellery for a new generation</h1>
    </div>
  </div>
  <div class="wrap pg">
    <div class="prose wide">{text}</div>
    <div class="about-cta">
      <a class="{T.btn["primary"]}" href="shop.html">Shop the collection {I["arrow"]}</a>
    </div>
  </div>'''
    return dict(title="About us | Gen Z Jewellery", desc="Gen Z Jewellery: affordable, trendy jewellery from Karachi, delivered all over Pakistan.", body=body, cls="page-about")


# ---------------------------------------------------------------- Policies
def policy(T, ctx, slug, title, file):
    text = content(file) or "<p>Content coming soon.</p>"
    body = f'''
  <div class="wrap pg">
    {crumbs(ctx, [(title, None)])}
    {page_head(T, title)}
    <div class="prose">{text}</div>
    <div class="policy-help">
      <p>Questions? <a href="https://wa.me/{STORE["wa"]}" rel="noopener">WhatsApp us</a> or email <a href="mailto:{STORE["email"]}">{STORE["email"]}</a>.</p>
    </div>
  </div>'''
    return dict(title=f"{title} | Gen Z Jewellery", desc=f"{title} for Gen Z Jewellery.", body=body, cls="page-policy")


# ---------------------------------------------------------------- 404
def not_found(T, ctx):
    body = f'''
  <div class="wrap pg">
    <div class="nf">
      <span class="nf-big">404</span>
      <h1 class="pg-title">This page wandered off</h1>
      <p>The page you're looking for doesn't exist. Let's get you back to the good stuff.</p>
      <div class="ty-actions">
        <a class="{T.btn["primary"]}" href="{ctx.R}shop.html">Shop jewellery</a>
        <a class="{T.btn["secondary"]}" href="{ctx.R}index.html">Go home</a>
      </div>
    </div>
  </div>'''
    return dict(title="Page not found | Gen Z Jewellery", desc="Page not found.", body=body, cls="page-404", noindex=True)
