"""Shared renderer for the Japanese and Taiwan Mandarin courses.

Text helpers:
  J("日本語のテキスト")   -> Japanese with furigana (auto, or {漢字|かんじ} to force a reading)
  Z("台灣華語的句子")      -> Mandarin with per-character pinyin / zhuyin (auto with Taiwan readings, or {字|zì})
  rich(html, lang)       -> converts [[...]] inside prose into inline J()/Z()
"""
import html as H, json, re, os, random, importlib, hashlib
import pykakasi
from gen_unit import page, topic, chapter, quiz_section, box, shuffle
from zhutil import sentence_readings, zhuyin
from kana import GOJUON, DAKUTEN, YOON, to_kata, KATA_EXTRA, ZHUYIN, TONE_MARKS

_KK = pykakasi.kakasi()
KANJI = re.compile(r"[㐀-鿿々〆ヶ]")
KANA = re.compile(r"[぀-ヿー]")
JA_FIX = {"何で": "なんで", "何時": "なんじ", "何人": "なんにん", "何の": "なんの", "何だ": "なんだ", "何か": "なにか", "何も": "なにも",
          "一人": "ひとり", "二人": "ふたり", "大人": "おとな", "今日": "きょう", "明日": "あした", "昨日": "きのう", "今年": "ことし",
          "上手": "じょうず", "下手": "へた", "一日": "いちにち", "日本": "にほん", "私": "わたし", "方": "ほう", "行": "い", "後で": "あとで",
          "お土産": "おみやげ", "眼鏡": "めがね", "時計": "とけい", "部屋": "へや", "下さい": "ください", "居酒屋": "いざかや", "可愛い": "かわいい",
          "入る": "はいる", "入って": "はいって", "入った": "はいった", "入らない": "はいらない", "入ります": "はいります", "入れる": "いれる",
          "一分": "いっぷん", "五分": "ごふん", "六分": "ろっぷん", "八分": "はっぷん", "十分": "じゅっぷん", "二十分": "にじゅっぷん", "三十分": "さんじゅっぷん",
          "笑": "わら", "一緒": "いっしょ", "大人しい": "おとなしい", "何時間": "なんじかん", "何回": "なんかい", "何度": "なんど", "この間": "このあいだ", "一時": "いちじ", "二時": "にじ", "三時": "さんじ", "四時": "よじ", "五時": "ごじ", "六時": "ろくじ", "七時": "しちじ", "八時": "はちじ", "九時": "くじ", "十時": "じゅうじ", "十一時": "じゅういちじ", "十二時": "じゅうにじ", "怒": "おこ", "上手く": "うまく", "美味い": "うまい", "今朝": "けさ", "一昨日": "おととい", "明後日": "あさって", "お母さん": "おかあさん", "お父さん": "おとうさん", "お兄さん": "おにいさん", "お姉さん": "おねえさん"}

def _ruby(base, rd):
    return f"<ruby>{H.escape(base)}<rt>{H.escape(rd)}</rt></ruby>"

def _seg(orig, hira):
    """Ruby for one pykakasi segment, aligning kanji runs with their part of the reading."""
    if not KANJI.search(orig) or not hira or orig == hira: return H.escape(orig)
    runs = re.findall(r"[\u3400-\u9fff々〆ヶ]+|[^\u3400-\u9fff々〆ヶ]+", orig)
    pat = "".join("(.+?)" if KANJI.match(r) else "(" + re.escape(r.translate(_K2H)) + ")" for r in runs)
    m = re.fullmatch(pat, hira)
    if not m: return _ruby(orig, hira)
    return "".join(_ruby(r, g) if KANJI.match(r) else H.escape(r) for r, g in zip(runs, m.groups()))

_K2H = {c: c - 0x60 for c in range(ord("ァ"), ord("ヶ") + 1)}

def _fix(t):
    for k in sorted(JA_FIX, key=len, reverse=True):
        if k in ("行", "方"): continue
        t = re.sub(r"(?<!\{)" + re.escape(k) + r"(?![^{]*\|)", "{" + k + "|" + JA_FIX[k] + "}", t)
    return t

def _ja_auto(t):
    out = []
    t = _fix(t)
    parts = re.split(r"(\{[^}|]+\|[^}]+\})", t)
    for p in parts:
        m = re.match(r"\{([^}|]+)\|([^}]+)\}", p)
        if m: out.append(_ruby(m.group(1), m.group(2))); continue
        if not p: continue
        for seg in _KK.convert(p): out.append(_seg(seg["orig"], seg["hira"]))
    return "".join(out)

def plain(t): return re.sub(r"\{([^}|]+)\|[^}]+\}", r"\1", t)

