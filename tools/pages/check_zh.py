"""List readings of polyphonic characters on built Mandarin pages, with a little context, for proofreading."""
import sys, re, html
from pypinyin.pinyin_dict import pinyin_dict
POLY = {chr(k) for k, v in pinyin_dict.items() if len(set(v.split(","))) > 1}
for n in sys.argv[1:]:
    page = open(f"../../courses/chinese/zh-{n}.html").read()
    spans = re.findall(r'<span class="zh[^"]*" lang="zh-TW">(.*?)</span>', page)
    seen = {}
    for sp in spans:
        toks = re.findall(r'<ruby>(.)<rt data-py="([^"]*)"', sp)
        sent = "".join(t[0] for t in toks)
        for i, (c, p) in enumerate(toks):
            if c in POLY and (c, p) not in seen: seen[(c, p)] = sent[max(0, i - 3): i + 4]
    leaks = re.findall(r"\{[^}<]{1,8}\|[^}<]{1,20}\}|\[\[.{0,15}", re.sub(r"<script.*?</script>", "", page, flags=re.S))
    print(f"zh-{n}:", "  ".join(f"{c}={p}({ctx})" for (c, p), ctx in sorted(seen.items())), ("LEAKS " + str(leaks[:5])) if leaks else "")
