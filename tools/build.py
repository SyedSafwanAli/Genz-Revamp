"""Generate the static Gen Z Jewellery prototype.

    python tools/build.py            # builds every design
    python tools/build.py bold       # builds one design

Design A ("social") is written to frontend/ (site root); design B ("bold") to frontend/v3/.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genz import common, pages, theme_bold, theme_social  # noqa: E402
from genz.common import Ctx, PRODUCTS, e  # noqa: E402

THEMES = {
    "social": (theme_social, ""),   # design A at the site root
    "bold": (theme_bold, "v3"),     # design B
}


def doc(T, ctx, pg):
    robots = '<meta name="robots" content="noindex">' if pg.get("noindex") else ""
    css = "\n  ".join(f'<link rel="stylesheet" href="{ctx.A}{c}">' for c in T.css)
    return f'''<!doctype html>
<html lang="en" data-theme="{T.name}" data-root="{ctx.R}" data-assets="{ctx.A}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(pg["title"])}</title>
  <meta name="description" content="{e(pg["desc"])}">
  {robots}
  <meta name="theme-color" content="{T.theme_color}">
  <meta property="og:site_name" content="Gen Z Jewellery">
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


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build_theme(key):
    T, folder = THEMES[key]
    out = os.path.join(common.FRONTEND, folder) if folder else common.FRONTEND
    site = common.STORE["site"]
    up = "../" if folder else ""
    abs_root = f"{site}/{folder}/" if folder else f"{site}/"
    root = Ctx("", up + "assets/", None, abs_root, f"{site}/assets/")
    sub = Ctx("../", "../" + up + "assets/", None, abs_root, f"{site}/assets/")

    home = dict(title="Gen Z Jewellery | Trendy Jewellery Online in Pakistan | Cash on Delivery",
                desc="Trendy gold & silver-tone jewellery for Gen Z. Necklaces, bracelets, earrings & Islamic pendants from Rs 400. Cash on delivery all over Pakistan.",
                body=T.home(root), cls="page-home", nav="home")
    pages_out = {
        "index.html": home,
        "shop.html": {**pages.shop(T, root), "nav": "shop"},
        "cart.html": pages.cart(T, root),
        "checkout.html": pages.checkout(T, root),
        "thank-you.html": pages.thank_you(T, root),
        "wishlist.html": {**pages.wishlist(T, root), "nav": "wishlist"},
        "account.html": {**pages.account(T, root), "nav": "account"},
        "track-order.html": pages.track(T, root),
        "contact.html": pages.contact(T, root),
        "about.html": pages.about(T, root),
        "refund-policy.html": pages.policy(T, root, "refund-policy", "Refund & return policy", "refund.html"),
        "privacy-policy.html": pages.policy(T, root, "privacy-policy", "Privacy policy", "privacy.html"),
        "404.html": pages.not_found(T, root),
    }
    for name, pg in pages_out.items():
        write(os.path.join(out, name), doc(T, root, pg))
    for pid, p in PRODUCTS.items():
        write(os.path.join(out, "product", p["slug"] + ".html"), doc(T, sub, pages.product(T, sub, pid)))
    print(f"{key}: {len(pages_out)} pages + {len(PRODUCTS)} product pages -> frontend/{folder + '/' if folder else ''}")


def main():
    write(os.path.join(common.FRONTEND, "assets", "data", "products.js"), common.products_js())
    keys = sys.argv[1:] or list(THEMES)
    for k in keys:
        build_theme(k)


if __name__ == "__main__":
    main()
