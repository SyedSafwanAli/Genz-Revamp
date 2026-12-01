"""One-off: present SEO copy as tidy cards + 2-column FAQ instead of a wall of text (run from repo root)."""
P = "tools/genz/pages.py"
s = open(P, encoding="utf-8").read()
a = s.index("def seo_block(T, ctx, s, home=False):")
b = s.index("def home_ld(ctx, hs):")
NEW = '''def seo_block(T, ctx, s, home=False):
    """SEO copy shown as cards (one per <h2> section), category links and a 2-column FAQ."""
    if not s:
        return ""
    body = s.get("body_html", "")
    parts = re.split(r"<h2>(.*?)</h2>", body)
    lead = parts[0].strip()
    secs = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]
    cards = "".join(
        f'<article class="seo-card"><span class="seo-num">{n:02d}</span><h3>{t}</h3>{c}</article>'
        for n, (t, c) in enumerate(secs, 1))
    title = s.get("h2") or ("About this collection" if not home else "About Gen Z Jewellery")
    cats = [("new", "New arrivals"), ("women", "Women"), ("men", "Men"), ("islamic", "Islamic"), ("necklaces", "Necklaces"),
            ("chains", "Chains"), ("bracelets", "Bracelets"), ("bangles", "Bangles"), ("earrings", "Earrings"),
            ("under999", "Under Rs 1,000"), ("sale", "Sale")]
    links = ('<div class="seo-links-wrap"><span class="seo-links-h">Shop by category</span><nav class="seo-links" aria-label="Shop by category">'
             + "".join(f'<a href="{ctx.R}shop.html?c={k}">{e(l)}</a>' for k, l in cats) + '</nav></div>')
    faq = s.get("faq", [])
    faq_html_ = (f\'\'\'<div class="seo-faq">
          <h2 class="pg-title sm">Frequently asked questions</h2>
          <div class="seo-faq-grid">{faq_html(faq)}</div>
        </div>\'\'\' if faq else "")
    return f\'\'\'
    <section class="seo-block">
      <div class="wrap">
        <header class="seo-head">
          <span class="pg-kicker">{"Gen Z Jewellery" if home else "Buying guide"}</span>
          <h2 class="pg-title">{e(title)}</h2>
          {f'<div class="seo-lead">{lead}</div>' if lead else ""}
        </header>
        <div class="seo-cards">{cards}</div>
        {links}
        {faq_html_}
      </div>
    </section>\'\'\'


'''
s = s[:a] + NEW + s[b:]
open(P, "w", encoding="utf-8", newline="\n").write(s)

C = "frontend/assets/css/pages.css"
c = open(C, encoding="utf-8").read()
c += '''
/* ---------- SEO block: cards layout (overrides the earlier text layout) ---------- */
.seo-block { padding: 56px 0 64px; background: var(--pg-soft); border-top: 0; }
.seo-head { text-align: center; max-width: 760px; margin: 0 auto 28px; }
.seo-head .pg-title { font-size: 30px; line-height: 1.08; margin: 6px 0 0; }
.seo-lead { margin-top: 12px; color: var(--pg-muted); font-size: 15px; }
.seo-cards { display: grid; gap: 14px; }
.seo-card { position: relative; background: #fff; border: 1px solid var(--pg-line); border-radius: var(--pg-radius-lg); padding: 22px 22px 18px; }
.seo-num { display: inline-grid; place-items: center; width: 34px; height: 34px; border-radius: 50%; background: var(--pg-ink); color: #fff; font-size: 12px; font-weight: 800; margin-bottom: 12px; }
html[data-theme="bold"] .seo-num { background: var(--pg-accent); color: var(--pg-ink); }
html[data-theme="social"] .seo-num { background: var(--pg-accent); }
.seo-card h3 { margin: 0 0 8px; font-size: 17px; font-weight: 700; line-height: 1.3; }
.seo-card p { margin: 0 0 8px; font-size: 14px; line-height: 1.65; color: #444; }
.seo-card ul { margin: 0 0 8px; padding-left: 18px; font-size: 14px; color: #444; }
.seo-card strong { color: var(--pg-ink); }
.seo-links-wrap { margin: 28px 0 8px; text-align: center; }
.seo-links-h { display: block; margin-bottom: 12px; font-size: 12px; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: var(--pg-muted); }
.seo-links { justify-content: center; margin: 0; }
.seo-links a { background: #fff; }
.seo-faq { margin-top: 40px; }
.seo-faq > .pg-title { text-align: center; margin-bottom: 18px; }
.seo-faq-grid { display: grid; gap: 10px; }
.seo-faq details { background: #fff; border: 1px solid var(--pg-line) !important; border-radius: var(--pg-radius-lg); padding: 0 18px; align-self: start; }
.seo-faq summary { padding: 16px 0; }
.seo-faq details[open] { box-shadow: 0 6px 20px rgba(0,0,0,.05); }
@media (min-width: 800px) {
  .seo-head .pg-title { font-size: 40px; }
  .seo-cards { grid-template-columns: repeat(2, 1fr); gap: 18px; }
  .seo-faq-grid { grid-template-columns: repeat(2, 1fr); gap: 12px 18px; }
}
@media (min-width: 1100px) {
  .seo-cards:has(> .seo-card:nth-child(3):last-child) { grid-template-columns: repeat(3, 1fr); }
}
'''
open(C, "w", encoding="utf-8", newline="\n").write(c)
print("patched")
