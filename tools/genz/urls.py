"""Clean, WordPress-style URLs (folder/index.html, trailing slash).

Page slugs match the live genzjewellery.com pages where one exists (about-us, contact-us, my-account,
track-your-orders, refund-policy, privacy-policy, cart, checkout, shop, wishlist, new-arrivals), so
rankings carry over when the new site replaces the old one. Category pages get short slugs.

The generator still writes simple theme-relative links such as `{R}shop.html?c=women` or
`{R}product/slug.html`; `rewrite()` turns them into the clean URLs for the page being written."""
import re

PAGES = {
    "index": "",
    "shop": "shop/",
    "cart": "cart/",
    "checkout": "checkout/",
    "thank-you": "thank-you/",
    "wishlist": "wishlist/",
    "account": "my-account/",
    "track-order": "track-your-orders/",
    "contact": "contact-us/",
    "about": "about-us/",
    "refund-policy": "refund-policy/",
    "privacy-policy": "privacy-policy/",
}

CATS = {
    "new": "new-arrivals/",
    "women": "women/",
    "men": "men/",
    "islamic": "islamic/",
    "necklaces": "necklaces/",
    "chains": "chains/",
    "bracelets": "bracelets/",
    "bangles": "bangles/",
    "earrings": "earrings/",
    "gemstone": "gemstone/",
    "under999": "under-999/",
    "sale": "sale/",
}

_NAMES = "|".join(sorted(PAGES, key=len, reverse=True))
_LINK = re.compile(r'(?P<q>["\'])(?P<up>(?:\.\./)*)(?:(?P<page>' + _NAMES + r')\.html(?:\?c=(?P<c>[a-z0-9]+))?|product/(?P<slug>[a-z0-9-]+)\.html)(?P<hash>#[\w-]+)?(?P=q)')


def target(page=None, c=None, slug=None):
    if slug:
        return f"product/{slug}/"
    if page == "shop" and c and c != "all":
        return CATS.get(c, "shop/")
    return PAGES[page]


def rewrite(html, R):
    """Rewrite theme-relative links (with or without the page's ../ prefix) to clean URLs relative to R."""
    def repl(m):
        path = target(m.group("page"), m.group("c"), m.group("slug"))
        url = (R + path) or "./"
        return f'{m.group("q")}{url}{m.group("hash") or ""}{m.group("q")}'
    return _LINK.sub(repl, html)
