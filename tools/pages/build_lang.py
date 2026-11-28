"""Build the Japanese and Taiwan Mandarin course pages and their phrase decks.
Run from tools/pages:  python3 build_lang.py [ja|zh]"""
import sys, importlib, glob, os, re, json
from lang_common import build_unit, write_phrase_deck

def units(lang):
    files = sorted(glob.glob(f"{lang}_units/u*.py"), key=lambda f: int(re.search(r"u(\d+)", f).group(1)))
    return [importlib.import_module(f"{lang}_units." + os.path.basename(f)[:-3]).U for f in files]

CMN_SRC = "/tmp/langdata/cmn"   # filled by fetch_cmn_audio.py

def cmn_prefix(syl):
    base = "".join(c for c in syl if c.isalpha())
    return base[:3] if base[:2] in ("zh", "ch", "sh") else base[:2]

def pack_cmn_audio():
    """Concatenate the syllable mp3s into one file per prefix (keeps the file count low).
    Returns {prefix: "syl:offset:length,..."}; the browser slices the bytes back out."""
    out = "../../assets/audio/cmn"
    if not os.path.isdir(CMN_SRC) or not os.listdir(CMN_SRC):
        idx = json.loads(open(out + "/index.json").read()); return idx      # reuse the last build
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out): os.remove(os.path.join(out, f))
    groups = {}
    for f in sorted(os.listdir(CMN_SRC)):
        if f.endswith(".mp3"): groups.setdefault(cmn_prefix(f[:-4]), []).append(f[:-4])
    idx = {}
    for p, syls in sorted(groups.items()):
        blob, parts = b"", []
        for s in syls:
            b = open(f"{CMN_SRC}/{s}.mp3", "rb").read(); parts.append(f"{s}:{len(blob)}:{len(b)}"); blob += b
        open(f"{out}/{p}.mp3", "wb").write(blob); idx[p] = ",".join(parts)
    open(out + "/index.json", "w").write(json.dumps(idx, separators=(",", ":")))
    return idx

def write_lang_data():
    """assets/js/lang-data.js: kana + zhuyin charts for the chart popup, and the list of recorded Mandarin syllables."""
    import json
    from kana import GOJUON, DAKUTEN, YOON, KATA_EXTRA, ZHUYIN
    from zhutil import strip_tones, tone_of
    rows = lambda R: [[c if c else None for c in row] for _, row in R]
    num = lambda p: strip_tones(p).replace("ü", "v") + str(tone_of(p))
    data = {"gojuon": rows(GOJUON), "dakuten": rows(DAKUTEN), "yoon": rows(YOON), "kataExtra": KATA_EXTRA,
            "zhuyin": [[z, p, w, wp, m, g, num(wp)] for z, p, w, wp, m, g in ZHUYIN]}
    packs = pack_cmn_audio()
    js = ("/* Charts for the kana / zhuyin popup, and the index of the packed Mandarin syllable recordings (assets/audio/cmn). */\n"
          "window.LANG_DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
          "window.CMN_PACKS = " + json.dumps(packs, separators=(",", ":")) + ";\n")
    syl = [x for v in packs.values() for x in v.split(",")]
    open("../../assets/js/lang-data.js", "w").write(js)
    print("lang-data.js", len(syl), "syllables")

if __name__ == "__main__":
    write_lang_data()
    for lang in (sys.argv[1:] or ["ja", "zh"]):
        for U in units(lang):
            print(build_unit(U, lang), len(U["quiz"]), "questions")
        write_phrase_deck(lang)
