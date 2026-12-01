"""One-off: redesigned account page (login / sign-up + demo dashboard) and footer pinned to the bottom.
Run from repo root."""

def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert old in s, (path, old[:80])
    open(path, "w", encoding="utf-8", newline="\n").write(s.replace(old, new, 1))

P = "tools/genz/pages.py"
s = open(P, encoding="utf-8").read()
a = s.index("# ---------------------------------------------------------------- Account")
b = s.index("# ---------------------------------------------------------------- Track order")
NEW = '''# ---------------------------------------------------------------- Account
def account(T, ctx):
    eye = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>')
    visual = getattr(T, "account_img", "img/generated/col-women.webp")

    def pw(fid, ac):
        return (f'<div class="pw-wrap"><input id="{fid}" type="password" autocomplete="{ac}" required minlength="6">'
                f'<button class="pw-eye" type="button" data-pw-toggle="{fid}" aria-label="Show password" aria-pressed="false">{eye}</button></div>')

    body = f\'\'\'
  <div class="wrap pg">
    {crumbs(ctx, [("My account", None)])}
    <h1 class="sr-only">My account</h1>

    <section class="acct" id="acct-auth">
      <div class="acct-visual">
        <img src="{ctx.img(visual)}" alt="" width="800" height="1000" loading="lazy">
        <div class="acct-visual-text">
          <span class="pg-kicker">Gen Z club</span>
          <h2 class="pg-title">Your jewellery, your account.</h2>
          <ul class="ticks light">
            <li>{I["check"]} Track every order in one place</li>
            <li>{I["check"]} Faster checkout, address saved</li>
            <li>{I["check"]} Wishlist on all your devices</li>
            <li>{I["check"]} First to know about new drops</li>
          </ul>
        </div>
      </div>

      <div class="acct-card">
        <div class="tabs" role="tablist">
          <button class="tab on" type="button" role="tab" aria-selected="true" aria-controls="tab-login" id="t-login" data-tab="login">Log in</button>
          <button class="tab" type="button" role="tab" aria-selected="false" aria-controls="tab-register" id="t-register" data-tab="register">Create account</button>
        </div>

        <form class="tab-panel" id="tab-login" role="tabpanel" aria-labelledby="t-login" data-acct-form="login" novalidate>
          <h2 class="acct-h">Welcome back 👋</h2>
          <p class="acct-sub">Log in with the mobile number you order with.</p>
          <div class="field"><label for="l-user">Mobile number or email</label><input id="l-user" type="text" autocomplete="username" placeholder="03XX XXXXXXX" required></div>
          <div class="field"><label for="l-pass">Password</label>{pw("l-pass", "current-password")}</div>
          <div class="acct-row">
            <label class="chk"><input type="checkbox" checked> Keep me logged in</label>
            <button class="link-btn" type="button" data-forgot>Forgot password?</button>
          </div>
          <button class="{T.btn["primary"]} btn-block" type="submit">Log in</button>
          <p class="acct-err" data-acct-err hidden></p>
        </form>

        <form class="tab-panel" id="tab-register" role="tabpanel" aria-labelledby="t-register" data-acct-form="register" novalidate hidden>
          <h2 class="acct-h">Join Gen Z ✨</h2>
          <p class="acct-sub">Takes 20 seconds. No spam, promise.</p>
          <div class="field"><label for="r-name">Full name</label><input id="r-name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="r-phone">Mobile number</label><input id="r-phone" type="tel" autocomplete="tel" placeholder="03XX XXXXXXX" required></div>
          <div class="field"><label for="r-email">Email <span class="opt">(optional)</span></label><input id="r-email" type="email" autocomplete="email"></div>
          <div class="field"><label for="r-pass">Password <span class="opt">(6+ characters)</span></label>{pw("r-pass", "new-password")}</div>
          <button class="{T.btn["primary"]} btn-block" type="submit">Create account</button>
          <p class="acct-err" data-acct-err hidden></p>
        </form>

        <div class="acct-or"><span>or</span></div>
        <a class="wa-order" href="https://wa.me/{STORE["wa"]}" rel="noopener">{I["wa"]} Need help? WhatsApp us</a>
        <p class="acct-guest">Just want to order? <a href="shop.html">Check out as a guest</a> — no account needed.</p>
        <p class="notice" data-demo-notice hidden></p>
      </div>
    </section>

    <section class="dash" id="acct-dash" hidden>
      <div class="dash-head">
        <div><span class="pg-kicker">My account</span><h2 class="pg-title">Hi, <span data-user-name>there</span>!</h2>
          <p class="pg-sub" data-user-phone></p></div>
        <button class="{T.btn["secondary"]}" type="button" data-logout>Log out</button>
      </div>
      <div class="dash-grid">
        <div class="dash-card dash-orders">
          <h3>{I["box"]} Recent order</h3>
          <div data-dash-order><p class="muted">No orders yet. <a href="shop.html">Start shopping</a></p></div>
        </div>
        <a class="dash-card dash-link" href="wishlist.html"><h3>{I["heart"]} Wishlist</h3><p><b data-dash-wish>0</b> saved pieces</p><span class="dash-go">View {I["arrow"]}</span></a>
        <a class="dash-card dash-link" href="cart.html"><h3>{I["bag"]} Bag</h3><p><b data-dash-bag>0</b> items waiting</p><span class="dash-go">Checkout {I["arrow"]}</span></a>
        <div class="dash-card"><h3>{I["pin"]} Saved address</h3><p data-dash-addr class="muted">Your address will be saved after your first order.</p></div>
        <a class="dash-card dash-link" href="track-order.html"><h3>{I["truck"]} Track an order</h3><p>Check where your parcel is.</p><span class="dash-go">Track {I["arrow"]}</span></a>
        <a class="dash-card dash-link" href="https://wa.me/{STORE["wa"]}" rel="noopener"><h3>{I["wa"]} Help</h3><p>Chat with us on WhatsApp.</p><span class="dash-go">{STORE["phone"]} {I["arrow"]}</span></a>
      </div>
      <p class="demo-note">Prototype: this account lives only in your browser. Real accounts will use WooCommerce.</p>
    </section>
  </div>\'\'\'
    return dict(title="My account | Gen Z Jewellery", desc="Log in or create an account.", body=body, cls="page-account", noindex=True)


'''
s = s[:a] + NEW + s[b:]
open(P, "w", encoding="utf-8", newline="\n").write(s)

