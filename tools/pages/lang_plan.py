"""Build the character-trainer data and the daily-plan index for the language courses.

  assets/js/chars-ja.js   the 612 JLPT N5-N3 kanji, in course order, with memory hints
  assets/js/chars-zh.js   every character in TOCFL Novice-Level 3 words, in the order you meet them
  assets/js/lang-plan.js  lesson chapters per unit + flashcard totals, used by the daily plan

Memory hints come from makemeahanzi's dictionary.txt (LGPL-3.0): put it at /tmp/langdata/mmah/dictionary.txt.
Run from tools/pages after build_lang.py and the French course pages:  python3 lang_plan.py"""
import json, re, os, collections, html
from zhutil import zhuyin, tone_of, strip_tones

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")
JS = os.path.join(ROOT, "assets/js")
MMAH = "/tmp/langdata/mmah/dictionary.txt"
JPV = "/usr/local/lib/python3.13/site-packages/opencc/dictionary/JPVariants.txt"
IDS = set(chr(c) for c in range(0x2FF0, 0x2FFC)) | {"？"}

def decks(name):
    src = open(os.path.join(JS, name), encoding="utf-8").read()
    body = src[src.index("concat(") + 7: src.rindex(");")] if "concat(" in src else src[src.index("= [") + 2: src.rindex(";")]
    return {d["id"]: d for d in json.loads(body)}

def load_mmah():
    D = {}
    for line in open(MMAH, encoding="utf-8"):
        o = json.loads(line); D[o["character"]] = o
    return D

def first_sense(s, n=22):
    s = re.split(r"[;,]", (s or "").replace("\xa0", " "))[0].strip()
    s = re.sub(r"^(to|a|an|the) ", "", s) if len(s) > n else s
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0]

def clean(s): return re.sub(r"\s+", " ", (s or "").replace("\xa0", " ")).strip()

def hint(D, c, sound_of, older=None):
    """[kind, text] or None. kind: pic | idea | sound | parts"""
    o = D.get(c)
    if not o and older and older in D:
        h = hint(D, older, sound_of)
        return [h[0], f"Older form {older}: " + h[1]] if h else None
    if not o: return None
    e = o.get("etymology") or {}
    t = e.get("type")
    if t == "pictophonetic" and e.get("semantic") and e.get("phonetic"):
        sem, pho = e["semantic"], e["phonetic"]
        sh = clean(e.get("hint")) or first_sense((D.get(sem) or {}).get("definition"))
        rd = sound_of(pho)
        return ["sound", f"{sem}{' (' + sh + ')' if sh else ''} gives the meaning; {pho}{' (' + rd + ')' if rd else ''} gives the sound."]
    if t in ("pictographic", "ideographic") and e.get("hint"):
        txt = clean(e["hint"]); txt = txt[0].upper() + txt[1:]
        return ["pic" if t == "pictographic" else "idea", txt.rstrip(".") + "."]
    parts = [p for p in o.get("decomposition", "") if p not in IDS and p != c]
    named = [(p, first_sense((D.get(p) or {}).get("definition"))) for p in parts]
    named = [(p, m) for p, m in named if m]
    if len(named) >= 2:
        return ["parts", " + ".join(f"{p} {m}" for p, m in named) + "."]
    return None

def short_m(m, n=34):
    m = re.split(r";", m)[0].strip()
    return m if len(m) <= n else m[:n].rsplit(" ", 1)[0].rstrip(",(") + "…"

# ---------------- Japanese ----------------
def dedupe(ex):
    seen, out = set(), []
    for w, rd, m in ex:
        w = w.split(";")[0].strip()
        if w not in seen: seen.add(w); out.append((w, rd, m))
    return out

def ja_meaning(m):
    parts = [p.strip() for p in m.split(",") if p.strip() and not re.search(r"radical|\*\*|\(no\.", p)]
    return ", ".join(p.replace("japan", "Japan") for p in parts) or m

def kata(s): return "".join(chr(ord(ch) + 96) if "ぁ" <= ch <= "ゖ" else ch for ch in s)

