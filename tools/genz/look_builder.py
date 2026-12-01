"""Design B homepage: mix-and-match look builder.
Each slot shows the chosen piece being worn (on-model close-up); app.js re-renders on every pick."""
from .common import PRODUCTS, GIFT, I, e, rs

LOOKS = {
    "her": {"label": "Her look", "slots": [
        {"key": "neck", "label": "Necklace", "options": [240, 242, 241, 243]},
        {"key": "ears", "label": "Earrings", "options": [244, 245]},
        {"key": "wrist", "label": "Bracelet", "options": [249, 247, 250, 248, 246]}]},
    "his": {"label": "His look", "slots": [
        {"key": "neck", "label": "Chain", "options": [232, 230, 228, 234, 237]},
        {"key": "wrist", "label": "Bracelet", "options": [233, 231, 229, 239]}]},
}


def tile_img(pid):
    p = PRODUCTS[pid]
    close = [w for w in p["worn"] if w.endswith("-close.webp")]
    return (close or p["worn"] or [p["img"]])[0]


def _slot(ctx, s, pid):
    p = PRODUCTS[pid]
    none = (f'<button class="lb-opt lb-none-opt" type="button" role="radio" aria-checked="false" data-pick="{s["key"]}:0" '
            f'aria-label="No {e(s["label"]).lower()}"><span class="lb-none">{I["close"]}</span></button>')
    opts = none + "".join(
        f'<button class="lb-opt{" on" if o == pid else ""}" type="button" role="radio" aria-checked="{"true" if o == pid else "false"}" '
        f'data-pick="{s["key"]}:{o}" aria-label="{e(PRODUCTS[o]["name"])}, {rs(PRODUCTS[o]["price"])}">'
        f'<img src="{ctx.A}{PRODUCTS[o]["img"]}" alt="" width="52" height="52" loading="lazy"></button>' for o in s["options"])
    return (f'<div class="lb-slot" data-slot="{s["key"]}"><div class="lb-sel">'
            f'<span class="lb-label">{e(s["label"])}</span>'
            f'<a class="lb-name" href="{ctx.p(pid)}">{e(p["name"])}</a>'
            f'<span class="lb-price">{rs(p["price"])}</span>'
            f'<button class="lb-add" type="button" data-add="{pid}">{I["bag"]} Add</button></div>'
            f'<div class="lb-opts" role="radiogroup" aria-label="Choose {e(s["label"]).lower()}">{opts}</div></div>')


def gift_row(ctx):
    btns = "".join(
        f'<button class="lb-opt lb-gift-opt{" on" if g["key"] == "none" else ""}" type="button" role="radio" aria-checked="{"true" if g["key"] == "none" else "false"}" '
        f'data-lb-pack="{g["key"]}" aria-label="{e(g["label"])}{", " + rs(g["price"]) if g["price"] else ""}">'
        + (f'<img src="{ctx.A}{g["img"]}" alt="" width="50" height="50" loading="lazy">' if g["img"] else f'<span class="lb-none">{I["close"]}</span>')
        + '</button>' for g in GIFT)
    return (f'<div class="lb-slot lb-gift"><div class="lb-sel"><span class="lb-label">Gift packaging (optional)</span>'
            f'<span class="lb-name" id="lb-gift-label">No gift packaging</span>'
            f'<a class="lb-note" href="{ctx.R}cart.html#gift">{I["mail"]} Note card</a></div>'
            f'<div class="lb-opts" role="radiogroup" aria-label="Gift packaging">{btns}</div></div>')


def look_builder(ctx, style="bold"):
    look = LOOKS["her"]
    sel = {s["key"]: s["options"][0] for s in look["slots"]}
    tiles = "".join(
        f'<figure class="lb-tile lb-{s["key"]}"><img src="{ctx.A}{tile_img(sel[s["key"]])}" alt="{e(PRODUCTS[sel[s["key"]]]["name"])} worn" '
        f'width="500" height="625" loading="lazy" decoding="async"><figcaption>{e(s["label"])}</figcaption></figure>' for s in look["slots"])
    slots = "".join(_slot(ctx, s, sel[s["key"]]) for s in look["slots"])
    total = sum(PRODUCTS[v]["price"] for v in sel.values())
    reg = sum(PRODUCTS[v]["regular"] for v in sel.values())
    ids = ",".join(str(v) for v in sel.values())
    if style == "social":
        head = ('<div><span class="chip">✦ Build your look</span><h2>Mix &amp; match your set</h2>'
                '<p>Pick a piece for each spot, see it worn, then add one piece or the whole look.</p></div>')
        btn = "btn btn-ink btn-block"
    else:
        head = ('<div><span class="dash"></span><h2 class="display">Build your look</h2>'
                '<p>Pick a piece for each spot, see it worn, then add one piece or the whole look.</p></div>')
        btn = "btn btn-dark btn-block"
    return f'''    <section class="section look-builder lb-{style}" id="look-builder" style="padding-top:0">
      <div class="wrap"><div class="lb-card">
        <div class="lb-head reveal">
          {head}
          <div class="lb-switch" role="tablist" aria-label="Look">
            <button class="on" type="button" role="tab" aria-selected="true" data-look-set="her">Her look</button>
            <button type="button" role="tab" aria-selected="false" data-look-set="his">His look</button>
          </div>
        </div>
        <div class="lb-grid">
          <div class="lb-tiles lb-n{len(look["slots"])}" id="lb-tiles">{tiles}</div>
          <div class="lb-panel">
            <div id="lb-slots">{slots}</div>
            {gift_row(ctx)}
            <div class="lb-total"><span id="lb-total-label">Full look</span><span><del id="lb-reg">{rs(reg)}</del><b id="lb-sum">{rs(total)}</b></span></div>
            <button class="{btn}" type="button" id="lb-all" data-add-set="{ids}" data-pack="none">{I["bag"]} Add full look to bag</button>
          </div>
        </div>
      </div></div>
    </section>'''
