"""Helpers for Math 3C ("My class" math): same look and tools as the math course pages."""
from math_common import *   # lab, fn, steps, fr, m, mini, table, q, check, balance, topic, chapter, worked, box, detailed, quiz_section, page, close, eq
import math_common
from gen_unit import page as _page, chapter as _chapter, quiz_section as _quiz

LEVEL = "Math 3C"

def build_m3c(slug, n, title, h1, intro, desc, chapters, PQ, CHAL, EXQ, FRQS, tags, minutes=(30, 25), calc_note="", out=None):
    check(PQ); check(CHAL); check(EXQ)
    seed = sum(map(ord, slug))
    balance(PQ, seed); balance(CHAL, seed + 1); balance(EXQ, seed + 2)
    cid = slug
    ch = list(chapters)
    ch.append(_chapter(f"practice-{cid}", "Practice Questions", "Practice", [_quiz(f"practice-quiz-{cid}", "Practice questions", f"{len(PQ)} questions on everything in this unit. Work each one on paper before you pick.", f"quiz-{cid}", tags)]))
    if CHAL:
        ch.append(_chapter(f"challenge-{cid}", "Challenge Questions", "Challenge", [_quiz(f"challenge-quiz-{cid}", "Challenge questions", "Harder, multi-step problems like the last questions on a summative.", f"quiz-challenge-{cid}", tags)], hard=True))
    ch.append(_chapter(f"exam-ch-{cid}", "Practice Test", "Practice Test", [f'<section class="topic" id="exam-box-{cid}"><h2>Practice test</h2><p class="sub">{len(EXQ)} multiple-choice questions ({minutes[0]} minutes) and {len(FRQS)} written problems ({minutes[1]} minutes). No feedback until you submit. {calc_note}Grade the written problems with the rubric.</p><div class="exam" data-src="exam-{cid}"></div></section>']))
    EX = {"title": f"{LEVEL} Unit {n} Practice Test: {title}", "mcqMinutes": minutes[0], "frqMinutes": minutes[1], "tags": tags, "mcq": EXQ, "frq": FRQS}
    HTML = _page(slug, f"{LEVEL} Unit {n}: {title}", f"{LEVEL} · Unit {n}", h1, intro, desc, ch,
                 {f"quiz-{cid}": PQ, f"quiz-challenge-{cid}": CHAL, f"exam-{cid}": EX} if CHAL else {f"quiz-{cid}": PQ, f"exam-{cid}": EX},
                 course="math", footer=f"Margin · {LEVEL} · Work it on paper, then check", extra_js=("wa.js", "math.js", "tp.js"))
    HTML = HTML.replace('<script src="../../assets/js/sims.js"></script>\n', "")
    out = out or f"/home/claude/ap-physics-study/courses/math/{slug}.html"
    open(out, "w").write(HTML)
    print(f"{LEVEL} unit {n} written:", len(PQ), len(CHAL), len(EXQ), len(FRQS))