# design-specific side image
sub("tools/genz/theme_social.py", 'about_img = "img/generated/hero-v2.webp"', 'about_img = "img/generated/hero-v2.webp"\naccount_img = "img/generated/reel-1.webp"')
sub("tools/genz/theme_bold.py", 'about_img = "img/generated/col-women.webp"', 'about_img = "img/generated/col-women.webp"\naccount_img = "img/generated/col-new.webp"')

# ---------- JS ----------
J = "frontend/assets/js/app.js"
s = open(J, encoding="utf-8").read()
old_start = s.index('  $$("[data-demo-form]").forEach(function (f) {')
old_end = s.index("  var tf = $(\"#track-form\");")
NEWJS = r'''  /* Account (prototype): demo login stored in this browser */
  var USER = "genz_user";
  function paintAccount() {
    var auth = $("#acct-auth"), dash = $("#acct-dash");
    if (!auth) return;
    var u = load(USER, null);
    auth.hidden = !!u; dash.hidden = !u;
    if (!u) return;
    setText2("[data-user-name]", (u.name || "there").split(" ")[0]);
    setText2("[data-user-phone]", u.phone || "");
    setText2("[data-dash-wish]", wish.length);
    setText2("[data-dash-bag]", totals().count);
    var o = load("genz_last_order", null), box = $("[data-dash-order]");
    if (o && box) {
      box.innerHTML = '<div class="dash-order"><b>#' + esc(o.number) + '</b><span>' + new Date(o.date).toLocaleDateString("en-PK", { day: "numeric", month: "short", year: "numeric" }) +
        '</span><span class="dash-status">Order placed</span><b>' + rs(o.total) + '</b></div>' +
        '<a class="dash-receipt" href="thank-you.html">View receipt</a>';
      setText2("[data-dash-addr]", o.name + " · " + o.address + ", " + o.city + " · " + o.phone);
      var a = $("[data-dash-addr]"); if (a) a.classList.remove("muted");
    }
  }
  function setText2(sel, v) { $$(sel).forEach(function (el) { el.textContent = v; }); }
  $$("[data-acct-form]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var err = $("[data-acct-err]", f), kind = f.getAttribute("data-acct-form"), msg = "";
      var phoneRe = /^(\+92|0092|0)?3\d{2}[ -]?\d{7}$/, emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
      if (kind === "login") {
        var user = $("#l-user").value.trim(), pass = $("#l-pass").value;
        if (!phoneRe.test(user) && !emailRe.test(user)) msg = "Enter your mobile number (03XX XXXXXXX) or email.";
        else if (pass.length < 6) msg = "Password must be at least 6 characters.";
        if (!msg) { var last = load("genz_last_order", null); save(USER, { name: last && last.name || "", phone: user }); }
      } else {
        var nm = $("#r-name").value.trim(), ph = $("#r-phone").value.trim(), em = $("#r-email").value.trim(), pw2 = $("#r-pass").value;
        if (nm.length < 3) msg = "Please enter your full name.";
        else if (!phoneRe.test(ph)) msg = "Enter a valid mobile number, e.g. 0335 3210988.";
        else if (em && !emailRe.test(em)) msg = "Enter a valid email or leave it empty.";
        else if (pw2.length < 6) msg = "Password must be at least 6 characters.";
        if (!msg) save(USER, { name: nm, phone: ph, email: em });
      }
      err.hidden = !msg; err.textContent = msg;
      if (!msg) { paintAccount(); window.scrollTo(0, 0); }
    });
  });
  document.addEventListener("click", function (e) {
    var t = e.target.closest("[data-pw-toggle],[data-forgot],[data-logout]");
    if (!t) return;
    if (t.hasAttribute("data-pw-toggle")) {
      var inp = document.getElementById(t.getAttribute("data-pw-toggle")), show = inp.type === "password";
      inp.type = show ? "text" : "password"; t.setAttribute("aria-pressed", show); t.setAttribute("aria-label", show ? "Hide password" : "Show password");
    } else if (t.hasAttribute("data-forgot")) {
      var n = $("[data-demo-notice]"); n.hidden = false;
      n.innerHTML = 'Forgot your password? WhatsApp us at <b>0335 3210988</b> and we\'ll help you reset it. (Prototype: automatic reset comes with WordPress.)';
    } else if (t.hasAttribute("data-logout")) {
      try { localStorage.removeItem(USER); } catch (err) {}
      paintAccount();
    }
  });
  paintAccount();
'''
s = s[:old_start] + NEWJS + s[old_end:]
open(J, "w", encoding="utf-8", newline="\n").write(s)

