"""Print readings of every Japanese string with unmarked kanji, to proofread furigana."""
import sys, re, importlib
from lang_common import kana_reading, KANJI, _fix
seen = set()
def walk(o):
    if isinstance(o, str):
        for s in [o] + re.findall(r"\[\[(.+?)\]\]", o):
            if s is o and ("<" in s or re.search(r"[A-Za-z]{3}", s)): continue
            bare = re.sub(r"\{[^}|]+\|[^}]+\}", "", _fix(s))
            if KANJI.search(bare) and s not in seen:
                seen.add(s); print(" ", s[:60], "→", kana_reading(s)[:70])
    elif isinstance(o, (list, tuple)):
        for x in o: walk(x)
    elif isinstance(o, dict):
        for x in o.values(): walk(x)
for n in sys.argv[1:]:
    U = importlib.import_module(f"ja_units.u{n}").U
    print("== unit", n); walk(U["blocks"]); walk([x["q"] for x in U["quiz"]] if isinstance(U["quiz"][0], dict) else U["quiz"])
