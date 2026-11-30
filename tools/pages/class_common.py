"""Helpers for the "My class" version of AP Physics 1: pages that follow the class's own unit order,
mixing new sections (g = 9.8 m/s²) with chapters taken from the AP-order pages (g = 10 m/s²)."""
import re, json, html as H
from gen_unit import page, box

ROOT = "/home/claude/ap-physics-study/courses/ap-physics-1/"
CLASS_G_NOTE = ("Your class uses <b>g = 9.8 m/s²</b>, with up as positive, so a falling object has a = −9.8 m/s². Every section written for this page uses 9.8. "
                "Chapters marked <b>AP version</b> come from the AP-order pages, which round g to 10 m/s² (the AP exam allows that), so their numbers come out about 2% different. The method is identical.")

def S(spec):
    """An animation spec that uses the class's g."""
    d = dict(spec); d["g"] = 9.8; return d

def ext_link(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'

_cache = {}
def _src(unit):
    if unit not in _cache:
        _cache[unit] = open(ROOT + unit + ".html", encoding="utf-8").read()
    return _cache[unit]

def _chapter_html(unit, cid):
    s = _src(unit)
    a = s.index(f'<div class="chapter" id="{cid}"')
    nxt = [m.start() for m in re.finditer(r'<div class="chapter" id=', s) if m.start() > a]
    end = nxt[0] if nxt else s.index("</main>")
    return s[a:end].rstrip()

def _data_block(unit, did):
    s = _src(unit)
    m = re.search(r'<script type="application/json" id="' + re.escape(did) + r'">\n(.*?)\n</script>', s, re.S)
    return json.loads(m.group(1).replace("<\\/", "</"))

class APChapters:
    """Collects chapters copied from AP pages, plus the quiz/exam data they need."""
    def __init__(self):
        self.data, self.sources = {}, {}
    def take(self, unit, cid, title=None, short=None, note=True):
        h = _chapter_html(unit, cid)
        if title: h = re.sub(r'data-title="[^"]*"', f'data-title="{H.escape(title)}"', h, count=1)
        if short: h = re.sub(r'data-short="[^"]*"', f'data-short="{H.escape(short)}"', h, count=1)
        for did in re.findall(r'data-src="([^"]+)"', h):
            self.data[did] = _data_block(unit, did)
        self.sources[cid] = unit
        if note:
            n = f'<p class="ap-from"><span>AP version</span>This chapter comes from <a href="{unit}.html#{cid}">AP {unit.replace("unit-", "Unit ")}</a>, which uses g = 10 m/s².</p>'
            h = re.sub(r'(<div class="chapter"[^>]*>\n?)', r"\1" + n.replace("\\", "\\\\") + "\n", h, count=1)
        return h

def fix_anchors(page_html, sources):
    """Links like href="#review-u2" that point at chapters/sections not on this page go to the AP page instead."""
    ids = set(re.findall(r'\sid="([^"]+)"', page_html))
    def unit_of(target):
        for cid, unit in sources.items():
            if target in re.findall(r'\sid="([^"]+)"', _src(unit)): return unit
        for unit in ("unit-1", "unit-2", "unit-3", "unit-4", "unit-5"):
            if f'id="{target}"' in _src(unit): return unit
        return None
    def rep(m):
        t = m.group(1)
        if t in ids: return m.group(0)
        u = unit_of(t)
        return f'href="{u}.html#{t}"' if u else m.group(0)
    return re.sub(r'href="#([^"]+)"', rep, page_html)

def class_page(n, name, h1, intro, desc, chapters, data, extra_js=(), sources=None):
    html = page(f"class-{n}", f"AP Physics 1 (My class) Unit {n}: {name}", f"AP Physics 1 · My class · Unit {n}", h1, intro, desc,
                chapters, data, footer="Margin · AP Physics 1 · My class · g = 9.8 m/s²", extra_js=extra_js)
    html = re.sub(r'<table class="tbl">(.*?)</table>', r'<div class="tblwrap"><table>\1</table></div>', html, flags=re.S)
    return fix_anchors(html, sources or {})

# ---------- small SVG line graphs for motion-graph sections ----------
def svg_graph(pts, ylab, xmax, ymin, ymax, color="#FFC857", w=300, h=170, label=None, curve=None):
    """pts: list of (t, y) joined by straight lines; curve: list of (t, y) drawn smoothly instead."""
    L, R, T, B = 40, 12, 14, 28
    X = lambda t: L + (w - L - R) * t / xmax
    Y = lambda y: T + (h - T - B) * (ymax - y) / (ymax - ymin)
    grid = "".join(f'<line x1="{X(t):.1f}" y1="{T}" x2="{X(t):.1f}" y2="{h - B}" stroke="rgba(255,255,255,.08)"/>' for t in range(1, int(xmax) + 1))
    zero = f'<line x1="{L}" y1="{Y(0):.1f}" x2="{w - R}" y2="{Y(0):.1f}" stroke="rgba(255,255,255,.45)"/>' if ymin < 0 < ymax else ""
    path = curve or pts
    d = "M" + " L".join(f"{X(t):.1f},{Y(y):.1f}" for t, y in path)
    ticks = "".join(f'<text x="{X(t):.1f}" y="{h - B + 15}" font-size="10" fill="#A3B0D0" text-anchor="middle">{t}</text>' for t in range(0, int(xmax) + 1))
    yt = "".join(f'<text x="{L - 6}" y="{Y(v) + 3:.1f}" font-size="10" fill="#A3B0D0" text-anchor="end">{v:g}</text>' for v in sorted({ymin, 0, ymax}))
    return (f'<svg viewBox="0 0 {w} {h}" class="kgraph" role="img" aria-label="{H.escape(label or ylab + " graph")}">'
            f'<line x1="{L}" y1="{T}" x2="{L}" y2="{h - B}" stroke="rgba(255,255,255,.45)"/><line x1="{L}" y1="{h - B}" x2="{w - R}" y2="{h - B}" stroke="rgba(255,255,255,.45)"/>'
            f'{grid}{zero}<path d="{d}" fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"/>{ticks}{yt}'
            f'<text x="{L + 4}" y="{T + 2}" font-size="11" fill="#EEF3FF" font-weight="700">{ylab}</text><text x="{w - R}" y="{h - 4}" font-size="10" fill="#A3B0D0" text-anchor="end">t (s)</text></svg>')
