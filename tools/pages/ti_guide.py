"""Calculator-program chapters for the Math 3C pages (M3CTRIG for Unit 4, M3CFINAL for the cumulative review).
Every example screen below is produced by running the real program in the TI-BASIC simulator (tools/ti/tisim.py),
so the pages always match what the calculator shows."""
import sys, html
sys.path.insert(0, "/home/claude/ap-physics-study/tools/ti")
from tisim import Calc, load
from tilib import split_args
import m3c
from gen_unit import topic, chapter, box

DL = "../../downloads/"
RAW = "https://github.com/toywolfjama/apogee/raw/main/downloads/"   # .8xp files download from GitHub so the links work everywhere
PROGS = {"M3CTRIG": m3c.TRIG, "M3CFINAL": m3c.FINAL}
_loaded = {}

def prog(name):
    if name not in _loaded: _loaded[name] = load(f"/home/claude/ap-physics-study/downloads/{name}.8xp")
    return _loaded[name]

def menus(name):
    out = {}
    for l in PROGS[name]:
        if l.startswith("Menu("):
            a = split_args(l[5:])
            out.setdefault(a[0].strip('"'), [x.strip().strip('"') for x in a[1::2]])
    return out

esc = lambda s: html.escape(str(s))
def k(t): return f'<span class="tikey">{esc(t)}</span>'

def wrap(lines, w=26):
    out = []
    for ln in lines:
        ln = ln or " "
        while len(ln) > w: out.append(ln[:w]); ln = ln[w:]
        out.append(ln)
    return out

def scr(lines, label, cls=""):
    body = "\n".join(esc(l) if not l.startswith("<") else l for l in lines)
    return f'<pre class="ti-scr {cls}" role="img" aria-label="{esc(label)}">{body}</pre>'

def menu_scr(title, items, pick=None):
    rows = [f'<span class="ti-hd">{esc(title)}</span>']
    for i, it in enumerate(items):
        t = f"{i + 1}:{it}"
        rows.append(f'<span class="ti-sel">{esc(t)}</span>' if it == pick else esc(t))
    return f'<pre class="ti-scr" role="img" aria-label="Calculator menu {esc(title)}">' + "\n".join(rows) + "</pre>"

def run(name, path, ins):
    sc = [("menu", m) for m in path] + [("menu", v) if isinstance(v, str) else ("in", v) for v in ins] + [("key", 45), ("menu", "CONTINUE")]
    c = Calc(prog(name), sc); c.run()
    return c

def walk(name, title, problem, path, ins, typed, notes, why=""):
    """One worked example: problem, why this menu, the exact keys, the input screen and the real work screen."""
    c = run(name, path, ins)
    M = menus(name)
    picks = path + [v for v in ins if isinstance(v, str)]
    steps = [f"Press {k('prgm')}, choose <b>{name}</b>, then press {k('enter')} {k('enter')}."]
    seq = [x for x in path] ; ii = 0; pi = 0
    # rebuild the order of menu picks and inputs as the program asks for them
    order = [("menu", m) for m in path] + [("menu", v) if isinstance(v, str) else ("in", v) for v in ins]
    titles = c.menus
    for kind, v in order:
        if kind == "menu":
            t = titles[pi].replace("…", "..."); pi += 1
            n = M[t].index(v) + 1
            steps.append(f"On <b>{esc(t)}</b> pick <b>{esc(v)}</b> (press {k(n)}).")
        else:
            p = c.prompts[ii].strip(); shown = typed[ii]; ii += 1
            steps.append(f"<b>{esc(p)}?</b> type {k(shown)} then {k('enter')}.")
    steps.append(f"Read the work. {k('▼')} scrolls, {k('clear')} when you're done, then pick <b>CONTINUE</b> to solve another.")
    disp = [s for s in c.screens[1:] if isinstance(s, str)]
    inscr = wrap([d for d in disp][:4] + [f"{p}{t}" for p, t in zip(c.prompts, typed)])
    work = wrap(["WORK AND ANSWER"] + c.works[-1].split("!"))
    out = f'<div class="ti-walk"><h4>{esc(title)}</h4><p>{problem}</p>'
    if why: out += f'<p class="ti-why"><b>Which menu?</b> {why}</p>'
    out += '<ol class="steps ti-steps">' + "".join(f"<li>{s}</li>" for s in steps) + "</ol>"
    out += '<div class="ti-row">' + f'<figure>{scr(inscr, "Calculator input screen for " + title)}<figcaption>What you type</figcaption></figure>'
    out += f'<figure>{scr(work, "Calculator work and answer screen for " + title, "tall")}<figcaption>The work screen (scroll it on the calculator)</figcaption></figure></div>'
    if notes: out += '<ul class="ti-notes">' + "".join(f"<li>{n}</li>" for n in notes) + "</ul>"
    return out + "</div>"