def build_ja(D):
    J = decks("decks-ja.js")
    K = json.load(open("/tmp/langdata/kanji.json", encoding="utf-8"))
    old = {}
    for line in open(JPV, encoding="utf-8"):
        a, b = line.rstrip("\n").split("\t")[:2]
        for x in b.split(): old.setdefault(x, a)
    def sound(p):
        on = (K.get(p) or {}).get("readings_on") or []
        return kata(on[0]) if on else ""
    vocab = [c for d in ("ja-n5", "ja-n4", "ja-n3") for c in J[d]["cards"] if c.get("r")]
    def examples(k):
        seen, out = set(), []
        for c in vocab:
            w = c["w"].split(";")[0].strip()
            if k in w and w != k and w not in seen and len(w) <= 4:
                r = c["r"].split(";")[0].strip()
                if r.endswith("する") and not w.endswith("する"): r = r[:-2]
                seen.add(w); out.append([w, r, short_m(c["m"].split(",")[0] if len(c["m"]) > 34 else c["m"])])
            if len(out) == 3: break
        return out
    out, n_h = [], 0
    for lv, did in ((5, "ja-kanji-n5"), (4, "ja-kanji-n4"), (3, "ja-kanji-n3")):
        for c in J[did]["cards"]:
            h = hint(D, c["k"], sound, old.get(c["k"]))
            n_h += bool(h)
            r = {"c": c["k"], "m": ja_meaning(c["m"]), "on": [kata(x) for x in c["on"]][:3], "kun": c["kun"][:3], "s": c["s"], "l": lv, "o": did + "::" + c["id"],
                 "x": examples(c["k"]) or [[w, rd, short_m(m)] for w, rd, m in dedupe(c["ex"])][:3]}
            if h: r["h"] = h
            out.append(r)
    print("kanji", len(out), "with hints", n_h)
    return out

# ---------------- Chinese ----------------
def build_zh(D):
    Z = decks("decks-zh.js")
    words = [(lv, c) for lv, did in enumerate(("zh-l0", "zh-l1", "zh-l2", "zh-l3")) for c in Z[did]["cards"]]
    is_han = lambda ch: "一" <= ch <= "鿿" or "㐀" <= ch <= "䶿"
    order, info = [], {}
    for lv, w in words:
        syl = w["p"].split()
        aligned = len(syl) == len(w["w"])
        for i, ch in enumerate(w["w"]):
            if not is_han(ch): continue
            if ch not in info:
                info[ch] = {"lv": lv, "single": None, "rd": collections.Counter(), "first": {}, "words": []}; order.append(ch)
            I = info[ch]
            if len(w["w"]) == 1: I["single"] = I["single"] or w
            if aligned:
                s = syl[i]; I["rd"][s] += 1; I["first"].setdefault(s, w["w"])
            I["words"].append((w, syl[i] if aligned else None))
    sound_cache = {}
    def main_reading(ch):
        I = info[ch]
        if ch == "一": return "yī"
        if ch == "不": return "bù"
        if I["single"]: return I["single"]["p"]
        toned = [(n, s) for s, n in I["rd"].items() if tone_of(s) != 5]
        if toned: return sorted(toned, key=lambda x: -x[0])[0][1]
        if I["rd"]: return I["rd"].most_common(1)[0][0]
        py = (D.get(ch) or {}).get("pinyin") or [""]
        return py[0]
    for ch in order: sound_cache[ch] = main_reading(ch)
    def sound(p): return sound_cache.get(p) or ((D.get(p) or {}).get("pinyin") or [""])[0]
    out, n_h = [], 0
    for ch in order:
        I, p = info[ch], sound_cache[ch]
        base = strip_tones(p)
        m = I["single"]["m"] if I["single"] else clean((D.get(ch) or {}).get("definition"))
        if not m: m = short_m(I["words"][0][0]["m"])
        m = re.sub(r"\s*\(Taiwan pr\.\)", "", m)
        m = m if len(m) <= 60 else m[:60].rsplit(" ", 1)[0].rstrip(",;(") + "…"
        also = []
        if ch not in "一不":
            for s, n in I["rd"].most_common():
                if s != p and tone_of(s) != 5 and strip_tones(s) + str(tone_of(s)) != base + str(tone_of(p)):
                    also.append([s, I["first"][s]])
                if len(also) == 2: break
        ex, seen = [], set()
        for pref in (True, False):
            for w, s in I["words"]:
                if len(ex) == 3: break
                if len(w["w"]) == 1 or w["w"] in seen or (pref and (s != p or len(w["w"]) > 3)): continue
                seen.add(w["w"]); ex.append([w["w"], w["p"], short_m(w["m"])])
        h = hint(D, ch, sound)
        n_h += bool(h)
        r = {"c": ch, "p": p, "z": zhuyin(p) if p else "", "m": m, "l": I["lv"], "x": ex}
        if also: r["a"] = also
        if h: r["h"] = h
        out.append(r)
    print("hanzi", len(out), "with hints", n_h, "by level", collections.Counter(r["l"] for r in out))
    return out

