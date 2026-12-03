

## Current content

- AP Physics 1, AP Computer Science A, French, AP Precalculus, SAT and ACT
- **AP Physics 1, two orders**: the AP-order units (`unit-*.html`) and a "My class" version that follows a class's own units (`class-1.html` to `class-4.html` plus `class-review.html`, g = 9.8 m/s²; `class-5.html` redirects to Unit 4). A switch in the course menu, on the home page and at the top of each unit flips between them. Class pages are built by `tools/pages/class1.py`–`class5.py`; they reuse chapters from the AP pages (marked "AP version") and add their own sections, quizzes and practice tests
- **Intro to Computer Engineering** (6 units) — `courses/comp-eng/`
- **Machine Learning** (6 units) — `courses/ml/`
- **Workshops**: hands-on missions for every course — `courses/<course>/workshop.html` (built by `tools/pages/ws_*.py`)
- **Languages** (`languages/index.html`): French, **Japanese** (kana → JLPT N3, 14 units, `courses/japanese/`) and **Mandarin, Taiwan** (Traditional characters, zhuyin → TOCFL B1, 13 units, `courses/chinese/`)
- **Language Anki** (`languages/anki.html`): spaced-repetition decks for kana, zhuyin, JLPT N5–N3 words and kanji, TOCFL Novice–Level 3 words, and every phrase from the course units

## Structure

```
index.html                     Home page (course list is built from courses.js)
assets/css/site.css            Shared styles
assets/js/courses.js           Course registry: every course and unit
assets/js/site.js              Header, course menu, chapter menu, quizzes, site animations
assets/js/sims.js              2D animated physics examples (add new types here)
assets/js/exam.js              Timed practice exam engine (MCQ + FRQ with rubric)
assets/js/labs.js              Interactive labs for computer engineering and machine learning
assets/js/workshop.js          Workshop missions (goals, hints, stars, saved progress)
assets/js/srs.js               Flashcards with Anki-style scheduling (review.html, languages/anki.html)
assets/js/lang.js              Language pages: audio, reading-aid toggles, conversation player, kana drill, tone trainer
assets/js/decks-*.js           Flashcard decks (language decks built by tools/pages/lang_data.py)
courses/<course>/<unit>.html   One page per unit
templates/unit-template.html   Starting point for new units
```

## Adding a course or unit

1. Copy `templates/unit-template.html` to `courses/<course-id>/<unit-id>.html`.
2. Fill in the chapters, topics, detailed explanations and quiz questions (the template has comments).
3. Add the course/unit to `assets/js/courses.js` with its `path` and `ready: true`.

Animated examples: add `<div class="sim" data-sim='{"type":"collide",...}'></div>` to a page, or a `"sim"` object to a quiz question. Available types are listed in `assets/js/sims.js`. Add `"g": 9.8` to a spec to use g = 9.8 m/s² instead of 10.

Practice exams: add `<div class="exam" data-src="ID"></div>` plus a JSON block (format documented at the top of `assets/js/exam.js`).

The course menu, home page list, chapter buttons, previous/next buttons and quizzes are generated automatically.

## Building the language courses

```
cd tools/pages
python3 lang_data.py     # word and kanji decks (needs the data files listed in LANG_PLAN.md)
python3 fetch_cmn_audio.py  # Mandarin syllable recordings, packed into assets/audio/cmn/ by build_lang.py
python3 build_lang.py    # unit pages from ja_units/ and zh_units/, the phrase decks, and assets/js/lang-data.js
python3 gen_lang_hub.py  # languages/index.html
python3 lang_plan.py     # character trainer data (chars-ja.js, chars-zh.js) and the daily-plan index (lang-plan.js)
```

`lang_plan.py` reads makemeahanzi's `dictionary.txt` from `/tmp/langdata/mmah/` for the memory hints.

Daily plan, streaks and saving: `assets/js/langprog.js` keeps the per-language goal, streak and lesson check-offs in localStorage (`margin-lang-progress-v1`), the character trainer (`chars.js`) keeps its own store (`margin-chars-v1`), and the flashcards stay in `apogee-srs-v1`. The backup button on the Languages page downloads all of them in one file.

Python packages: pypinyin, opencc-python-reimplemented, pykakasi, wordfreq. `check_zh.py` and `ruby_pairs.py` list readings for proofreading.

## Data sources

- JLPT vocabulary lists: [jlpt-word-list](https://github.com/jamsinclair/open-anki-jlpt-decks) (MIT), based on Jonathan Waller's lists at tanos.co.uk
- Kanji data: [kanji-data](https://github.com/davidluzgouveia/kanji-data) (MIT), with readings and meanings from KANJIDIC (EDRDG, CC BY-SA 4.0)
- TOCFL vocabulary: [tocfl](https://github.com/ivankra/tocfl), from the Steering Committee for the Test of Proficiency–Huayu (SC-TOP)
- Chinese glosses: [CC-CEDICT](https://cc-cedict.org/) (CC BY-SA 4.0)
- Mandarin syllable recordings (packed in `assets/audio/cmn/`): [audio-cmn](https://github.com/hugolpz/audio-cmn), syllables recorded by Chen Wang (CC BY-SA)
- Character memory hints and component breakdowns: [makemeahanzi](https://github.com/skishore/makemeahanzi) `dictionary.txt` (LGPL-3.0); Japanese-only kanji forms are matched to their older forms with OpenCC's JPVariants table (Apache 2.0)
- Word frequency ordering: [wordfreq](https://github.com/rspeer/wordfreq) (Apache 2.0, data CC BY-SA 4.0)

## Hosting

Served with GitHub Pages from the `main` branch root.

## License

MIT, see `LICENSE`.