def install(names):
    btns = "".join(f'<a class="navbtn solid" href="{RAW}{n}.8xp" download>Download {n}.8xp</a> ' for n in names)
    src = " · ".join(f'<a href="{DL}{n}.txt">{n} code</a>' for n in names)
    return f'''<p>{btns}</p><p class="sub">Want to read the program itself? {src} (every line, as you'd see it in the program editor).</p>
<ol class="steps"><li>Install <b>TI Connect CE</b> (free from Texas Instruments) on a computer.</li>
<li>Plug in the calculator with its USB cable and turn it on.</li>
<li>Drag the .8xp file onto the calculator in TI Connect CE. If it asks where to send it, pick <b>RAM</b>.</li>
<li>On the calculator press {k('prgm')}, pick the program and press {k('enter')} twice. It switches to degree mode for you.</li></ol>
{box("plain", "If something goes wrong", f"<b>ERR:ARCHIVED</b>: press {k('2nd')} {k('+')} (MEM), choose Mem Management, then Prgm, pick the program and press enter to unarchive it. <b>ERR:SYNTAX</b> on a line with toString: update the calculator to OS 5.2 or newer with TI Connect CE. To stop a program while it's running, press {k('on')}.")}
{box("tip", "No computer?", "A friend with the program can send it to you calculator-to-calculator with the link cable: on both, press 2nd X,θ,T,n (LINK). On theirs pick SEND, Prgm, the program; on yours pick RECEIVE. Typing it in by hand is possible but long, so the cable is the easy way.")}
{box("trap", "Check with your teacher first", "Some teachers allow programs on tests and some don't. Even if yours doesn't, the program is great for checking homework: do the problem by hand, then compare with the work screen step by step.")}'''

def map_html(name, titles):
    M = menus(name)
    return '<div class="ti-row">' + "".join(f"<figure>{menu_scr(t, M[t])}</figure>" for t in titles) + "</div>"

