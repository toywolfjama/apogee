"""Helpers for Math 3C ("My class" math): same look and tools as the math course pages."""
from math_common import *   # lab, fn, steps, fr, m, mini, table, q, check, balance, topic, chapter, worked, box, detailed, quiz_section, page, close, eq
import math_common
from gen_unit import page as _page, chapter as _chapter, quiz_section as _quiz

LEVEL = "Math 3C"

def build_m3c(slug, n, title, h1, intro, desc, chapters, PQ, CHAL, EXQ, FRQS, tags, minutes=(30, 25), calc_note="", out=None, concept=None, name=None, kicker=None):
    check(PQ); check(CHAL); check(EXQ)
    if concept: check(concept); balance(concept, sum(map(ord, slug)) + 3)
    name = name or f"{LEVEL} Unit {n}: {title}"
    kicker = kicker or f"{LEVEL} · Unit {n}"
    seed = sum(map(ord, slug))
    balance(PQ, seed); balance(CHAL, seed + 1); balance(EXQ, seed + 2)
    cid = slug
    ch = list(chapters)
    if concept:
        ch.append(_chapter(f"concept-{cid}", "Concept Check", "Concepts", [_quiz(f"concept-quiz-{cid}", "Concept check", f"{len(concept)} quick 'do you get why?' questions. Light on arithmetic: if you can explain these, you understand the unit, not just the steps.", f"quiz-concept-{cid}", tags)]))
    ch.append(_chapter(f"practice-{cid}", "Practice Questions", "Practice", [_quiz(f"practice-quiz-{cid}", "Practice questions", f"{len(PQ)} questions on everything in this unit. Work each one on paper before you pick.", f"quiz-{cid}", tags)]))
    if CHAL:
        ch.append(_chapter(f"challenge-{cid}", "Challenge Questions", "Challenge", [_quiz(f"challenge-quiz-{cid}", "Challenge questions", "Harder, multi-step problems like the last questions on a summative.", f"quiz-challenge-{cid}", tags)], hard=True))
    ch.append(_chapter(f"exam-ch-{cid}", "Practice Test", "Practice Test", [f'<section class="topic" id="exam-box-{cid}"><h2>Practice test</h2><p class="sub">{len(EXQ)} multiple-choice questions ({minutes[0]} minutes) and {len(FRQS)} written problems ({minutes[1]} minutes). No feedback until you submit. {calc_note}Grade the written problems with the rubric.</p><div class="exam" data-src="exam-{cid}"></div></section>']))
    EX = {"title": f"{name.replace(':', ' Practice Test:', 1) if n is not None else name + ' Practice Test'}", "mcqMinutes": minutes[0], "frqMinutes": minutes[1], "tags": tags, "mcq": EXQ, "frq": FRQS}
    data = {f"quiz-{cid}": PQ, f"exam-{cid}": EX}
    if CHAL: data[f"quiz-challenge-{cid}"] = CHAL
    if concept: data[f"quiz-concept-{cid}"] = concept
    HTML = _page(slug, name, kicker, h1, intro, desc, ch, data,
                 course="math", footer=f"Margin · {LEVEL} · Work it on paper, then check", extra_js=("wa.js", "math.js", "tp.js"))
    HTML = HTML.replace('<script src="../../assets/js/sims.js"></script>\n', "")
    out = out or f"/home/claude/ap-physics-study/courses/math/{slug}.html"
    open(out, "w").write(HTML)
    print(f"{LEVEL} unit {n} written:", len(PQ), len(CHAL), len(EXQ), len(FRQS))

def plain(text, label="In plain words"):
    """Easy, conceptual explanation box."""
    return box("plain", label, text)

def trap(text, label="Common mistake"):
    return box("trap", label, text)

def howto(title, items, label="How to do it"):
    """Numbered how-to recipe in a box."""
    lis = "".join(f"<li>{s}</li>" for s in items)
    return f'<div class="box fix howto"><b class="lbl">{label}</b><div class="howto-t">To {title}:</div><ol class="steps">{lis}</ol></div>'