# ---------------- lessons + totals ----------------
def lessons():
    src = open(os.path.join(JS, "courses.js"), encoding="utf-8").read()
    res = {}
    for lang, cid, rx in (("ja", "japanese", r"ja-\d+"), ("zh", "chinese", r"zh-\d+"), ("fr", "french-1", r"(unit|college)-\d+")):
        block = src[src.index(f'id: "{cid}"'):]
        block = block[:block.index("]")]
        units = []
        for m in re.finditer(r'\{ id: "([^"]+)",(?: group: "[^"]*",)? name: "([^"]+)", path: "([^"]+)"', block):
            uid, name, path = m.groups()
            if not re.fullmatch(rx, uid): continue
            page = open(os.path.join(ROOT, path), encoding="utf-8").read()
            chs = []
            for c in re.finditer(r'<div class="chapter" id="([^"]+)" data-title="([^"]*)"', page):
                if re.match(r"(practice|challenge|exam|review-ch)", c.group(1)): continue
                chs.append([c.group(1), html.unescape(c.group(2))])
            units.append({"u": uid, "t": name, "h": path, "c": chs})
        res[lang] = units
    return res

def totals():
    J, Z, F = decks("decks-ja.js"), decks("decks-zh.js"), decks("decks.js")
    jp = decks("decks-ja-phrases.js"); zp = decks("decks-zh-phrases.js")
    n = lambda D, ids: sum(len(D[i]["cards"]) for i in ids if i in D)
    return {"fr": n(F, ["fr-words", "fr-verbs"]),
            "ja": n(J, ["ja-hira", "ja-kata", "ja-n5", "ja-n4", "ja-n3"]) + n(jp, ["ja-phrases"]),
            "zh": n(Z, ["zh-zhuyin", "zh-l0", "zh-l1", "zh-l2", "zh-l3"]) + n(zp, ["zh-phrases"])}

def write(name, var, data, note):
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(JS, name), "w", encoding="utf-8").write(f"/* {note} */\nwindow.{var} = {body};\n")
    print(name, os.path.getsize(os.path.join(JS, name)) // 1024, "KB")

if __name__ == "__main__":
    D = load_mmah()
    ja, zh = build_ja(D), build_zh(D)
    write("chars-ja.js", "CHARS_JA", {"lang": "ja", "list": ja}, "Kanji for the character trainer. Hints: makemeahanzi (LGPL-3.0).")
    write("chars-zh.js", "CHARS_ZH", {"lang": "zh", "list": zh}, "Characters for the character trainer. Hints: makemeahanzi (LGPL-3.0).")
    L, T = lessons(), totals()
    plan = {k: {"lessons": v, "words": T.get(k, 0), "chars": {"ja": len(ja), "zh": len(zh)}.get(k, 0)} for k, v in L.items()}
    for k, v in plan.items(): print(k, len(v["lessons"]), "units", sum(len(u["c"]) for u in v["lessons"]), "chapters", v["words"], "words", v["chars"], "chars")
    write("lang-plan.js", "LANG_PLAN", plan, "Lesson chapters and flashcard totals for the language daily plan.")