# ======================================================================= Unit 4: M3CTRIG
def unit4_chapter():
    INTRO = f'''<p><b>M3CTRIG</b> is a TI-84 Plus CE program for this unit. You tell it what you know about the triangle, it picks the right law and shows the <b>whole work</b>: the formula, your numbers plugged in, every step and the answer, with exact angles in degrees. It also finds the area, handles every SSA case (0, 1 or 2 triangles) and has notes slides for the whole unit.</p>
{box("plain", "Think of it as a tutor, not a shortcut", "The program never just prints an answer. It shows the same steps your teacher wants on paper, so you can learn the method from it and check your own work line by line.")}
<div class="tblwrap"><table><tr><th>If the problem gives you…</th><th>Pick</th><th>What it uses</th></tr>
<tr><td>3 sides</td><td>3 SIDES (SSS)</td><td>Law of Cosines for two angles, then 180°</td></tr>
<tr><td>2 sides and the angle between them</td><td>2 SIDES+ANGLE IN</td><td>Law of Cosines for the side, then Cosines again for an angle</td></tr>
<tr><td>2 angles and any side</td><td>2 ANGLES+A SIDE</td><td>180° for the 3rd angle, then Law of Sines</td></tr>
<tr><td>2 sides and an angle <i>not</i> between them</td><td>2 SIDE+ANGLE OUT</td><td>Law of Sines and the 0/1/2 triangle check</td></tr>
<tr><td>a right triangle</td><td>RIGHT TRIANGLE</td><td>SOH CAH TOA and Pythagoras</td></tr>
<tr><td>"find the area"</td><td>AREA</td><td>½ab sin C, Heron, or ½bh</td></tr>
<tr><td>two boats, planes or paths from one point</td><td>MORE → 2 PATHS APART</td><td>Law of Cosines (it's SAS)</td></tr></table></div>'''
    W = [
     walk("M3CTRIG", "3 sides (SSS)", "A triangle has sides 5, 7 and 9. Find all three angles and the area.",
          ["SOLVE A TRIANGLE", "3 SIDES (SSS)"], [5, 7, 9], ["5", "7", "9"],
          ["It finds the angle across from the <b>longest</b> side first with the Law of Cosines, so an obtuse angle can't trick it.",
           "cos C came out negative (−0.1), which is how you know C is obtuse (95.7°).",
           "If the sides can't make a triangle (like 2, 3, 9) it tells you instead of crashing."],
          "No angles are given, so there's no angle-side pair for the Law of Sines."),
     walk("M3CTRIG", "2 sides and the angle between (SAS)", "a = 7, b = 9 and the angle between them is C = 50°. Find c, the other angles and the area.",
          ["SOLVE A TRIANGLE", "2 SIDES+ANGLE IN"], [7, 9, 50], ["7", "9", "50"],
          ["c² comes first. The program shows c² before taking the square root, like your teacher wants.",
           "For angle A it uses the Law of Cosines again instead of the Law of Sines. That avoids the classic mistake where sin⁻¹ gives the acute angle when the real angle is obtuse."],
          "The angle is <i>between</i> the two sides, so this is SAS."),
     walk("M3CTRIG", "2 angles and a side (AAS)", "A = 40°, B = 60° and a = 10. Find C, b and c.",
          ["SOLVE A TRIANGLE", "2 ANGLES+A SIDE"], [40, 60, "SIDE a (OPP A)", 10], ["40", "60", "10"],
          ["After you type the angles it asks <b>which</b> side you know. Pick the one across from the angle with the same letter.",
           "The ratio (side ÷ sin of its angle) is the same for all three pairs. That one number gives every side."],
          "Two angles are known, so the third is 180 minus the others, and then every angle has a known partner."),
     walk("M3CTRIG", "SSA: the ambiguous case", "A = 35°, a = 8 and b = 12. How many triangles are there? Solve them.",
          ["SOLVE A TRIANGLE", "2 SIDE+ANGLE OUT"], [35, 8, 12], ["35", "8", "12"],
          ["It finds the height h = b sin A = 6.883. Because h &lt; a &lt; b, the side a can swing to two spots: <b>two triangles</b>.",
           "Triangle 2 always uses B′ = 180° − B, then finishes like normal.",
           "If a were shorter than h it would say <b>no triangle</b>, and if a ≥ b only one."],
          "The angle you know (A) is not between the two sides you know. That's SSA."),
     walk("M3CTRIG", "Right triangle: a leg and an angle", "In a right triangle, A = 28° and the leg across from A is 12. Find the hypotenuse and the other leg.",
          ["SOLVE A TRIANGLE", "RIGHT TRIANGLE", "LEG+ANGLE"], [28, "ACROSS FROM A", 12], ["28", "12"],
          ["It asks whether your leg is <b>across from</b> the angle (opposite) or <b>next to</b> it (adjacent), then picks SIN or TAN for you."],
          "There's a 90° angle, so SOH CAH TOA is faster than the big laws."),
     walk("M3CTRIG", "Area from 3 sides (Heron)", "Find the area of a triangle with sides 5, 7 and 9.",
          ["SOLVE A TRIANGLE", "AREA", "3 SIDES (HERON)"], [5, 7, 9], ["5", "7", "9"],
          ["Heron's formula needs no angles. Same answer as ½ab sin C after the SSS solve (17.41)."]),
     walk("M3CTRIG", "Two paths from one point", "Two hikers leave camp. One walks 300 m, the other 400 m, and the angle between their paths is 60°. How far apart are they?",
          ["SOLVE A TRIANGLE", "MORE", "2 PATHS APART"], [300, 400, 60], ["300", "400", "60"],
          ["Word problems like boats, planes and hikers are SAS in disguise. Distance = speed × time if they give speeds."]),
    ]
    HOW = f'''<p>Here's what the program does inside, so you know you could do it yourself.</p>
<ol class="steps"><li><b>Degree mode.</b> It switches the calculator to degrees when it starts, so sin 30 = 0.5.</li>
<li><b>SSS and SAS use the Law of Cosines for angles.</b> sin⁻¹ only ever gives angles under 90°, so it can't see an obtuse angle. cos⁻¹ can, so the program uses it whenever it can.</li>
<li><b>SSA checks the cases in order.</b> It computes sin B = b sin A / a. More than 1 → no triangle. Exactly 1 → one right triangle. If A is acute and a &lt; b → two triangles (B and 180° − B). If a ≥ b → one. If A is 90° or more, a has to be the longest side.</li>
<li><b>It never rounds in the middle.</b> The screen shows 3 decimals, but the calculator keeps every digit until the last step.</li></ol>
{box("tip", "Check your install", "Run 3 SIDES (SSS) with 5, 7, 9. You should get C = 95.739°, A = 33.557°, B = 50.704° and area 17.412. If you do, everything is working.")}'''
    NOTES = f'''<p>Pick <b>NOTES</b> on the main menu for slides you can flip with {k('◀')} {k('▶')}: Which law?, Law of Sines, Law of Cosines, SSA cases, Area, Right triangle and Common mistakes. <b>MORE → WHICH LAW? NOTES</b> jumps straight to the "which law" slides.</p>'''
    return chapter("calc-ch-m4", "Calculator Program", "TI-84 program", [
        topic("calc-m4", "M3CTRIG: a triangle solver that shows the work", INTRO + install(["M3CTRIG"]), sub="TI-84 Plus CE program for Unit 4."),
        topic("calc-map-m4", "The menus", map_html("M3CTRIG", ["M3CTRIG UNIT 4", "WHAT DO I KNOW?", "RIGHT TRIANGLE", "TRIANGLE AREA", "MORE"]) + NOTES,
              sub="Every menu in the program. The highlighted item is where you'd go."),
        topic("calc-walk-m4", "Walkthroughs: every kind of triangle", "".join(W), sub="Real screens from the program, with the exact keys to press."),
        topic("calc-how-m4", "How the program thinks", HOW, sub="The logic inside, in plain words."),
    ])

