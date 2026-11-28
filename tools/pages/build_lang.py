"""Build the Japanese and Taiwan Mandarin course pages and their phrase decks.
Run from tools/pages:  python3 build_lang.py [ja|zh]"""
import sys, importlib, glob, os, re
from lang_common import build_unit, write_phrase_deck

def units(lang):
    files = sorted(glob.glob(f"{lang}_units/u*.py"), key=lambda f: int(re.search(r"u(\d+)", f).group(1)))
    return [importlib.import_module(f"{lang}_units." + os.path.basename(f)[:-3]).U for f in files]

def write_lang_data():
    """assets/js/lang-data.js: kana + zhuyin charts for the chart popup, and the list of recorded Mandarin syllables."""
    import json
    from kana import GOJUON, DAKUTEN, YOON, KATA_EXTRA, ZHUYIN
    from zhutil import strip_tones, tone_of
    rows = lambda R: [[c if c else None for c in row] for _, row in R]
    num = lambda p: strip_tones(p).replace("ü", "v") + str(tone_of(p))
    data = {"gojuon": rows(GOJUON), "dakuten": rows(DAKUTEN), "yoon": rows(YOON), "kataExtra": KATA_EXTRA,
            "zhuyin": [[z, p, w, wp, m, g, num(wp)] for z, p, w, wp, m, g in ZHUYIN]}
    syl = sorted(f[:-4] for f in os.listdir("../../assets/audio/cmn") if f.endswith(".mp3"))
    js = ("/* Charts for the kana / zhuyin popup and the list of recorded Mandarin syllables (assets/audio/cmn). */\n"
          "window.LANG_DATA = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
          "window.CMN_SYL = new Set(\"" + " ".join(syl) + "\".split(\" \"));\n")
    open("../../assets/js/lang-data.js", "w").write(js)
    print("lang-data.js", len(syl), "syllables")

if __name__ == "__main__":
    write_lang_data()
    for lang in (sys.argv[1:] or ["ja", "zh"]):
        for U in units(lang):
            print(build_unit(U, lang), len(U["quiz"]), "questions")
        write_phrase_deck(lang)
