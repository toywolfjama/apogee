"""Labeled code: every marked part of a Java snippet gets a numbered label and an explanation.
Mark parts as [[text|key]]. Each key maps to (title, explanation, category, group).
Categories color the label: mod (keywords/modifiers), type, name, param, stmt, struct."""
import re, html
from cs_common import hl

SEG = re.compile(r"\[\[(.+?)\|(\w+)\]\]", re.S)
CATS = [("mod", "keyword"), ("type", "type"), ("name", "name"), ("param", "parameter or argument"), ("stmt", "statement"), ("struct", "structure")]

def strip(src):
    return SEG.sub(lambda m: m.group(1), src)

def labeled(src, labels, caption):
    src = src.strip("\n")
    order, first = [], {}
    for m in SEG.finditer(src):
        k = m.group(2)
        assert k in labels, f"no label for {k}"
        if k not in order:
            order.append(k); first[k] = m.group(1)
    unused = set(labels) - set(order)
    assert not unused, f"labels never used: {unused}"
    num = {k: i + 1 for i, k in enumerate(order)}
    out, pos = [], 0
    for m in SEG.finditer(src):
        out.append(hl(src[pos:m.start()]))
        t, k = m.group(1), m.group(2)
        title, cat = labels[k][0], labels[k][2]
        out.append(f'<span class="ana-s ana-{cat}" data-k="{num[k]}" tabindex="0" title="{num[k]}. {html.escape(title)}">{hl(t)}<sup class="ana-n" aria-hidden="true">{num[k]}</sup></span>')
        pos = m.end()
    out.append(hl(src[pos:]))
    side, group = [], None
    for k in order:
        title, expl, cat, g = labels[k][:4]
        if g and g != group:
            side.append(f'<div class="ana-g">// {html.escape(g)}</div>'); group = g
        tok = labels[k][4] if len(labels[k]) > 4 else first[k]
        side.append(f'<div class="ana-i ana-{cat}" data-k="{num[k]}" tabindex="0"><span class="ana-b">{num[k]}</span>'
                    f'<div class="ana-t"><code>{html.escape(tok)}</code> <b>{html.escape(title)}</b><p>{expl}</p></div></div>')
    present = {labels[k][2] for k in order}
    chips = "".join(f'<span class="ana-chip ana-{c}">{n}</span>' for c, n in CATS if c in present)
    return (f'<figure class="ana"><figcaption class="ana-bar"><span>{caption}</span><span class="ana-chips">{chips}'
            f'<button type="button" class="ana-tog" aria-pressed="true">Numbers on</button></span></figcaption>'
            f'<div class="ana-grid"><pre class="code"><code>{"".join(out)}</code></pre>'
            f'<div class="ana-side"><div class="ana-now" aria-live="polite">Point at or tap any underlined part of the code to see what it is.</div>'
            f'<div class="ana-key">{"".join(side)}</div></div></div></figure>')