# ---------- CSS ----------
C = "frontend/assets/css/pages.css"
s = open(C, encoding="utf-8").read()
s += '''
/* ---------- Layout: footer always at the bottom ---------- */
body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; }
body > main { flex: 1 0 auto; }

/* ---------- Account ---------- */
.acct { display: grid; gap: 0; max-width: 1040px; margin: 0 auto; background: #fff; border: 1px solid var(--pg-line); border-radius: var(--pg-radius-lg); overflow: hidden; box-shadow: 0 16px 50px rgba(0,0,0,.06); }
.acct-visual { position: relative; min-height: 220px; background: #111; color: #fff; }
.acct-visual img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.acct-visual::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.05) 20%, rgba(0,0,0,.75)); }
.acct-visual-text { position: relative; z-index: 2; display: flex; flex-direction: column; justify-content: flex-end; height: 100%; padding: 22px; }
.acct-visual .pg-kicker { color: rgba(255,255,255,.85); }
.acct-visual .pg-title { font-size: 30px; margin-bottom: 12px; color: #fff; }
.ticks.light { margin: 0; }
.ticks.light li { color: #fff; font-size: 14px; }
.ticks.light svg { color: #7ef0b0; }
.acct-card { padding: 24px 22px; }
.acct-h { margin: 0 0 4px; font-size: 22px; font-weight: 700; }
.acct-sub { margin: 0 0 18px; color: var(--pg-muted); font-size: 14px; }
.acct-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin: -2px 0 16px; font-size: 13px; }
.chk { display: inline-flex; align-items: center; gap: 8px; cursor: pointer; }
.chk input { width: 18px; height: 18px; accent-color: var(--pg-ink); }
.link-btn { font-size: 13px; font-weight: 600; text-decoration: underline; color: var(--pg-ink); }
.pw-wrap { position: relative; }
.pw-wrap input { padding-right: 48px; }
.pw-eye { position: absolute; right: 6px; top: 50%; transform: translateY(-50%); width: 38px; height: 38px; display: grid; place-items: center; color: var(--pg-muted); border-radius: 50%; }
.pw-eye:hover { background: var(--pg-soft); color: var(--pg-ink); }
.pw-eye[aria-pressed="true"] { color: var(--pg-ink); }
.pw-eye svg { width: 20px; height: 20px; }
.acct-err { margin: 12px 0 0; padding: 10px 12px; border-radius: var(--pg-radius); background: rgba(229, 38, 47, .08); color: var(--pg-sale); font-size: 13px; font-weight: 500; }
.acct-or { display: flex; align-items: center; gap: 12px; margin: 20px 0 6px; color: var(--pg-muted); font-size: 12px; text-transform: uppercase; letter-spacing: .12em; }
.acct-or::before, .acct-or::after { content: ""; flex: 1; height: 1px; background: var(--pg-line); }
.acct-guest { margin: 14px 0 0; text-align: center; font-size: 13px; color: var(--pg-muted); }
.acct-guest a { color: var(--pg-ink); font-weight: 600; text-decoration: underline; }

.dash { max-width: 1040px; margin: 0 auto; }
.dash-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: end; gap: 14px; margin-bottom: 20px; }
.dash-grid { display: grid; gap: 12px; }
.dash-card { display: flex; flex-direction: column; gap: 6px; padding: 18px; background: #fff; border: 1px solid var(--pg-line); border-radius: var(--pg-radius-lg); transition: transform .15s, box-shadow .15s; }
.dash-card h3 { display: flex; align-items: center; gap: 8px; margin: 0 0 4px; font-size: 15px; font-weight: 700; }
.dash-card h3 svg { width: 20px; height: 20px; }
.dash-card p { margin: 0; font-size: 14px; }
.dash-link:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(0,0,0,.06); }
.dash-go { margin-top: auto; display: inline-flex; align-items: center; gap: 6px; font-size: 13px; font-weight: 700; }
.dash-go svg { width: 16px; height: 16px; }
.muted { color: var(--pg-muted); }
.muted a { text-decoration: underline; color: var(--pg-ink); }
.dash-order { display: grid; grid-template-columns: 1fr auto; gap: 4px 10px; padding: 10px 12px; background: var(--pg-soft); border-radius: var(--pg-radius); font-size: 14px; }
.dash-status { color: #12955a; font-weight: 600; font-size: 13px; }
.dash-receipt { font-size: 13px; font-weight: 700; text-decoration: underline; margin-top: 4px; }
@media (min-width: 800px) {
  .acct { grid-template-columns: 1fr 1.05fr; min-height: 560px; }
  .acct-visual { min-height: 100%; }
  .acct-visual-text { padding: 34px; }
  .acct-visual .pg-title { font-size: 40px; }
  .acct-card { padding: 36px 40px; }
  .dash-grid { grid-template-columns: repeat(3, 1fr); }
  .dash-orders { grid-row: span 2; }
}
'''
open(C, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
