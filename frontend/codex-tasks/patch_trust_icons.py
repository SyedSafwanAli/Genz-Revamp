"""One-off patch: replace emoji in the trust strip with line icons (run from frontend/)."""

def ic(body):
    return ('<span class="t-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + body + '</svg></span>')

CASH = ic('<rect x="2.5" y="6" width="19" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.8"/><path d="M6 9.5v.01M18 14.5v.01"/>')
TRUCK = ic('<path d="M2.5 6.5h11v9h-11z"/><path d="M13.5 9.5h4l3 3.2v2.8h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>')
RETURN = ic('<path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5L4 9l4 4"/>')
WA = ('<span class="t-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg></span>')

p = 'codex-tasks/build_home_v2.py'
s = open(p, encoding='utf-8').read()
for emoji, icon in [('💵', CASH), ('🚚', TRUCK), ('🔁', RETURN), ('💬', WA)]:
    old = f'<span class="em" aria-hidden="true">{emoji}</span>'
    assert old in s, emoji
    s = s.replace(old, icon)
open(p, 'w', encoding='utf-8', newline='\n').write(s)

c = 'assets/css/style.css'
t = open(c, encoding='utf-8').read()
old = '.trust .em { display: block; font-size: 22px; margin-bottom: 6px; }'
assert old in t
t = t.replace(old, '''.trust .t-ic {
  width: 42px; height: 42px; border-radius: 50%; background: #fff; color: var(--ink);
  display: grid; place-items: center; margin-bottom: 10px; box-shadow: 0 2px 6px rgba(23, 18, 26, .08);
}
.trust .t-ic svg { width: 22px; height: 22px; }
.trust li:nth-child(4) .t-ic { color: #1fa855; }''')
open(c, 'w', encoding='utf-8', newline='\n').write(t)
print('patched')
