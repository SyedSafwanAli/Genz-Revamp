"""One-off: remove EasyPaisa everywhere (Cash on Delivery only). Run from repo root."""
import json, re

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:70])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

P = "tools/genz/pages.py"
sub(P, '"paymentAccepted": "Cash on Delivery, EasyPaisa"', '"paymentAccepted": "Cash on Delivery"')
sub(P, "<p>Pay with Cash on Delivery when your order arrives, or with EasyPaisa.</p>", "<p>Pay with Cash on Delivery when your order arrives.</p>")
s = open(P, encoding="utf-8").read()
s = re.sub(r'\n\s*<label class="pay-opt"><input type="radio" name="payment" value="easypaisa">\n\s*<span class="po-box">.*?</label>', "", s, count=1, flags=re.S)
open(P, "w", encoding="utf-8", newline="\n").write(s)
assert 'value="easypaisa"' not in s
for T in ("tools/genz/theme_bold.py", "tools/genz/theme_social.py"):
    sub(T, '<div class="pay"><span>Cash on Delivery</span><span>EasyPaisa</span></div>', '<div class="pay"><span>Cash on Delivery</span></div>')

# SEO copy
J = "tools/content/seo.json"
d = json.load(open(J, encoding="utf-8"))
REPL = [
    (r",? and EasyPaisa is (also )?accepted", ""),
    (r"Cash on Delivery or EasyPaisa", "Cash on Delivery"),
    (r"Cash on Delivery, EasyPaisa and", "Cash on Delivery and"),
    (r" or EasyPaisa", ""),
    (r", EasyPaisa,", ","),
    (r" EasyPaisa is accepted,?", ""),
]
def clean(t):
    for a, b in REPL:
        t = re.sub(a, b, t)
    return t
def walk(x):
    if isinstance(x, dict):
        return {k: walk(v) for k, v in x.items()}
    if isinstance(x, list):
        return [walk(v) for v in x]
    return clean(x) if isinstance(x, str) else x
d = walk(d)
# FAQs that were only about EasyPaisa
for sec in [d.get("home", {}), d.get("shop", {})] + list(d.get("categories", {}).values()):
    for f in sec.get("faq", []):
        if "EasyPaisa" in f["q"] or "EasyPaisa" in f["a"]:
            f["q"] = "Can I pay when my order arrives?"
            f["a"] = "Yes. Cash on Delivery is available all over Pakistan, so you pay in cash when your order is delivered."
json.dump(d, open(J, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
left = [m for m in re.finditer(r".{60}EasyPaisa.{60}", json.dumps(d, ensure_ascii=False))]
print("left in seo.json:", len(left))
for m in left: print("  ", m.group(0))
print("patched")
