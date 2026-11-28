# Languages section build plan (Japanese + Taiwan Mandarin)

User request: add Chinese (Traditional, Taiwan-style) and Japanese, super detailed for beginners, up to
JLPT N3 / TOCFL Band B Level 3; practical "learn it like a local" (real words, grammar people use, slang,
casual vs polite); Anki-style flashcards just for languages; a separate section named "Languages".

Constraints: no AI attribution anywhere (UI, footer, HTML comments, commit trailers). Data credits go in README only.

## Data (downloaded to /tmp/langdata, re-download if missing)
- JLPT vocab: raw.githubusercontent.com/jamsinclair/open-anki-jlpt-decks/main/src/n5.csv n4 n3 (MIT; Tanos/Waller)
- Kanji: raw.githubusercontent.com/davidluzgouveia/kanji-data/master/kanji.json (MIT; KANJIDIC CC BY-SA)
- TOCFL: raw.githubusercontent.com/ivankra/tocfl/master/tocfl-202307.csv (levels L0..L3 used)
- CC-CEDICT: raw.githubusercontent.com/cschiller/zhongwen/master/data/cedict_ts.u8 (CC BY-SA 4.0)
- pip: pypinyin, opencc-python-reimplemented, pykakasi

## Files
- tools/pages/lang_data.py -> assets/js/decks-ja.js, assets/js/decks-zh.js (window.DECKS push, group "lang")
- tools/pages/lang_common.py -> ja()/zh() ruby renderers + unit page renderer
- tools/pages/ja_units/u*.py, zh_units/u*.py (content, one module per unit; build with build_lang.py) -> courses/japanese/ja-0..13.html, courses/chinese/zh-0..12.html
- assets/js/lang.js: toggles (furigana / pinyin / zhuyin / English), speech, kana + zhuyin charts, tone trainer, dialogue player
- assets/js/srs.js: deck groups (data-group on #srs), CJK card kinds (ja, ja-rev, kana, kanji, zh, zh-rev, zhuyin, phrase)
- languages/index.html (hub) + languages/anki.html (Anki for language decks only)
- Themes: th-grid th-ja / th-grid th-zh
- Home: separate "Languages" section (French, Chinese, Japanese + Anki); header gets Languages link

## Status
- DONE: decks (lang_data.py), renderer (lang_common.py), lang.js, srs.js language card kinds + groups, CSS themes
- DONE: Japanese units 0–13, Mandarin units 0–12, phrase decks, languages/anki.html, languages/index.html (gen_lang_hub.py)
- DONE: home Languages section (French moved there + Japanese + Mandarin portals), header Languages / Anki links, README credits
- Proofreading helpers: ruby_pairs.py N… (Japanese auto furigana), check_zh.py N… (polyphonic Chinese readings)
- Taiwan readings and sandhi live in zhutil.py (TW_PHRASES / TW_SINGLE / sentence_readings); Japanese reading fixes in JA_FIX
