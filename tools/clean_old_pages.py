"""One-off: remove the old flat .html pages replaced by folder/index.html pages (generated files only)."""
import glob, os

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")
OLD = ["shop", "cart", "checkout", "thank-you", "wishlist", "account", "track-order", "contact", "about",
       "refund-policy", "privacy-policy"]
removed = 0
for base in (ROOT, os.path.join(ROOT, "v3")):
    for name in OLD:
        f = os.path.join(base, name + ".html")
        if os.path.isfile(f):
            os.remove(f); removed += 1
    for f in glob.glob(os.path.join(base, "product", "*.html")):   # product/<slug>.html -> product/<slug>/index.html
        os.remove(f); removed += 1
print("removed", removed, "old generated files")
