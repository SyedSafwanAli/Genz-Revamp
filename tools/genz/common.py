"""Shared data, helpers and icons for the Gen Z Jewellery static prototype."""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # tools/
FRONTEND = os.path.join(os.path.dirname(ROOT), "frontend")
DATA = os.path.join(ROOT, "data")
CONTENT = os.path.join(ROOT, "content")

# ---- Store facts (from the live site; confirm with the owner before launch) ----
STORE = {
    "name": "Gen Z Jewellery",
    "phone": "0335 3210988",
    "phone_intl": "+923353210988",
    "wa": "923353210988",
    "email": "genzjewellery.official@gmail.com",
    "city": "Karachi, Pakistan",
    "instagram": "https://www.instagram.com/genzjewellery_",
    "tiktok": "https://www.tiktok.com/@genzjewellery_",
    "facebook": "https://www.facebook.com/genzjewellery",
    "delivery_fee": 0,                 # live About page: "Free shipping on every order"
    "delivery_days": "3–5 working days",
    "return_days": 7,
    "site": "https://genz-jewellery.vercel.app",   # prototype host; WordPress will use the real domain
}

# Gift packaging options. PRICES ARE PLACEHOLDERS — confirm with the owner before launch.
GIFT = [
    {"key": "none", "label": "No gift packaging", "desc": "Our standard safe packaging", "price": 0, "img": None},
    {"key": "pouch", "label": "Velvet pouch", "desc": "Soft pink drawstring pouch", "price": 100, "img": "img/gift/pouch.webp"},
    {"key": "box", "label": "Gift box", "desc": "Ivory box with a gold ribbon", "price": 200, "img": "img/gift/box.webp"},
    {"key": "premium", "label": "Premium box", "desc": "Black hinged box, ribbon & dried flowers", "price": 400, "img": "img/gift/premium.webp"},
]
GIFT_NOTE_MAX = 200

e = lambda s: html.escape(str(s), quote=True)
rs = lambda n: "Rs " + f"{n:,}"

# ---- Categories used for filters (live category slugs) ----
FILTERS = [
    # key, label, live category slugs (any match)
    ("women", "Women", {"womens-jewellery", "unisex-jewellery"}),
    ("men", "Men", {"mens-jewellery", "unisex-jewellery"}),
    ("islamic", "Islamic", {"islamic-jewellery"}),
    ("necklaces", "Necklaces", {"necklaces", "pendant-necklaces"}),
    ("chains", "Chains", {"chains", "rope-chains", "snake-chains", "foxtail-chains"}),
    ("bracelets", "Bracelets", {"bracelets", "chain-bracelets", "beaded-bracelets", "gemstone-bracelets", "bangles"}),
    ("bangles", "Bangles", {"bangles"}),
    ("earrings", "Earrings", {"earrings", "stud-earrings", "tory-stud-earrings"}),
    ("gemstone", "Gemstone", {"gemstone-jewellery", "gemstone-bracelets", "natural-stone-jewellery"}),
]
FILTER_LABEL = {k: l for k, l, _ in FILTERS}
FILTER_LABEL.update({"new": "New arrivals", "under999": "Under Rs 999", "sale": "Sale", "all": "All jewellery"})

# Lifestyle shots (Codex-generated) that show a product being worn
LIFESTYLE = {
    240: "img/generated/reel-1.webp",
    232: "img/generated/reel-2.webp",
    230: "img/generated/reel-2.webp",
    244: "img/generated/reel-3.webp",
    249: "img/generated/reel-4.webp",
    243: "img/generated/look.webp",
}


# AI photos not used: the close-up makes the Arabic calligraphy readable, and it can't be verified as correct.
WORN_SKIP = {"img/worn/p236-close.webp"}


# Metal tone for the "Colour" filter (checked against the product photos)
TONE = {250: "gold", 249: "gold", 248: "gold", 247: "gold", 246: "silver", 245: "gold", 244: "gold", 243: "gold", 242: "gold",
        241: "gold", 240: "gold", 239: "leather", 237: "silver", 236: "silver", 234: "silver", 233: "silver", 232: "silver",
        231: "silver", 230: "silver", 229: "silver", 228: "silver"}


def _load_products():
    raw = json.load(open(os.path.join(DATA, "products.json"), encoding="utf-8"))
    out = {}
    for p in raw:
        pr = p["prices"]
        d = 10 ** pr["currency_minor_unit"]
        sale, reg = int(pr["price"]) // d, int(pr["regular_price"]) // d
        pid = p["id"]
        img2 = f"img/products/p{pid}-2.webp"
        worn = [w for w in (f"img/worn/p{pid}-model.webp", f"img/worn/p{pid}-close.webp")
                if w not in WORN_SKIP and os.path.exists(os.path.join(FRONTEND, "assets", w))]
        cats = {c["slug"] for c in p["categories"]}
        out[pid] = {
            "id": pid,
            "name": html.unescape(p["name"]),
            "slug": p["slug"],
            "sku": p.get("sku") or "",
            "price": sale,
            "regular": reg,
            "off": round((reg - sale) * 100 / reg) if reg > sale else 0,
            "img": f"img/products/p{pid}.webp",
            "img2": img2 if os.path.exists(os.path.join(FRONTEND, "assets", img2)) else None,
            "life": LIFESTYLE.get(pid),
            "worn": worn,
            "cats": sorted(cats),
            "cat_names": [html.unescape(c["name"]) for c in p["categories"]],
            "filters": sorted(k for k, _, slugs in FILTERS if cats & slugs),
            "short": p["short_description"].strip(),
            "desc": p["description"].strip(),
            "in_stock": p.get("is_in_stock", True),
            "tone": TONE.get(pid, ""),
        }
    return out