def kana_reading(t):
    """Hiragana reading of a Japanese sentence (respects manual markup)."""
    out = []
    for p in re.split(r"(\{[^}|]+\|[^}]+\})", _fix(t)):
        m = re.match(r"\{([^}|]+)\|([^}]+)\}", p)
        if m: out.append(m.group(2)); continue
        out += [s["hira"] if KANJI.search(s["orig"]) else s["orig"] for s in _KK.convert(p)]
    return "".join(out)

def J(t, cls=""):
    return f'<span class="jp{(" " + cls) if cls else ""}" lang="ja">{_ja_auto(t)}</span>'

def _zh_chars(t):
    out = []
    for p in re.split(r"(\{[^}|]+\|[^}]+\})", t):
        m = re.match(r"\{([^}|]+)\|([^}]+)\}", p)
        if m:
            chars, syls = list(m.group(1)), m.group(2).split()
            out += list(zip(chars, syls if len(syls) == len(chars) else [None] * len(chars))); continue
        if p: out += sentence_readings(p)
    return out

def Z(t, cls=""):
    html = []
    for ch, py in _zh_chars(t):
        if py: html.append(f'<ruby>{H.escape(ch)}<rt data-py="{py}" data-zy="{zhuyin(py)}"></rt></ruby>')
        else: html.append(H.escape(ch))
    return f'<span class="zh{(" " + cls) if cls else ""}" lang="zh-TW">{"".join(html)}</span>'

def zh_pinyin(t): return " ".join(py for ch, py in _zh_chars(t) if py)

def T(t, lang): return J(t) if lang == "ja" else Z(t)
def rich(s, lang):
    return re.sub(r"\[\[(.+?)\]\]", lambda m: T(m.group(1), lang), s)

def attr_json(o):
    """JSON for a single-quoted data attribute, safe from the [[...]] markup pass."""
    return json.dumps(o, ensure_ascii=False).replace("&", "&amp;").replace("'", "&#39;").replace("[", "&#91;").replace("]", "&#93;")

def syl_num(py):
    from zhutil import strip_tones, tone_of
    return strip_tones(py).replace("ü", "v") + str(tone_of(py))

def say_btn(text, lang):
    extra = ""
    if lang != "ja":
        rd = [(c, p) for c, p in _zh_chars(text) if p]
        if len(rd) == 1 and len(plain(text).strip("，。！？、 ")) == 1: extra = f' data-s="{syl_num(rd[0][1])}"'
    return f'<button type="button" class="say" data-say="{H.escape(plain(text))}" data-lang="{"ja-JP" if lang == "ja" else "zh-TW"}"{extra} aria-label="Play audio"></button>'

# ---------------- blocks ----------------
def scene(lang, title, setting, lines, note=""):
    order = list(dict.fromkeys(w for w, _, _ in lines))
    rows = "".join(f'<div class="dl-line s{order.index(w) % 4}" data-who="{H.escape(w)}">{say_btn(t, lang)}<span class="dl-who">{H.escape(w)}</span><div class="dl-body"><div class="dl-t">{T(t, lang)}</div><div class="dl-en">{rich(e, lang)}</div></div></div>' for w, t, e in lines)
    return (f'<div class="scene"><div class="sc-head"><b>{title}</b><span>{rich(setting, lang)}</span><button type="button" class="mg-b sm dl-play">▶ Play the conversation</button></div>'
            f'<div class="dl" data-lang="{lang}">{rows}</div>{f"<div class=sc-note>{rich(note, lang)}</div>" if note else ""}</div>')

def phrases(lang, rows):
    return '<div class="ph-list">' + "".join(
        f'<div class="ph">{say_btn(t, lang)}<div class="ph-t">{T(t, lang)}</div><div class="ph-en">{rich(e, lang)}{f"<small>{rich(n, lang)}</small>" if n else ""}</div></div>'
        for t, e, n in rows) + "</div>"

def local(lang, rows):
    return ('<div class="loc"><div class="loc-h"><span>Textbook</span><span>What people actually say</span></div>' + "".join(
        f'<div class="loc-r"><div class="loc-tb">{T(a, lang)}</div><div class="loc-real">{say_btn(b, lang)}{T(b, lang)}<small>{rich(n, lang)}</small></div></div>' for a, b, n in rows) + "</div>")

def grammar(lang, pattern, body, ex, tip=""):
    exs = "".join(f'<li>{say_btn(t, lang)}<div>{T(t, lang)}<span>{rich(e, lang)}</span></div></li>' for t, e in ex)
    return (f'<div class="gp"><div class="gp-pat">{rich(pattern, lang)}</div><div class="gp-body">{rich(body, lang)}</div><ul class="gp-ex">{exs}</ul>'
            f'{box("tip", "Sound like a local", rich(tip, lang)) if tip else ""}</div>')

