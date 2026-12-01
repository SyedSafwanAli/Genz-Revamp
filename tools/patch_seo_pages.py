"""One-off: category landing pages + SEO blocks + structured data (run from repo root)."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:80])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

P = "tools/genz/pages.py"
s = open(P, encoding="utf-8").read()
a = s.index("def shop(T, ctx):")
b = s.index("# ---------------------------------------------------------------- Product")
NEW = '''CAT_LABEL = {"all": "All jewellery", "new": "New arrivals", "women": "Women's jewellery", "men": "Men's jewellery",
             "islamic": "Islamic jewellery", "necklaces": "Necklaces", "chains": "Chains", "bracelets": "Bracelets",
             "bangles": "Bangles", "earrings": "Earrings", "gemstone": "Stone jewellery", "under999": "Under Rs 1,000", "sale": "Sale"}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\\\/") + '</script>'


def faq_ld(faq):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in faq]}) if faq else ""


def faq_html(faq):
    return "".join(f'<details><summary>{e(f["q"])}</summary><p>{e(f["a"])}</p></details>' for f in faq)


def seo_block(T, ctx, s, home=False):
    """Readable SEO copy + FAQ under the products (or at the end of the home page)."""
    if not s:
        return ""
    links = ""
    if home:
        cats = [("new", "New arrivals"), ("women", "Women"), ("men", "Men"), ("islamic", "Islamic"), ("necklaces", "Necklaces"),
                ("chains", "Chains"), ("bracelets", "Bracelets"), ("bangles", "Bangles"), ("earrings", "Earrings"), ("under999", "Under Rs 1,000"), ("sale", "Sale")]
        links = '<nav class="seo-links" aria-label="Shop by category">' + "".join(
            f'<a href="{ctx.R}shop.html?c={k}">{e(l)}</a>' for k, l in cats) + '</nav>'
    h2 = f'<h2 class="pg-title sm">{e(s["h2"])}</h2>' if s.get("h2") else ""
    faq = f'<div class="seo-faq"><h2 class="pg-title sm">Frequently asked questions</h2>{faq_html(s.get("faq", []))}</div>' if s.get("faq") else ""
    return f\'\'\'
    <section class="seo-block">
      <div class="wrap">
        <div class="seo-grid">
          <div class="seo-text prose">{h2}{s.get("body_html", "")}{links}</div>
          {faq}
        </div>
      </div>
    </section>\'\'\'


def home_ld(ctx, hs):
    org = {"@context": "https://schema.org", "@type": "OnlineStore", "name": STORE["name"], "url": ctx.abs_root,
           "telephone": STORE["phone_intl"], "email": STORE["email"],
           "address": {"@type": "PostalAddress", "addressLocality": "Karachi", "addressCountry": "PK"},
           "sameAs": [STORE["instagram"], STORE["tiktok"], STORE["facebook"]],
           "paymentAccepted": "Cash on Delivery, EasyPaisa", "currenciesAccepted": "PKR"}
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": STORE["name"], "url": ctx.abs_root,
            "potentialAction": {"@type": "SearchAction", "target": ctx.abs_root + "shop/?q={search_term_string}",
                                "query-input": "required name=search_term_string"}}
    return ld(org) + "\\n  " + ld(site) + "\\n  " + faq_ld(hs.get("faq", []))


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
            + "\\n  " + ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": ctx.abs_root},
                {"@type": "ListItem", "position": 2, "name": "Shop", "item": ctx.abs_root + "shop/"}]
                + ([{"@type": "ListItem", "position": 3, "name": h1, "item": page_url}] if c else [])})
            + "\\n  " + faq_ld(seo.get("faq", [])))
    body = f\'\'\'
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
{filter_drawer(T, ctx)}\'\'\'
    title = seo.get("title") or (f"{h1} | Gen Z Jewellery" if c else "Shop all jewellery | Gen Z Jewellery")
    desc = seo.get("meta") or "Shop trendy gold & silver-tone necklaces, bracelets, earrings and Islamic pendants. Cash on delivery all over Pakistan."
    return dict(title=title, desc=desc, body=body, head=head, cls="page-shop")


'''
s = s[:a] + NEW + s[b:]
s = s.replace("from .common import (PRODUCTS,", "from .urls import CATS as CAT_SLUG\nfrom .common import (PRODUCTS,", 1)
open(P, "w", encoding="utf-8", newline="\n").write(s)

# product: care tips accordion
sub(P, '''def product(T, ctx, pid):''', '''def product(T, ctx, pid, care=None):''')
sub(P, '''          <details><summary>Returns &amp; exchange {I["down"]}</summary>''', '''          {f'<details><summary>Care tips {I["down"]}</summary><div class="acc-body"><p>{e((care or {}).get(p["tone"] + "-tone" if p["tone"] in ("gold", "silver") else p["tone"], ""))}</p></div></details>' if (care or {}).get(p["tone"] + "-tone" if p["tone"] in ("gold", "silver") else p["tone"]) else ""}
          <details><summary>Returns &amp; exchange {I["down"]}</summary>''')

# ---------- JS: clean URLs + preset category on landing pages ----------
J = "frontend/assets/js/app.js"
sub(J, '''  function purl(id) { return ROOT + "product/" + P[id].slug + ".html"; }''', '''  function purl(id) { return ROOT + "product/" + P[id].slug + "/"; }''')
sub(J, '''href="' + ROOT + 'cart.html#gift">''', '''href="' + ROOT + 'cart/#gift">''')
sub(J, '''location.href = ROOT + "checkout.html"; return;''', '''location.href = ROOT + "checkout/"; return;''')
sub(J, '''<a href="shop.html">Clear search</a>''', '''<a href="' + ROOT + 'shop/">Clear search</a>''')
sub(J, '''      location.href = "thank-you.html";''', '''      location.href = ROOT + "thank-you/";''')
sub(J, '''<a class="btn btn-dark" href="shop.html">Shop jewellery</a>''', '''<a class="btn btn-dark" href="' + ROOT + 'shop/">Shop jewellery</a>''')
sub(J, '''<a class="dash-receipt" href="thank-you.html">View receipt</a>''', '''<a class="dash-receipt" href="' + ROOT + 'thank-you/">View receipt</a>''')
# preset category from the landing page; title keeps the page's own H1
sub(J, '''    var sp0 = params(); shopState.c = sp0.get("c") || "all"; shopState.q = sp0.get("q") || "";''',
       '''    var sp0 = params(), preset = $("#shop-grid").getAttribute("data-preset") || "all";
    shopState.c = preset !== "all" ? preset : (sp0.get("c") || "all"); shopState.q = sp0.get("q") || "";
    shopState.preset = preset;''')
sub(J, '''    $("#shop-title").textContent = q ? "Search results" : LABELS[c];''',
       '''    var h1 = $("#shop-title"); h1.textContent = q ? "Search results" : (c === shopState.preset ? h1.getAttribute("data-h1") : LABELS[c]);''')
sub(J, '''    if (t.hasAttribute("data-cclear")) { shopState.c = "all"; applyShop(true); return; }''',
       '''    if (t.hasAttribute("data-cclear")) { if (shopState.preset && shopState.preset !== "all") { location.href = ROOT + "shop/"; return; } shopState.c = "all"; applyShop(true); return; }''')
sub(J, '''        if (c === "all") u.searchParams.delete("c"); else u.searchParams.set("c", c);''',
       '''        if (c === "all" || c === shopState.preset) u.searchParams.delete("c"); else u.searchParams.set("c", c);''')

# ---------- CSS ----------
C = "frontend/assets/css/pages.css"
s = open(C, encoding="utf-8").read()
s += '''
/* ---------- SEO copy blocks ---------- */
.shop-intro { max-width: 70ch; color: var(--pg-ink); opacity: .8; margin-bottom: 2px; }
.seo-block { padding: 40px 0 56px; border-top: 1px solid var(--pg-line); background: var(--pg-card); }
.page-home .seo-block { margin-top: 0; }
.seo-grid { display: grid; gap: 32px; }
.seo-text { max-width: 760px; font-size: 14.5px; }
.seo-text h2 { font-size: 20px; margin-top: 18px; }
.seo-text .pg-title.sm { margin-top: 0; }
.seo-links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
.seo-links a { padding: 7px 14px; border: 1.5px solid var(--pg-line); border-radius: 999px; font-size: 13px; font-weight: 600; text-decoration: none !important; }
.seo-links a:hover { border-color: var(--pg-ink); }
.seo-faq details { border-bottom: 1px solid var(--pg-line); }
.seo-faq summary { cursor: pointer; list-style: none; display: flex; justify-content: space-between; gap: 12px; padding: 14px 0; font-weight: 700; font-size: 14.5px; }
.seo-faq summary::-webkit-details-marker { display: none; }
.seo-faq summary::after { content: "+"; font-size: 20px; line-height: 1; font-weight: 400; }
.seo-faq details[open] summary::after { content: "−"; }
.seo-faq details p { margin: 0 0 14px; color: var(--pg-muted); font-size: 14px; }
@media (min-width: 900px) { .seo-grid { grid-template-columns: 1.3fr 1fr; gap: 56px; align-items: start; } }
'''
open(C, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