PRODUCTS = _load_products()
BY_NEWEST = sorted(PRODUCTS, reverse=True)


def products_js():
    """window.GENZ_PRODUCTS for the browser (image paths relative to assets/)."""
    data = {pid: {k: p[k] for k in ("name", "slug", "price", "regular", "img", "filters", "worn")} for pid, p in PRODUCTS.items()}
    return ("window.GENZ_PRODUCTS=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
            "window.GENZ_GIFT=" + json.dumps(GIFT, ensure_ascii=False, separators=(",", ":")) + ";\n")


def related(pid, n=8):
    me = PRODUCTS[pid]
    scored = []
    for oid, o in PRODUCTS.items():
        if oid == pid:
            continue
        score = len(set(me["filters"]) & set(o["filters"])) * 2 + len(set(me["cats"]) & set(o["cats"]))
        scored.append((score, oid))
    scored.sort(key=lambda t: (-t[0], -t[1]))
    return [oid for _, oid in scored[:n]]


def content(name):
    path = os.path.join(CONTENT, name)
    return open(path, encoding="utf-8").read() if os.path.exists(path) else None


class Ctx:
    """Relative paths for one output page. R = theme root, A = assets folder."""
    def __init__(self, R, A, page, abs_root="", abs_assets=""):
        self.R, self.A, self.page = R, A, page
        self.abs_root, self.abs_assets = abs_root, abs_assets

    def p(self, pid):
        return f'{self.R}product/{PRODUCTS[pid]["slug"]}.html'

    def img(self, path):
        return self.A + path


# ---- Icons ----
def svg(body, sw="1.8", fill="none", extra=""):
    return (f'<svg viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{body}</svg>')

I = {
    "menu": svg('<path d="M4 7h16M4 12h16M4 17h10"/>', "2"),
    "menu3": svg('<path d="M3 6h18M3 12h18M3 18h18"/>', "2"),
    "close": svg('<path d="M6 6l12 12M18 6L6 18"/>', "2"),
    "search": svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>', "2"),
    "user": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>', "2"),
    "bag": svg('<path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>', "2"),
    "heart": svg('<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>', "2"),
    "plus": svg('<path d="M12 5v14M5 12h14"/>', "2.4"),
    "minus": svg('<path d="M5 12h14"/>', "2.4"),
    "home": svg('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>', "2"),
    "grid": svg('<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>', "2"),
    "left": svg('<path d="M15 6l-6 6 6 6"/>', "2"),
    "right": svg('<path d="M9 6l6 6-6 6"/>', "2"),
    "down": svg('<path d="M6 9l6 6 6-6"/>', "2"),
    "arrow": svg('<path d="M5 12h14M13 6l6 6-6 6"/>', "2.2"),
    "check": svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', "2.4"),
    "play": '<svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"/></svg>',
    "truck": svg('<path d="M2.5 6.5h11v9h-11z"/><path d="M13.5 9.5h4l3 3.2v2.8h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>', "1.7"),
    "cash": svg('<rect x="2.5" y="6" width="19" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v.01M18 14.5v.01"/>', "1.7"),
    "shield": svg('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>', "1.7"),
    "return": svg('<path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5L4 9l4 4"/>', "1.7"),
    "gift": svg('<rect x="3" y="8" width="18" height="13" rx="1.5"/><path d="M3 12h18M12 8v13"/><path d="M12 8c-2-3.5-6-3.5-6-1s3 1 6 1c3 0 6 1.5 6-1s-4-2.5-6 1z"/>', "1.7"),
    "cod": ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<rect x="1.8" y="5.5" width="20.4" height="13" rx="2.2"/><rect x="4.3" y="8" width="15.4" height="8" rx="1.2" stroke-width="1.1" opacity=".55"/>'
            '<text x="12" y="14.6" font-size="6.6" font-weight="800" text-anchor="middle" fill="currentColor" stroke="none" font-family="Arial, sans-serif">Rs</text></svg>'),
    "mwallet": ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                '<rect x="5.5" y="2.5" width="11" height="19" rx="2.2"/><path d="M9.5 18.5h3"/>'
                '<rect x="12" y="8.5" width="9.5" height="7" rx="1.6" fill="#fff"/><path d="M12 11h9.5"/><circle cx="18.6" cy="13.3" r=".9" fill="currentColor" stroke="none"/></svg>'),
    "phone": svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>', "1.7"),
    "mail": svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>', "1.7"),
    "pin": svg('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>', "1.7"),
    "clock": svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', "1.7"),
    "lock": svg('<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', "1.7"),
    "box": svg('<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5L12 12l9-4.5M12 12v9"/>', "1.7"),
    "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg>',
}

PK_CITIES = ["Karachi", "Lahore", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar", "Quetta",
             "Hyderabad", "Gujranwala", "Sialkot", "Sargodha", "Bahawalpur", "Sukkur", "Larkana", "Abbottabad",
             "Mardan", "Sahiwal", "Okara", "Rahim Yar Khan", "Gujrat", "Jhelum", "Sheikhupura", "Kasur",
             "Dera Ghazi Khan", "Nawabshah", "Mirpur Khas", "Mirpur (AJK)", "Muzaffarabad", "Gilgit", "Skardu",
             "Chitral", "Swat", "Wah Cantt", "Attock", "Chiniot", "Jhang", "Khanewal", "Vehari", "Toba Tek Singh"]