def vocab(lang, rows):
    if lang == "ja":
        body = "".join(f'<tr><td>{say_btn(w, lang)}</td><td class="vw">{J(w)}</td><td class="vr" lang="ja">{H.escape(kana_reading(w)) if KANJI.search(plain(w)) else ""}</td><td>{rich(e, lang)}</td></tr>' for w, e in rows)
        return f'<table class="vt"><tr><th></th><th>Word</th><th>Reading</th><th>Meaning</th></tr>{body}</table>'
    body = "".join(f'<tr><td>{say_btn(w, lang)}</td><td class="vw">{Z(w)}</td><td class="vr">{H.escape(zh_pinyin(w))}</td><td>{rich(e, lang)}</td></tr>' for w, e in rows)
    return f'<table class="vt"><tr><th></th><th>Word</th><th>Pinyin</th><th>Meaning</th></tr>{body}</table>'

def kana_chart(kata=False):
    f = (lambda k: to_kata(k)) if kata else (lambda k: k)
    def row(cells, w=5):
        return "<tr>" + "".join(f'<td>{"" if not c else f"<button type=button class=kc data-say={f(c[0])} data-lang=ja-JP><b lang=ja>{f(c[0])}</b><small>{c[1]}</small></button>"}</td>' for c in cells) + "</tr>"
    main = "".join(row(r) for _, r in GOJUON)
    dak = "".join(row(r) for _, r in DAKUTEN)
    yoon = "".join(f'<div class="kg">' + "".join(f"<button type=button class=kc data-say={f(k)} data-lang=ja-JP><b lang=ja>{f(k)}</b><small>{r}</small></button>" for k, r in cells) + "</div>" for _, cells in YOON)
    extra = ("<h4>Extra katakana for foreign sounds</h4><table class='kana-t'>" + "".join("<tr>" + "".join(f"<td><button type=button class=kc data-say={k} data-lang=ja-JP><b lang=ja>{k}</b><small>{r}</small></button></td>" for k, r in KATA_EXTRA[i:i + 6]) + "</tr>" for i in range(0, len(KATA_EXTRA), 6)) + "</table>") if kata else ""
    return (f'<div class="kana-wrap"><table class="kana-t"><tr><th>a</th><th>i</th><th>u</th><th>e</th><th>o</th></tr>{main}</table>'
            f'<h4>Voiced sounds: add two dashes (か → が) or a circle (は → ぱ)</h4><table class="kana-t">{dak}</table><h4>Combined sounds: a small ゃ ゅ ょ squeezes two kana into one beat</h4><div class="kg-wrap">{yoon}</div>{extra}</div>')

def zhuyin_chart():
    groups = [("Initials (consonants)", "initial"), ("Medials", "medial"), ("Finals (vowels)", "final")]
    out = ""
    for title, g in groups:
        cells = "".join(f'<button type="button" class="kc zc" data-say="{w}" data-lang="zh-TW" data-s="{syl_num(wp)}"><b>{z}</b><small>{p}</small><em lang="zh-TW">{w} {wp}</em></button>' for z, p, w, wp, m, gg in ZHUYIN if gg == g)
        out += f"<h4>{title}</h4><div class='zy-grid'>{cells}</div>"
    return f'<div class="kana-wrap">{out}</div>'

def tone_svg():
    paths = [("1", "M10 18H90", "high and level"), ("2", "M10 58L90 18", "rising"), ("3", "M10 46Q40 84 60 70T90 36", "dips low"), ("4", "M10 14L90 74", "falls sharply")]
    cells = "".join(f'<div class="tone-c"><svg viewBox="0 0 100 90"><g stroke="currentColor" opacity=".18">{"".join(f'<line x1="0" x2="100" y1="{y}" y2="{y}"/>' for y in (14, 30, 46, 62, 78))}</g><path d="{d}" fill="none" stroke="var(--lab-a)" stroke-width="7" stroke-linecap="round"/></svg><b>Tone {n}</b><span>{lab}</span></div>' for n, d, lab in paths)
    return f'<div class="tone-row">{cells}</div>'

# ---------------- page builder ----------------
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">\n'
PHRASES = {"ja": [], "zh": []}

