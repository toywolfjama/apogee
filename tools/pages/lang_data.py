"""Builds the Japanese and Chinese flashcard decks: assets/js/decks-ja.js and assets/js/decks-zh.js."""
import csv, json, re, os, sys, collections
from wordfreq import zipf_frequency
from kana import all_kana, ZHUYIN
from zhutil import word_readings

SRC = "/tmp/langdata"
OUT = os.path.join(os.path.dirname(__file__), "../../assets/js")

def js(name, decks):
    body = json.dumps(decks, ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(OUT, name), "w").write("/* Language flashcard decks. */\nwindow.DECKS = (window.DECKS || []).concat(" + body + ");\n")
    print(name, sum(len(d["cards"]) for d in decks), "cards,", os.path.getsize(os.path.join(OUT, name)) // 1024, "KB")

# ---------------- Japanese ----------------
def clean_meaning(m):
    m = re.sub(r"\s+", " ", m).strip().strip(",")
    parts = [p.strip() for p in m.split(",") if p.strip()]
    out, n = [], 0
    for p in parts:
        if n + len(p) > 70 and out: break
        out.append(p); n += len(p) + 2
    return ", ".join(out)

def jlpt(level):
    rows = list(csv.DictReader(open(f"{SRC}/{level}.csv", encoding="utf-8")))
    seen, cards = set(), []
    for r in rows:
        w, rd = r["expression"].strip(), r["reading"].strip()
        if not w or (w, rd) in seen: continue
        seen.add((w, rd))
        cards.append({"w": w, "r": rd if rd != w else "", "m": clean_meaning(r["meaning"]), "_f": zipf_frequency(w, "ja")})
    cards.sort(key=lambda c: -c["_f"])
    for i, c in enumerate(cards): c["id"] = f"{level}-{i}"; c.pop("_f")
    return cards

def build_ja():
    vocab = {lv: jlpt(lv) for lv in ("n5", "n4", "n3")}
    K = json.load(open(f"{SRC}/kanji.json", encoding="utf-8"))
    decks = []
    decks.append({"id": "ja-hira", "group": "ja", "lang": "ja", "name": "Hiragana", "sub": "Every hiragana sound, with audio", "kind": "kana",
                  "cards": [{"id": f"h{i}", "k": k, "r": r} for i, (k, r) in enumerate(all_kana())]})
    decks.append({"id": "ja-kata", "group": "ja", "lang": "ja", "name": "Katakana", "sub": "Including the extra sounds for loanwords", "kind": "kana",
                  "cards": [{"id": f"k{i}", "k": k, "r": r} for i, (k, r) in enumerate(all_kana(kata=True))]})
    names = {"n5": "JLPT N5 words", "n4": "JLPT N4 words", "n3": "JLPT N3 words"}
    subs = {"n5": "The first 700: everyday basics", "n4": "Daily life, plans and feelings", "n3": "Intermediate: news, work, opinions"}
    for lv in ("n5", "n4", "n3"):
        decks.append({"id": f"ja-{lv}", "group": "ja", "lang": "ja", "name": names[lv], "sub": subs[lv] + " · most common first", "kind": "ja", "cards": vocab[lv]})
    decks.append({"id": "ja-n5-rev", "group": "ja", "lang": "ja", "name": "N5 words: English → Japanese", "sub": "Production practice: say it before you flip", "kind": "ja-rev",
                  "cards": [dict(c) for c in vocab["n5"]]})
    allv = [(lv, c) for lv in ("n5", "n4", "n3") for c in vocab[lv]]
    for jl, lv in ((5, "n5"), (4, "n4"), (3, "n3")):
        ks = [(k, v) for k, v in K.items() if v.get("jlpt_new") == jl]
        ks.sort(key=lambda kv: (kv[1].get("freq") or 9999))
        cards = []
        for i, (k, v) in enumerate(ks):
            ex = [(c["w"], c["r"], c["m"].split(",")[0]) for _, c in allv if k in c["w"] and c["w"] != k][:3]
            cards.append({"id": f"k{jl}-{i}", "k": k, "m": ", ".join(v["meanings"][:3]).lower(), "on": v.get("readings_on") or [], "kun": [x for x in (v.get("readings_kun") or []) if not x.startswith("-")][:4],
                          "s": v.get("strokes"), "ex": ex})
        decks.append({"id": f"ja-kanji-{lv}", "group": "ja", "lang": "ja", "name": f"Kanji {lv.upper()}", "sub": f"{len(cards)} kanji with readings and example words", "kind": "kanji", "cards": cards})
    return decks

# ---------------- Chinese (Taiwan) ----------------
def load_cedict():
    D = collections.defaultdict(list)
    for line in open(f"{SRC}/cedict.u8", encoding="utf-8"):
        if line.startswith("#"): continue
        m = re.match(r"(\S+) (\S+) \[([^\]]*)\] /(.*)/", line.strip())
        if m:
            D[m.group(1)].append((m.group(3), m.group(4).split("/")))
            D["S:" + m.group(2)].append((m.group(3), m.group(4).split("/")))
    return D

def norm_num(p):  # 'ni3 men5' -> 'nimen'
    return re.sub(r"[\d\s]", "", p.lower()).replace("u:", "v")

import opencc
_T2S = opencc.OpenCC("t2s")
def gloss(D, w, py):
    from zhutil import strip_tones
    ents = D.get(w, []) or D.get("S:" + _T2S.convert(w), [])
    if not ents: return "", ""
    base = re.sub(r"[\s'’]", "", strip_tones(py.lower())) if py else ""
    from zhutil import split_pinyin, tone_of
    syl = split_pinyin(py) if py else None
    tones = [tone_of(x) for x in syl] if syl else []
    def tdiff(e):
        nums = [int(x[-1]) if x[-1].isdigit() else 5 for x in e[0].split()]
        return sum(1 for a, b in zip(nums, tones) if a != b) + abs(len(nums) - len(tones))
    ents = sorted(ents, key=lambda e: (norm_num(e[0]) != base, tdiff(e), e[0][:1].isupper()))
    senses, mw = [], ""
    for pin, ss in ents[:2]:
        for s in ss:
            if s.startswith("CL:"):
                mw = mw or re.sub(r"\[[^\]]*\]", "", re.sub(r"\|[^\[]*", "", s[3:]).split(",")[0]); continue
            if re.match(r"(old )?variant of|surname |see |also written|Taiwan pr\.|used in |abbr\. for|\(Tw\)|erhua variant|\(dialect\)|\(archaic\)|\(literary\)|\(old\)|\(Cantonese\)", s): continue
            s = re.sub(r"^\(bound form\)\s*", "", s)
            s = re.sub(r"\s*\[[^\]]*\]", "", s); s = re.sub(r"\|[^\s,;)]*", "", s)
            if s and s not in senses: senses.append(s)
        if len(senses) >= 3: break
    out, n = [], 0
    for s in senses:
        if n + len(s) > 75 and out: break
        out.append(s); n += len(s) + 2
    return "; ".join(out), mw

POS = {"N": "noun", "V": "verb", "Vi": "verb", "Vs": "adjective / state verb", "Vst": "state verb", "Vp": "verb", "Vpt": "verb", "Vaux": "helping verb",
       "V-sep": "separable verb", "Vi-sep": "separable verb", "Vs-sep": "separable verb", "Vs-attr": "adjective (before nouns)", "Vs-pred": "adjective (predicate)",
       "Adv": "adverb", "M": "measure word", "Prep": "preposition", "Conj": "conjunction", "Ptc": "particle", "Det": "determiner", "Num": "number"}

def build_zh():
    D = load_cedict()
    rows = list(csv.DictReader(open(f"{SRC}/tocfl-202307.csv", encoding="utf-8")))
    lv_rows = collections.defaultdict(list)
    for r in rows:
        lv = r["ID"].split("-")[0]
        if lv in ("L0", "L1", "L2", "L3"): lv_rows[lv].append(r)
    MANUAL = json.load(open(os.path.join(os.path.dirname(__file__), "zh_gloss_fix.json"), encoding="utf-8")) if os.path.exists(os.path.join(os.path.dirname(__file__), "zh_gloss_fix.json")) else {}
    decks, missing = [], []
    decks.append({"id": "zh-zhuyin", "group": "zh", "lang": "zh-TW", "name": "注音 Zhuyin symbols", "sub": "The 37 symbols Taiwanese kids learn first", "kind": "zhuyin",
                  "cards": [{"id": f"z{i}", "z": z, "p": p, "w": w, "wp": wp, "m": m} for i, (z, p, w, wp, m, g) in enumerate(ZHUYIN)]})
    names = {"L0": ("TOCFL Novice words", "準備級 · the first 400 words"), "L1": ("TOCFL Level 1 words", "入門級 (A1) · daily survival"),
             "L2": ("TOCFL Level 2 words", "基礎級 (A2) · everyday life"), "L3": ("TOCFL Level 3 words", "進階級 (B1) · fluent conversation")}
    seen_w = set()
    for lv in ("L0", "L1", "L2", "L3"):
        cards = []
        for r in lv_rows[lv]:
            trad_all = [t.replace("(", "").replace(")", "").strip() for t in r["Traditional"].split("/")]; w = trad_all[0]
            if w in seen_w: continue
            seen_w.add(w)
            py = r["Pinyin"].split("/")[0].strip().replace("(", "").replace(")", "")
            m, mw = gloss(D, w, py)
            if w in MANUAL: m = MANUAL[w]
            if not m:
                for alt in trad_all[1:]:
                    m, mw = gloss(D, alt.strip(), py)
                    if m: break
            if not m: missing.append((lv, w, py)); continue
            rd = word_readings(w, py)
            pos = [POS.get(p.strip(), p.strip()) for p in re.split(r"[,/]", r["POS"]) if p.strip()]
            c = {"id": r["ID"], "w": w, "p": " ".join(x[1] for x in rd) if rd else py, "z": " ".join(x[2] for x in rd), "m": m, "pos": ", ".join(dict.fromkeys(pos))}
            if len(trad_all) > 1: c["alt"] = "/".join(trad_all[1:])
            if mw: c["mw"] = mw
            c["_f"] = zipf_frequency(w, "zh")
            cards.append(c)
        cards.sort(key=lambda c: -c["_f"])
        for c in cards: c.pop("_f")
        decks.append({"id": f"zh-{lv.lower()}", "group": "zh", "lang": "zh-TW", "name": names[lv][0], "sub": names[lv][1] + " · most common first", "kind": "zh", "cards": cards})
    first = decks[1]["cards"] + decks[2]["cards"]
    decks.append({"id": "zh-l01-rev", "group": "zh", "lang": "zh-TW", "name": "Novice + Level 1: English → 中文", "sub": "Production practice: say it before you flip", "kind": "zh-rev", "cards": [dict(c) for c in first]})
    if missing: print("missing glosses:", len(missing), missing[:40])
    return decks

if __name__ == "__main__":
    js("decks-ja.js", build_ja())
    js("decks-zh.js", build_zh())
