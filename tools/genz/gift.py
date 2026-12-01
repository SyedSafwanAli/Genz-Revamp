"""Gift packaging + note card UI, shared by cart, checkout and both designs. app.js keeps every copy in sync."""
from .common import GIFT, GIFT_NOTE_MAX, I, e, rs


def price_label(p):
    return "Free" if not p else f"+ {rs(p)}"


def gift_ui(ctx, uid, heading_tag="h2", numbered=None):
    opts = []
    for g in GIFT:
        visual = (f'<img src="{ctx.A}{g["img"]}" alt="" width="64" height="64" loading="lazy">' if g["img"]
                  else f'<span class="go-none">{I["box"]}</span>')
        opts.append(
            f'<label class="gift-opt"><input type="radio" name="{uid}-pack" value="{g["key"]}"{" checked" if g["key"] == "none" else ""} data-gift-pack>'
            f'<span class="go-box">{visual}<span class="go-text"><strong>{e(g["label"])}</strong><small>{e(g["desc"])}</small></span>'
            f'<b class="go-price">{price_label(g["price"])}</b></span></label>')
    num = f'<span class="num">{numbered}</span> ' if numbered else ""
    return f'''<section class="gift" id="gift" data-gift-ui>
          <{heading_tag} class="gift-title">{num}{I["gift"]} Sending a gift? <span class="opt">(optional)</span></{heading_tag}>
          <p class="gift-sub">Pick gift packaging and add a free note card to go with the parcel.</p>
          <div class="gift-opts" role="radiogroup" aria-label="Gift packaging">{"".join(opts)}</div>
          <label class="gift-toggle"><input type="checkbox" data-gift-note-on> <img src="{ctx.A}img/gift/card.webp" alt="" width="44" height="44" loading="lazy"> <span>Add a free note card <small>Your message goes in the parcel</small></span></label>
          <div class="gift-note" data-gift-note-fields hidden>
            <div class="gn-form">
              <div class="field"><label for="{uid}-to">To</label><input id="{uid}-to" type="text" maxlength="40" placeholder="e.g. Ayesha" data-gift-field="to"></div>
              <div class="field"><label for="{uid}-msg">Your message</label>
                <textarea id="{uid}-msg" rows="3" maxlength="{GIFT_NOTE_MAX}" placeholder="Happy birthday! Hope you love it ✨" data-gift-field="note"></textarea>
                <small class="hint"><span data-gift-count>0</span>/{GIFT_NOTE_MAX}</small></div>
              <div class="field"><label for="{uid}-from">From</label><input id="{uid}-from" type="text" maxlength="40" placeholder="e.g. Sara" data-gift-field="from"></div>
            </div>
            <div class="gn-card" aria-hidden="true">
              <span class="gn-to">To <b data-gift-show="to">…</b></span>
              <p data-gift-show="note">Your message will appear here.</p>
              <span class="gn-from">— <b data-gift-show="from">…</b></span>
            </div>
          </div>
        </section>'''


SUM_ROW = ('<div class="sum-row" data-sum-row="gift" hidden><span data-gift-label>Gift packaging</span><b data-sum="gift">Free</b></div>')