# ======================================================================= Cumulative: M3CFINAL
def final_chapter():
    INTRO = f'''<p><b>M3CFINAL</b> covers the whole semester in one program: the triangle solver from Unit 4 plus quadratics, radicals, absolute value, circles, arcs and sectors, polygons, special right triangles, shaded areas and 3D solids. Every solver shows the full <b>work and answer</b>, with exact answers (fractions, radicals, π and a + bi) next to the decimals.</p>
<div class="tblwrap"><table><tr><th>Problem on the review</th><th>Menu path</th></tr>
<tr><td>Solve by factoring (Review #2 #1–2)</td><td>QUADRATICS → FACTOR (AC), or BOTH SIDES FORM if terms are on both sides</td></tr>
<tr><td>Roots in a + bi form (#3–4)</td><td>QUADRATICS → SOLVE AX²+BX+C=0</td></tr>
<tr><td>Center and radius from x² + y² + … = 0 (#5–6)</td><td>CIRCLES → CENTER+RADIUS</td></tr>
<tr><td>Equation from a center and a point (#7–11)</td><td>CIRCLES → WRITE EQUATION → CENTER+A POINT</td></tr>
<tr><td>Add or multiply radicals (#12–15)</td><td>QUADRATICS → RADICALS+ABS → ADD RADICALS / MULTIPLY RADICAL</td></tr>
<tr><td>Angle from an arc length (#16)</td><td>AREA+SECTORS → FIND ANGLE OR R → ANGLE FROM ARC</td></tr>
<tr><td>Arc length, sector area, the big slice (#17–19)</td><td>AREA+SECTORS → ARC+SECTOR</td></tr>
<tr><td>Angle from a sector area (#20)</td><td>AREA+SECTORS → FIND ANGLE OR R → ANGLE FROM AREA</td></tr>
<tr><td>Vertex, max/min, range, vertex form</td><td>QUADRATICS → VERTEX+GRAPH</td></tr>
<tr><td>Tangent line to a circle</td><td>CIRCLES → TANGENT LINE</td></tr>
<tr><td>Regular polygon area, 45-45-90 and 30-60-90</td><td>AREA+SECTORS → REGULAR POLYGON / SPECIAL RIGHT</td></tr>
<tr><td>Volume, surface area, frustum, scale factor</td><td>3D SOLIDS</td></tr>
<tr><td>Law of Sines or Cosines, SSA, triangle area</td><td>TRIANGLES</td></tr></table></div>
{box("tip", "Typing π and √", f"When a problem gives an arc like 7π, type it with π ({k('2nd')} {k('^')}). Type √ with {k('2nd')} {k('x²')}. The program understands both.")}'''
    W = [
     walk("M3CFINAL", "Solve by factoring with terms on both sides", "Solve 3x² − 18x + 11 = −5x + 7.",
          ["QUADRATICS (U1)", "BOTH SIDES FORM"], [3, -18, 11, 0, -5, 7], ["3", "⁻18", "11", "0", "⁻5", "7"],
          ["It moves everything to the left for you (3x² − 13x + 4 = 0), then solves.",
           "The fractions line is what a factoring answer looks like: x = 4 or x = 1/3.",
           f"Use {k('(-)')} for negatives, not the minus key."], "Terms are on both sides, so let the program move them."),
     walk("M3CFINAL", "Factor with the AC method", "Factor 6x² + 7x − 3.",
          ["QUADRATICS (U1)", "FACTOR (AC)"], [6, 7, -3], ["6", "7", "⁻3"],
          ["It shows the two numbers (−2 and 9) that multiply to ac = −18 and add to b = 7, then the factored form.",
           "If nothing works with whole numbers it says so and sends you to the quadratic formula."]),
     walk("M3CFINAL", "Complex roots in a + bi form", "Find the roots of x² + 12x + 61 = 0.",
          ["QUADRATICS (U1)", "SOLVE AX²+BX+C=0"], [1, 12, 61], ["1", "12", "61"],
          ["The discriminant is −100, so the roots are complex.", "The EXACT line is the a + bi answer: −6 ± 5i."]),
     walk("M3CFINAL", "Center and radius (completing the square)", "Find the center and radius of x² + y² + 12x + 20y + 36 = 0.",
          ["CIRCLES (U2)", "CENTER+RADIUS"], [12, 20, 36], ["12", "20", "36"],
          ["D is the number with x, E is the number with y, F is the plain number.",
           "It shows (half of D)² and (half of E)², which is exactly the completing-the-square step."]),
     walk("M3CFINAL", "Equation from a center and a point", "Write the circle with center (6, 3) that passes through (15, −1).",
          ["CIRCLES (U2)", "WRITE EQUATION", "CENTER+A POINT"], [6, 3, 15, -1], ["6", "3", "15", "⁻1"],
          ["The equation wants r², so don't square-root it: (x − 6)² + (y − 3)² = 97."]),
     walk("M3CFINAL", "Tangent line", "Find the tangent line to (x − 1)² + (y − 2)² = 25 at (4, 6).",
          ["CIRCLES (U2)", "TANGENT LINE"], [1, 2, 4, 6], ["1", "2", "4", "6"],
          ["Radius slope 4/3, so the tangent slope is the negative reciprocal −3/4, then y = mx + b with exact fractions."]),
     walk("M3CFINAL", "Add radicals", "Simplify −10√175 + √112.",
          ["QUADRATICS (U1)", "RADICALS+ABS", "ADD RADICALS"], [-10, 175, 1, 112], ["⁻10", "175", "1", "112"],
          ["It simplifies each radical first (−50√7 and 4√7). Same radicand, so the fronts add: −46√7.",
           "To subtract, type the second number negative."]),
     walk("M3CFINAL", "Angle from an arc length", "AB = 9 is a radius and arc BC = 7π. Find ∠BAC.",
          ["AREA+SECTORS(3A)", "FIND ANGLE OR R", "ANGLE FROM ARC"], [9, 7 * 3.141592653589793], ["9", "7π"],
          ["Type 7π as 7 then π. The π's cancel and the angle is 140°."]),
     walk("M3CFINAL", "Arc length, sector area and the big slice", "In a circle of radius 2 the central angle is 110°. Find the arc, the sector and the area of the larger sector.",
          ["AREA+SECTORS(3A)", "ARC+SECTOR"], [2, 110], ["2", "110"],
          ["Every answer comes with an exact π form (like 25π/9) and a decimal.", "The BIG SLICE lines use 360° − θ, for shaded regions bigger than half."]),
     walk("M3CFINAL", "Volume and surface area of a cone", "A cone has radius 5 and height 12. Find the slant height, volume and surface area.",
          ["3D SOLIDS (3B)", "CONE", "RADIUS+HEIGHT"], [5, 12], ["5", "12"],
          ["Slant height comes first (Pythagoras), because surface area needs it. Volume uses the true height."]),
     walk("M3CFINAL", "Scale factor", "Two similar cylinders have heights 4 and 10. The small one holds 40 cm³. What does the big one hold?",
          ["3D SOLIDS (3B)", "SCALE FACTOR", "2 LENGTHS"], [4, 10, 0, 40], ["4", "10", "0", "40"],
          ["Type 0 for any measurement you don't have.", "Lengths × k, areas × k², volumes × k³."]),
    ]
    MAPS = map_html("M3CFINAL", ["M3C FINAL REVIEW", "QUADRATICS (U1)", "RADICALS+ABS", "CIRCLES (U2)", "AREA+SECTORS(3A)", "3D SOLIDS (3B)", "WHAT DO I KNOW?"])
    NOTES = f'''<p><b>NOTES</b> has slides for every unit: the triangle laws plus Quadratics, Radicals + abs, Circles, Sectors + polygons and 3D solids. Flip with {k('◀')} {k('▶')}, {k('clear')} goes back.</p>
{box("tip", "Check your install", "QUADRATICS → SOLVE with 1, 12, 61 should give EXACT X = −6 ± 5i. CIRCLES → CENTER+RADIUS with 12, 20, 36 should give (x + 6)² + (y + 10)² = 100.")}'''
    return chapter("calc-ch-mr", "Calculator Program", "TI-84 program", [
        topic("calc-mr", "M3CFINAL: the whole semester in one program", INTRO + install(["M3CFINAL"]), sub="TI-84 Plus CE program for the cumulative."),
        topic("calc-map-mr", "The menus", MAPS + NOTES, sub="Main menu, one menu per unit, and the triangle menu."),
        topic("calc-walk-mr", "Walkthroughs: the Review #2 problem types", "".join(W), sub="Real screens from the program, with the exact keys to press."),
    ])
