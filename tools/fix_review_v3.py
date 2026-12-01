"""One-off: apply Codex review fixes for design B (run from repo root)."""
import re

def sub(path, old, new, count=1):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:60])
    s = s.replace(old, new, count)
    open(path, "w", encoding="utf-8", newline="\n").write(s)

C = "tools/genz/common.py"
sub(C, '"return_days": 7,\n}', '"return_days": 7,\n    "site": "https://genz-jewellery.vercel.app",   # prototype host; WordPress will use the real domain\n}')
sub(C, '''    def __init__(self, R, A, page):
        self.R, self.A, self.page = R, A, page''', '''    def __init__(self, R, A, page, abs_root="", abs_assets=""):
        self.R, self.A, self.page = R, A, page
        self.abs_root, self.abs_assets = abs_root, abs_assets''')

P = "tools/genz/pages.py"
sub(P, "import json\n", "import html as htmllib\nimport json\n")
sub(P, '''        "image": [ctx.img(p["img"])], "description": p["short"].replace("<p>", "").replace("</p>", ""),''',
       '''        "image": [ctx.abs_assets + p["img"]], "description": short_plain, "url": ctx.abs_root + "product/" + p["slug"] + ".html",''')
sub(P, '''    ld = {''', '''    short_plain = htmllib.unescape(re.sub(r"<[^>]+>", "", p["short"])).strip()
    ld = {''')
sub(P, "import json\n", "import json\nimport re\n")
sub(P, '''        {"@type": "ListItem", "position": 1, "name": "Home", "item": "/"},
        {"@type": "ListItem", "position": 2, "name": cat_label, "item": f"/shop.html?c={first_filter}"},''',
       '''        {"@type": "ListItem", "position": 1, "name": "Home", "item": ctx.abs_root},
        {"@type": "ListItem", "position": 2, "name": cat_label, "item": f"{ctx.abs_root}shop.html?c={first_filter}"},''')
sub(P, '''f'  <meta property="og:image" content="{ctx.img(p["img"])}">\\n\'''',
       '''f'  <meta property="og:image" content="{ctx.abs_assets}{p["img"]}">\\n'
            f'  <meta property="og:url" content="{ctx.abs_root}product/{p["slug"]}.html">\\n\'''')
sub(P, '''    short_plain = p["short"].replace("<p>", "").replace("</p>", "")
    return dict(''', '''    return dict(''')
sub(P, '''          <a class="small-link" href="#">Forgot password?</a>\n''', "")
sub(P, '''    <div class="auth">''', '''    <h1 class="sr-only">My account</h1>
    <div class="auth">''')

B = "tools/build.py"
sub(B, '''    root = Ctx("", "../assets/", None)
    sub = Ctx("../", "../../assets/", None)''', '''    site = common.STORE["site"]
    root = Ctx("", "../assets/", None, f"{site}/{folder}/", f"{site}/assets/")
    sub = Ctx("../", "../../assets/", None, f"{site}/{folder}/", f"{site}/assets/")''')

J = "frontend/assets/js/app.js"
sub(J, '''    id = String(id); qty = qty || 1;''', '''    id = String(id); qty = Math.max(1, Math.min(9, parseInt(qty, 10) || 1));''')
sub(J, '''      $("#ty-lines").innerHTML = o.items.filter(function (i) { return P[i.id]; }).map(coLineHTML).join("");
    }''', '''      $("#ty-lines").innerHTML = o.items.filter(function (i) { return P[i.id]; }).map(coLineHTML).join("");
    } else {
      $("#ty").innerHTML = '<div class="empty big"><h1 class="pg-title">No recent order</h1>' +
        '<p>We couldn\\'t find an order placed from this browser.</p>' +
        '<a class="btn btn-dark" href="shop.html">Shop jewellery</a></div>';
    }''')
print("applied")
