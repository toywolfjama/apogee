"""Build the Japanese and Taiwan Mandarin course pages and their phrase decks.
Run from tools/pages:  python3 build_lang.py [ja|zh]"""
import sys, importlib, glob, os, re
from lang_common import build_unit, write_phrase_deck

def units(lang):
    files = sorted(glob.glob(f"{lang}_units/u*.py"), key=lambda f: int(re.search(r"u(\d+)", f).group(1)))
    return [importlib.import_module(f"{lang}_units." + os.path.basename(f)[:-3]).U for f in files]

if __name__ == "__main__":
    for lang in (sys.argv[1:] or ["ja", "zh"]):
        for U in units(lang):
            print(build_unit(U, lang), len(U["quiz"]), "questions")
        write_phrase_deck(lang)
