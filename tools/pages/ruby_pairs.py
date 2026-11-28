"""List unique auto ruby pairs on built pages (manual {x|y} ones excluded) for proofreading."""
import sys, re, glob, importlib, html
from lang_common import _fix
def manual(n, lang):
    U = importlib.import_module(f"{lang}_units.u{n}").U
    s = repr(U)
    return set(re.findall(r"\{([^}|]+)\|([^}]+)\}", s))
for n in sys.argv[1:]:
    page = open(f"../../courses/japanese/ja-{n}.html").read()
    man = manual(n, "ja")
    pairs = {}
    for b, r in re.findall(r"<ruby>([^<]+)<rt>([^<]+)</rt></ruby>", page):
        b, r = html.unescape(b), html.unescape(r)
        if (b, r) in man: continue
        pairs[(b, r)] = pairs.get((b, r), 0) + 1
    print(f"ja-{n}:", "  ".join(f"{b}={r}" for (b, r) in sorted(pairs)))
for n in sys.argv[1:]:
    page = open(f"../../courses/japanese/ja-{n}.html").read()
    txt = re.sub(r"<script.*?</script>", "", page, flags=re.S)
    leaks = re.findall(r"\{[^}<\s]{1,8}\|[^}<]{1,12}\}|\[\[.{0,20}", txt)
    js = re.findall(r"\{[^}<\"]{1,8}\|[^}<\"]{1,12}\}|\[\[[^\]\"]{0,20}\]\]", "".join(re.findall(r"<script type=\"application/json\".*?</script>", page, flags=re.S)))
    if leaks or js: print(f"ja-{n} LEAKS:", leaks[:5], js[:5])
