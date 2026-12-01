"""Generate the static Gen Z Jewellery prototype.

    python tools/build.py            # builds every design
    python tools/build.py bold       # builds one design

Design A ("social") is written to frontend/ (site root); design B ("bold") to frontend/v3/.
Every page is a folder with an index.html (clean URLs like /women/, /product/<slug>/, /about-us/).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genz import common, pages, theme_bold, theme_social, urls  # noqa: E402
from genz.common import Ctx, PRODUCTS, e  # noqa: E402

THEMES = {
    "social": (theme_social, ""),   # design A at the site root
    "bold": (theme_bold, "v3"),     # design B
}

SEO_PATH = os.path.join(common.CONTENT, "seo.json")
SEO = json.load(open(SEO_PATH, encoding="utf-8")) if os.path.exists(SEO_PATH) else {}


def doc(T, ctx, pg, url):
    robots = '<meta name="robots" content="noindex, follow">' if pg.get("noindex") else ""
    css = "\n  ".join(f'<link rel="stylesheet" href="{ctx.A}{c}">' for c in T.css)
    canonical = ctx.abs_root + url
    og_img = pg.get("og_image") or f'{ctx.abs_assets}img/generated/{"hero-v3-desktop" if T.name == "bold" else "hero-v2"}.webp'
    html = f'''<!doctype html>
<html lang="en" data-theme="{T.name}" data-root="{ctx.R}" data-assets="{ctx.A}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(pg["title"])}</title>
  <meta name="description" content="{e(pg["desc"])}">
  {robots}
  <link rel="canonical" href="{canonical}">
  <meta name="theme-color" content="{T.theme_color}">
  <meta property="og:site_name" content="Gen Z Jewellery">
  <meta property="og:locale" content="en_PK">
  <meta property="og:title" content="{e(pg["title"])}">
  <meta property="og:description" content="{e(pg["desc"])}">
  <meta property="og:url" content="{canonical}">
  {'' if 'og:image' in pg.get("head", "") else f'<meta property="og:image" content="{og_img}">'}
  {'' if 'og:type' in pg.get("head", "") else '<meta property="og:type" content="website">'}
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230e0e0e'/%3E%3Ctext x='32' y='44' font-family='Arial Black,Arial' font-size='30' font-weight='900' text-anchor='middle' fill='%23f2c14e'%3EGZ%3C/text%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{T.fonts}">
  {css}
  {pg.get("head", "")}
</head>
<body class="{pg.get("cls", "")}">
{T.header(ctx, pg)}

  <main id="main">{pg["body"]}
  </main>

{T.footer(ctx, pg)}
{T.chrome(ctx, pg)}

  <script src="{ctx.A}data/products.js" defer></script>
  <script src="{ctx.A}js/app.js" defer></script>
</body>
</html>
'''
    return urls.rewrite(html, ctx.R)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build_theme(key):
    T, folder = THEMES[key]
    out = os.path.join(common.FRONTEND, folder) if folder else common.FRONTEND
    site = common.STORE["site"]
    abs_root = f"{site}/{folder}/" if folder else f"{site}/"
    extra = 1 if folder else 0

    def ctx(depth):
        return Ctx("../" * depth, "../" * (depth + extra) + "assets/", None, abs_root, f"{site}/assets/")

    c0, c1, c2 = ctx(0), ctx(1), ctx(2)
    built = []

    def emit(url, pg, cx):
        if key == "bold":
            pg = {**pg, "noindex": True}   # design B is an alternative look; only design A should be indexed
        write(os.path.join(out, *url.strip("/").split("/"), "index.html") if url else os.path.join(out, "index.html"), doc(T, cx, pg, url))
        if not pg.get("noindex"):
            built.append(url)

    hs = SEO.get("home", {})
    emit("", dict(title=hs.get("title", "Gen Z Jewellery | Trendy Jewellery Online in Pakistan"),
                  desc=hs.get("meta", "Trendy gold & silver-tone jewellery for Gen Z from Rs 400. Cash on delivery all over Pakistan."),
                  body=T.home(c0) + pages.seo_block(T, c0, hs, home=True), head=pages.home_ld(c0, hs), cls="page-home", nav="home"), c0)

    P = urls.PAGES
    emit(P["shop"], {**pages.shop(T, c1, seo=SEO.get("shop")), "nav": "shop"}, c1)
    for c, slug in urls.CATS.items():
        emit(slug, {**pages.shop(T, c1, c=c, seo=SEO.get("categories", {}).get(c)), "nav": "shop"}, c1)
    emit(P["cart"], {**pages.cart(T, c1), "noindex": True}, c1)
    emit(P["checkout"], {**pages.checkout(T, c1), "noindex": True}, c1)
    emit(P["thank-you"], pages.thank_you(T, c1), c1)
    emit(P["wishlist"], {**pages.wishlist(T, c1), "nav": "wishlist"}, c1)
    emit(P["account"], {**pages.account(T, c1), "nav": "account"}, c1)
    emit(P["track-order"], pages.track(T, c1), c1)
    emit(P["contact"], pages.contact(T, c1), c1)
    emit(P["about"], pages.about(T, c1), c1)
    emit(P["refund-policy"], pages.policy(T, c1, "refund-policy", "Refund & return policy", "refund.html"), c1)
    emit(P["privacy-policy"], pages.policy(T, c1, "privacy-policy", "Privacy policy", "privacy.html"), c1)
    for pid, p in PRODUCTS.items():
        emit(f"product/{p['slug']}/", pages.product(T, c2, pid, care=SEO.get("care", {})), c2)

    # 404: served by Vercel for any missing path, so it uses absolute links
    abs_ctx = Ctx("/" + (folder + "/" if folder else ""), "/assets/", None, abs_root, f"{site}/assets/")
    write(os.path.join(out, "404.html"), doc(T, abs_ctx, pages.not_found(T, abs_ctx), "404"))

    print(f"{key}: {len(built) if key != 'bold' else 'all (noindex)'} pages -> frontend/{folder + '/' if folder else ''}")
    return built


def sitemap(urls_list):
    site = common.STORE["site"]
    items = "\n".join(f"  <url><loc>{site}/{u}</loc></url>" for u in urls_list)
    write(os.path.join(common.FRONTEND, "sitemap.xml"),
          f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n')
    # This Vercel site is a PROTOTYPE of genzjewellery.com: keep it out of Google so it never competes with the live store.
    write(os.path.join(common.FRONTEND, "robots.txt"),
          "# Prototype on vercel.app — not for indexing. On the real domain use:\n"
          "#   User-agent: *\n#   Allow: /\n#   Disallow: /cart/\n#   Disallow: /checkout/\n#   Disallow: /my-account/\n"
          "#   Sitemap: https://genzjewellery.com/sitemap.xml\n"
          "User-agent: *\nDisallow: /\n")


def main():
    write(os.path.join(common.FRONTEND, "assets", "data", "products.js"), common.products_js())
    keys = sys.argv[1:] or list(THEMES)
    for k in keys:
        built = build_theme(k)
        if k == "social":
            sitemap(built)


if __name__ == "__main__":
    main()