def build_unit(U, lang):
    course = "japanese" if lang == "ja" else "chinese"
    slug = f"{lang}-{U['n']}"
    chapters, cur, ch = [], [], None
    tcount = 0
    def flush():
        if ch: chapters.append(chapter(ch[0], ch[1], ch[2], cur[:]))
    for blk in U["blocks"]:
        kind = blk[0]
        if kind == "ch":
            flush(); cur.clear(); ch = (f"ch{len(chapters) + 1}-{slug}", blk[1], blk[2]); continue
        tcount += 1; tid = f"{slug}-t{tcount}"
        blk = (blk[0], rich(blk[1], lang)) + tuple(blk[2:])
        if kind == "scene":
            _, title, setting, lines, *rest = blk
            body = scene(lang, title, setting, lines, rest[0] if rest else "")
            cur.append(topic(tid, "Scene: " + title, body)); continue
        if kind == "phrases":
            _, title, rows = blk[:3]; sub = blk[3] if len(blk) > 3 else None
            PHRASES[lang] += [(t, e, n, U["n"]) for t, e, n in rows]
            cur.append(topic(tid, title, phrases(lang, rows), sub=rich(sub, lang) if sub else None)); continue
        if kind == "local":
            _, title, rows = blk[:3]
            PHRASES[lang] += [(b, n, "", U["n"]) for a, b, n in rows]
            cur.append(topic(tid, title, local(lang, rows), sub="The phrase on the left is correct. The one on the right is what you'll actually hear.")); continue
        if kind == "gram":
            _, title, pattern, body, ex, *rest = blk
            cur.append(topic(tid, title, grammar(lang, pattern, body, ex, rest[0] if rest else ""), pill=("c", "Grammar"))); continue
        if kind == "vocab":
            _, title, rows = blk
            cur.append(topic(tid, title, vocab(lang, rows), sub="Tap 🔊 to hear any word. Every one of these is also in the Anki decks.")); continue
        if kind == "html":
            _, title, body = blk
            cur.append(topic(tid, title, rich(body, lang))); continue
        if kind == "culture":
            _, title, body = blk
            cur.append(topic(tid, title, box("plain", "Culture", rich(body, lang)))); continue
        raise ValueError(kind)
    flush()
    qs = shuffle(U["quiz"], sum(map(ord, slug)) * 7919)
    chapters.append(chapter(f"practice-{slug}", "Practice", "Practice", [quiz_section(f"practice-quiz-{slug}", "Practice questions", f"{len(qs)} questions on this unit: meaning, grammar, and what sounds natural.", f"quiz-{slug}", {"c": "Meaning", "g": "Grammar", "l": "Sounding natural", "r": "Reading"})]))
    name = "Japanese" if lang == "ja" else "Mandarin (Taiwan)"
    stage = f" · {U['stage']}" if U.get("stage") else ""
    out = page(slug, f"{name} Unit {U['n']}: {U['title']}", f"{name} · Unit {U['n']}{stage}", rich(U["h1"], lang), rich(U["intro"], lang),
               U.get("desc", f"{name} unit {U['n']}: {U['title']}"), chapters, {f"quiz-{slug}": qs}, course=course,
               footer=f"Margin · {name} · Tap 🔊 to hear anything", extra_js=("lang-data.js", "lang.js"))
    out = out.replace('<link rel="stylesheet" href="../../assets/css/site.css">', FONTS + '<link rel="stylesheet" href="../../assets/css/site.css">')
    out = out.replace('<script src="../../assets/js/sims.js"></script>\n', "").replace('<script src="../../assets/js/exam.js"></script>\n', "")
    d = f"../../courses/{course}"; os.makedirs(d, exist_ok=True)
    open(f"{d}/{slug}.html", "w").write(out)
    return slug

def q(text, opts, a=0, x="", t="c", lang="ja"):
    return {"q": rich(text, lang), "o": [rich(o, lang) for o in opts], "a": a, "x": rich(x, lang), "t": t, "h": 1}

def write_phrase_deck(lang):
    rows = PHRASES[lang]; seen = set(); cards = []
    for t, e, n, u in rows:
        p = plain(t)
        if p in seen: continue
        seen.add(p)
        c = {"id": "p" + hashlib.md5(p.encode()).hexdigest()[:9], "s": p, "e": re.sub(r"\[\[(.+?)\]\]", lambda m: plain(m.group(1)), re.sub("<[^>]+>", "", e)), "u": u}
        if n: c["n"] = re.sub(r"\[\[(.+?)\]\]", lambda m: plain(m.group(1)), re.sub("<[^>]+>", "", n))
        c["r"] = kana_reading(t) if lang == "ja" else zh_pinyin(t)
        cards.append(c)
    deck = {"id": f"{lang}-phrases", "group": lang, "lang": "ja-JP" if lang == "ja" else "zh-TW", "kind": "phrase",
            "name": "Real-life phrases" if lang == "ja" else "Real-life phrases (台灣)", "sub": "Every phrase from the course units, in course order", "cards": cards}
    name = f"decks-{lang}-phrases.js"
    open(f"../../assets/js/{name}", "w").write("/* Phrase deck built from the course units. */\nwindow.DECKS = (window.DECKS || []).concat(" + json.dumps([deck], ensure_ascii=False, separators=(",", ":")) + ");\n")
    print(name, len(cards), "phrases")
