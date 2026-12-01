# Site generator

The static prototype in `frontend/` is generated from the files in this folder.

```
python tools/build.py          # build every design
python tools/build.py bold     # build design B only (frontend/v3/)
```

- `data/products.json`: products from the live store (`/wp-json/wc/store/v1/products`).
- `data/live-pages/`: raw About, Contact, Policy and Track page HTML from the live site.
- `content/`: the same pages cleaned into HTML fragments (by Codex), used by the generator.
- `genz/common.py`: store facts (phone, email, delivery and return days), categories, icons.
- `genz/pages.py`: page bodies shared by both designs (shop, product, cart, checkout, and the rest).
- `genz/theme_bold.py`: design B's header, footer, product card and homepage.
- `frontend/assets/js/app.js`: bag, wishlist, shop filters, checkout and the other page scripts.
- `frontend/assets/css/pages.css`: inner-page styles. Each design sets its own `--pg-*` tokens.

Edit these files and rebuild. Don't edit the generated HTML by hand, because the next build overwrites it.
