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
class _Progs(dict):
    """program lines by name (physics builders are imported only when needed)"""
    def __missing__(self, k):
        import importlib
        mod = importlib.import_module({"P1MOTION": "p1", "P2FORCE": "p2", "P3ENERGY": "p3", "P4CIRCLE": "p4"}[k])
        self[k] = mod.L; return mod.L
PROGS = _Progs(M3CTRIG=m3c.TRIG, M3CFINAL=m3c.FINAL)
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
    steps.append(f"The work opens on its own screen and stays there. {k('▼')} {k('▲')} move one line, {k('▶')} {k('◀')} jump a whole screen. Press {k('clear')} when you're done, then pick <b>CONTINUE</b> to solve another (or <b>SEE WORK AGAIN</b>).")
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

def install(names, physics=False):
    btns = "".join(f'<a class="navbtn solid" href="{RAW}{n}.8xp" download>Download {n}.8xp</a> ' for n in names)
    src = " · ".join(f'<a href="{DL}{n}.txt">{n} code</a>' for n in names)
    return f'''<p>{btns}</p><p class="sub">Want to read the program itself? {src} (every line, as you'd see it in the program editor).</p>
<ol class="steps"><li>Install <b>TI Connect CE</b> (free from Texas Instruments) on a computer.</li>
<li>Plug in the calculator with its USB cable and turn it on.</li>
<li>Drag the .8xp file onto the calculator in TI Connect CE. If it asks where to send it, pick <b>RAM</b>.</li>
<li>On the calculator press {k('prgm')}, pick the program and press {k('enter')} twice. It switches to degree mode for you.</li></ol>
{box("tip", "g = 9.8 and scientific notation", f"The physics programs use g = 9.8 m/s² like your class (MORE → SET G switches to 10). Type numbers like 6.67×10⁻¹¹ as 6.67 {k('2nd')} {k(',')} {k('(-)')} 11. The {k('2nd')} {k(',')} key makes the E. Tiny and huge answers show the same way, like 3.27ᴇ⁻7, instead of rounding to 0.") if physics else ""}
{box("tip", "Reading the work screen", f"After you type the last number, the work opens on its own screen and <b>waits for you</b>. It never closes by itself. {k('▼')} and {k('▲')} move one line at a time, {k('▶')} and {k('◀')} jump a whole screen. The bottom line, like <b>UP/DOWN CLEAR=DONE 9/18</b>, means you're seeing up to line 9 of 18. Press {k('clear')} when you're done, then pick <b>SEE WORK AGAIN</b> to scroll it from the top, <b>CONTINUE</b> to solve another, or <b>MAIN MENU</b>. If you type a number that can't work (a side of 0, an angle of 200°), you get a CHECK YOUR NUMBERS screen instead of an error.")}
{box("plain", "If something goes wrong", f"<b>ERR:ARCHIVED</b>: press {k('2nd')} {k('+')} (MEM), choose Mem Management, then Prgm, pick the program and press enter to unarchive it. <b>ERR:SYNTAX</b> on a line with toString: update the calculator to OS 5.2 or newer with TI Connect CE. To stop a program while it's running, press {k('on')}.")}
{box("tip", "No computer?", "A friend with the program can send it to you calculator-to-calculator with the link cable: on both, press 2nd X,θ,T,n (LINK). On theirs pick SEND, Prgm, the program; on yours pick RECEIVE. Typing it in by hand is possible but long, so the cable is the easy way.")}
{box("trap", "Check with your teacher first", "Some teachers allow programs on tests and some don't. Even if yours doesn't, the program is great for checking homework: do the problem by hand, then compare with the work screen step by step.")}'''

def map_html(name, titles):
    M = menus(name)
    return '<div class="ti-row">' + "".join(f"<figure>{menu_scr(t, M[t])}</figure>" for t in titles) + "</div>"

# ======================================================================= Unit 4: M3CTRIG
def unit4_chapter():
    INTRO = f'''<p><b>M3CTRIG</b> is a TI-84 Plus CE program for this unit. You tell it what you know about the triangle, it picks the right law and shows the <b>whole work</b>: the formula, your numbers plugged in, every step and the answer, with exact angles in degrees. It has its own <b>Law of Sines</b> and <b>Law of Cosines</b> solvers for "use the law to find x" questions, finds the area, handles every SSA case (0, 1 or 2 triangles) and has notes slides for the whole unit.</p>
{box("plain", "Think of it as a tutor, not a shortcut", "The program never just prints an answer. It shows the same steps your teacher wants on paper, so you can learn the method from it and check your own work line by line.")}
<div class="tblwrap"><table><tr><th>If the problem gives you…</th><th>Pick</th><th>What it uses</th></tr>
<tr><td>"use the Law of Sines to find…"</td><td>LAW OF SINES → FIND A SIDE or FIND AN ANGLE</td><td>a/sin A = b/sin B, one step</td></tr>
<tr><td>"use the Law of Cosines to find…"</td><td>LAW OF COSINES → FIND A SIDE or FIND AN ANGLE</td><td>c² = a² + b² − 2ab cos C, one step</td></tr>
<tr><td>3 sides</td><td>3 SIDES (SSS)</td><td>Law of Cosines for two angles, then 180°</td></tr>
<tr><td>2 sides and the angle between them</td><td>2 SIDES+ANGLE IN</td><td>Law of Cosines for the side, then Cosines again for an angle</td></tr>
<tr><td>2 angles and any side</td><td>2 ANGLES+A SIDE</td><td>180° for the 3rd angle, then Law of Sines</td></tr>
<tr><td>2 sides and an angle <i>not</i> between them</td><td>2 SIDE+ANGLE OUT</td><td>Law of Sines and the 0/1/2 triangle check</td></tr>
<tr><td>a right triangle</td><td>MORE → RIGHT TRIANGLE</td><td>SOH CAH TOA and Pythagoras</td></tr>
<tr><td>"find the area"</td><td>MORE → AREA</td><td>½ab sin C, Heron, or ½bh</td></tr>
<tr><td>two boats, planes or paths from one point</td><td>MORE → 2 PATHS APART</td><td>Law of Cosines (it's SAS)</td></tr></table></div>'''
    W = [
     walk("M3CTRIG", "Law of Sines: find a side", "A = 40°, B = 60° and a = 10. Use the Law of Sines to find b.",
          ["SOLVE A TRIANGLE", "LAW OF SINES", "FIND A SIDE"], [40, 10, 60], ["40", "10", "60"],
          ["Type the pair you know fully first (angle A and the side a across from it), then the angle across from the side you want.",
           "It also gives the third angle, C = 180° − A − B, in case the problem asks for it."],
          "You know an angle <i>and the side across from it</i>. That full pair is what the Law of Sines needs."),
     walk("M3CTRIG", "Law of Sines: find an angle", "A = 30°, a = 6 and b = 10. Use the Law of Sines to find B.",
          ["SOLVE A TRIANGLE", "LAW OF SINES", "FIND AN ANGLE"], [30, 6, 10], ["30", "6", "10"],
          ["sin⁻¹ only gives the acute answer, so the program also shows the obtuse one, 180° − B, when it could work too. Use the picture to choose, or use 2 SIDE+ANGLE OUT to solve both triangles.",
           "If sin B comes out bigger than 1, it says no triangle fits."],
          "You know the A–a pair and want the angle across from b."),
     walk("M3CTRIG", "Law of Cosines: find a side", "a = 7, b = 9 and the angle between them is C = 50°. Use the Law of Cosines to find c.",
          ["SOLVE A TRIANGLE", "LAW OF COSINES", "FIND A SIDE"], [7, 9, 50], ["7", "9", "50"],
          ["C has to be the angle <b>between</b> a and b. It shows c² first, then the square root."],
          "Two sides and the angle between them (SAS): no full angle-side pair, so Sines can't start."),
     walk("M3CTRIG", "Law of Cosines: find an angle", "A triangle has sides a = 5, b = 7 and c = 9. Use the Law of Cosines to find C.",
          ["SOLVE A TRIANGLE", "LAW OF COSINES", "FIND AN ANGLE"], [5, 7, 9], ["5", "7", "9"],
          ["It finds the angle across from the side you type <b>last</b> (c). To get another angle, type the sides in a different order.",
           "cos C is negative here, so C is obtuse. cos⁻¹ handles that correctly, which sin⁻¹ can't."],
          "Three sides and no angles (SSS)."),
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
          ["SOLVE A TRIANGLE", "MORE", "RIGHT TRIANGLE", "LEG+ANGLE"], [28, "ACROSS FROM A", 12], ["28", "12"],
          ["It asks whether your leg is <b>across from</b> the angle (opposite) or <b>next to</b> it (adjacent), then picks SIN or TAN for you."],
          "There's a 90° angle, so SOH CAH TOA is faster than the big laws."),
     walk("M3CTRIG", "Area from 3 sides (Heron)", "Find the area of a triangle with sides 5, 7 and 9.",
          ["SOLVE A TRIANGLE", "MORE", "AREA", "3 SIDES (HERON)"], [5, 7, 9], ["5", "7", "9"],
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
        topic("calc-map-m4", "The menus", map_html("M3CTRIG", ["M3CTRIG UNIT 4", "WHAT DO I KNOW?", "LAW OF SINES", "LAW OF COSINES", "MORE", "RIGHT TRIANGLE", "TRIANGLE AREA"]) + NOTES,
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
<tr><td>Law of Sines or Law of Cosines on their own</td><td>TRIANGLES → LAW OF SINES or LAW OF COSINES</td></tr>
<tr><td>Solve a whole triangle, SSA, area</td><td>TRIANGLES (area and right triangles are under MORE)</td></tr></table></div>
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

# ======================================================================= Physics (My class units)
def coaster_walk():
    """the multi-point coaster: one growing work screen, real output"""
    sc = [("menu", "ENERGY+COASTERS"), ("menu", "COASTER POINTS"), ("in", 500), ("in", 30), ("in", 0),
          ("in", 10), ("menu", "FLAT/JUST SPEED"), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
          ("in", 20), ("menu", "TOP OF A HILL"), ("in", 8), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
          ("in", 5), ("menu", "TOP OF A LOOP"), ("in", 6), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
          ("in", 0), ("menu", "BOTTOM OF LOOP"), ("in", 6), ("key", 45), ("menu", "CONTINUE"), ("menu", "DONE")]
    c = Calc(prog("P3ENERGY"), sc); c.run()
    work = wrap(["WORK AND ANSWER"] + c.works[-1].split("!"))
    M = menus("P3ENERGY")
    steps = [f"Press {k('prgm')}, choose <b>P3ENERGY</b>, press {k('enter')} {k('enter')}, then pick <b>ENERGY+COASTERS</b> → <b>COASTER POINTS</b>.",
             f"Type the mass ({k('500')}), the starting height ({k('30')}) and starting speed ({k('0')}). Type 0 for the mass if the problem doesn't give one.",
             f"<b>POINT B</b>: type its height ({k('10')}), then pick what the track does there. Flat means you only want the speed.",
             "Read the work, press <b>clear</b>, pick <b>CONTINUE</b>, then <b>NEXT POINT</b>.",
             f"<b>POINT C</b>: height {k('20')}, pick <b>TOP OF A HILL</b>, type the curve radius ({k('8')}). It adds the speed and the track force.",
             f"Keep going: point D at {k('5')} m is the <b>TOP OF A LOOP</b> (radius 6), point E at {k('0')} m is the <b>BOTTOM OF LOOP</b>.",
             "Every point is added to the <b>same work screen</b>, so at the end you can scroll through all of them. Pick <b>DONE</b> when you're finished, or <b>START OVER</b> for a new coaster."]
    out = '<div class="ti-walk"><h4>Roller coaster with several points (the one that didn\'t work before)</h4>'
    out += "<p>A 500 kg coaster starts from rest at 30 m. Find its speed at B (10 m), at C (top of a 20 m hill, radius 8 m), at D (top of a loop 5 m up, radius 6 m) and at E (bottom of the loop), plus the track force at each curve.</p>"
    out += '<ol class="steps ti-steps">' + "".join(f"<li>{x}</li>" for x in steps) + "</ol>"
    out += f'<div class="ti-row"><figure>{menu_scr("THE TRACK HERE", M["THE TRACK HERE"], "TOP OF A HILL")}<figcaption>Pick the track shape at each point</figcaption></figure>'
    out += f'<figure>{scr(work, "Coaster work screen with every point", "tall")}<figcaption>One work screen for the whole ride</figcaption></figure></div>'
    out += '<ul class="ti-notes"><li>At C the track force comes out negative, which means the coaster is going too fast to stay on that hill (it would leave the track). The program says so.</li><li>At the loop it also shows the minimum speed √(gR) and how many g\'s the riders feel.</li><li>If a point is higher than the energy allows, it tells you the coaster can\'t reach it.</li></ul></div>'
    return out

def phys_install_intro(name, what, table_rows):
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in table_rows)
    return f'''<p><b>{name}</b> is a TI-84 Plus CE program for this unit. {what} Every solver ends on a <b>work and answer</b> screen: the givens, the equation, your numbers plugged in, each step and the answer with units, the way your teacher wants it on paper.</p>
<div class="tblwrap"><table><tr><th>If the problem says…</th><th>Menu path</th></tr>{rows}</table></div>'''

def unit3_calc_chapter():
    intro = phys_install_intro("P3ENERGY", "It replaces the old PHYSNOTE program. It has a rebuilt multi-point roller coaster tool and many more momentum situations.", [
        ("speed after a drop, hill or slide", "ENERGY+COASTERS → DROP/HILL SPEED"),
        ("a roller coaster with points A, B, C…", "ENERGY+COASTERS → COASTER POINTS"),
        ("something drops into a moving cart (it slows down)", "MOMENTUM → DROP INTO CART"),
        ("two things crash and stick", "MOMENTUM → STICK TOGETHER"),
        ("they bounce, and you know one final speed", "MOMENTUM → BOUNCE (1 KNOWN)"),
        ("skaters push apart, a gun recoils, something explodes", "MOMENTUM → PUSH APART"),
        ("a person jumps off a moving cart", "MOMENTUM → MORE → JUMP OFF A CART"),
        ("bullet into a hanging block (ballistic pendulum)", "MOMENTUM → BULLET+BLOCK, or MORE → HEIGHT TO BULLET"),
        ("average force from a change in speed (bat, wall, airbag)", "MOMENTUM → IMPULSE → FORCE FROM DV"),
        ("impulse from an F–t graph", "MOMENTUM → IMPULSE → F-T GRAPH"),
        ("heat or friction force from energy lost", "ENERGY+COASTERS → HEAT/FRICTION"),
        ("springs (launch, squish, drop onto)", "ENERGY+COASTERS → SPRINGS"),
        ("work at an angle, power, F–d graph", "WORK+POWER"),
        ("crash then slide, slide then crash, spring then crash, bounce", "MULTI-STEP")])
    W = [coaster_walk(),
     walk("P3ENERGY", "Something drops into a moving cart", "Indiana Jones (80 kg) drops straight down into a 200 kg mine cart rolling at 6 m/s. How fast does the cart go now? How much kinetic energy is lost?",
          ["MOMENTUM", "DROP INTO CART"], [200, 6, 80], ["200", "6", "80"],
          ["He falls straight down, so he brings <b>no sideways momentum</b>. The same momentum is now shared by more mass, so the cart slows down.",
           "Kinetic energy isn't kept: it turns into heat and sound when he lands.",
           "Something thrown in sideways? Use STICK TOGETHER instead. Sand leaking out the bottom? The speed doesn't change."]),
     walk("P3ENERGY", "Bullet into a hanging block (ballistic pendulum)", "A 0.05 kg bullet at 400 m/s hits and sticks in a 2 kg block hanging on a 6 m string. How high does it swing and at what angle?",
          ["MOMENTUM", "BULLET+BLOCK"], [0.05, 400, 2, 6], [".05", "400", "2", "6"],
          ["Two steps: momentum for the crash, then energy for the swing. Energy is <b>not</b> kept in the crash, so you can't do it in one step."]),
     walk("P3ENERGY", "Push apart (skaters, recoil, explosions)", "A 60 kg and a 40 kg skater push off each other from rest. The 60 kg skater moves left at 2 m/s. Find the other skater's velocity.",
          ["MOMENTUM", "PUSH APART"], [60, 40, 0, -2], ["60", "40", "0", "⁻2"],
          [f"Left is negative: type it with {k('(-)')}.", "Kinetic energy goes <b>up</b> here. It comes from the push (or the spring, or the explosion)."]),
     walk("P3ENERGY", "Jumping off a moving cart", "A 40 kg kid rides an 80 kg cart at 3 m/s and jumps off backward at 3 m/s (relative to the ground). How fast is the cart going now?",
          ["MOMENTUM", "MORE", "JUMP OFF A CART"], [80, 40, 3, -3], ["80", "40", "3", "⁻3"],
          ["Jumping backward pushes the cart forward, so it speeds up to 6 m/s."]),
     walk("P3ENERGY", "Average force from a bat", "A 0.15 kg ball comes in at 30 m/s and leaves the bat at 20 m/s the other way. Contact lasts 0.005 s. Find the impulse and the average force.",
          ["MOMENTUM", "IMPULSE", "FORCE FROM DV"], [0.15, 30, -20, 0.005], [".15", "30", "⁻20", ".005"],
          ["Bouncing back makes a bigger change in velocity (50 m/s, not 30), so a bigger force."]),
     walk("P3ENERGY", "Heat and friction from energy", "A 60 kg sledder starts from rest 20 m up and reaches the bottom at 15 m/s after sliding 40 m. How much energy became heat, and what was the friction force?",
          ["ENERGY+COASTERS", "HEAT/FRICTION"], [60, 20, 0, 0, 15, 40], ["60", "20", "0", "0", "15", "40"],
          ["Heat = energy at the start − energy at the end. Then heat = friction × distance."]),
     walk("P3ENERGY", "Crash, then slide to a stop", "A 1500 kg car at 20 m/s rear-ends a 1000 kg car at rest. They lock together and skid with μ = 0.6. How far do they slide?",
          ["MULTI-STEP", "CRASH THEN SLIDE"], [1500, 20, 1000, 0, 0.6], ["1500", "20", "1000", "0", ".6"],
          ["Step 1 (momentum) gives the speed right after the crash. Step 2 (friction) uses that speed."]),
    ]
    return chapter("calc-ch-c3", "Calculator Program", "TI-84 program", [
        topic("calc-c3", "P3ENERGY: energy and momentum, with the work shown", intro + install(["P3ENERGY"], True), sub="TI-84 Plus CE program for Unit 3."),
        topic("calc-map-c3", "The menus", map_html("P3ENERGY", ["P3ENERGY UNIT 3", "ENERGY+COASTERS", "MOMENTUM", "MOMENTUM MORE", "IMPULSE", "MULTI-STEP", "WORK+POWER"]),
              sub="Every main menu. FIND WHAT? on the main menu asks what you're solving for and sends you to the right one."),
        topic("calc-walk-c3", "Walkthroughs", "".join(W), sub="Real screens from the program, with the exact keys to press."),
    ])

def unit4_phys_calc_chapter():
    intro = phys_install_intro("P4CIRCLE", "It covers circular motion and gravity in lots of detail: periods and rpm, curves, strings, vertical circles, roller coaster loops, hills and dips, Ferris wheels, water buckets, universal gravitation, g on planets, orbits and ratio questions.", [
        ("speed from the period or rpm", "CIRCLE BASICS → SPEED FROM T / RPM/FREQUENCY"),
        ("car on a flat curve, max speed, μ needed", "CURVES+STRINGS → FLAT CURVE / MAX SPEED CURVE"),
        ("banked curve, conical pendulum, rotor ride", "CURVES+STRINGS"),
        ("ball on a string in a vertical circle (top and bottom tension)", "LOOPS+COASTERS → STRING TOP/BOTTM"),
        ("roller coaster loop starting from a height", "LOOPS+COASTERS → FROM A HEIGHT"),
        ("minimum speed at the top, minimum starting height", "LOOPS+COASTERS → MIN TOP SPEED / MIN START HEIGHT"),
        ("over a hill or through a dip (feel lighter/heavier)", "LOOPS+COASTERS → HILLS AND DIPS"),
        ("water bucket, Ferris wheel, pendulum, coaster point", "LOOPS+COASTERS → MORE"),
        ("gravity force between two masses", "GRAVITY+ORBITS → FORCE GMM/R²"),
        ("g on a planet or at a height", "GRAVITY+ORBITS → G ON A PLANET / G AT A HEIGHT"),
        ("satellite speed and period, orbit radius from a period", "GRAVITY+ORBITS → ORBIT SPEED+T / R FROM PERIOD"),
        ("\"what happens if the radius doubles?\"", "MORE → RATIO QUESTIONS")])
    W = [
     walk("P4CIRCLE", "Roller coaster loop from a height", "A 500 kg coaster starts from rest 30 m above the bottom of a loop with radius 10 m. Find the speed and track force at the bottom, side and top. Does it make it?",
          ["LOOPS+COASTERS", "FROM A HEIGHT"], [30, 0, 10, 500], ["30", "0", "10", "500"],
          ["Energy gives the speed at each point (bottom, halfway, top). Then F = mv²/r gives the track force.",
           "At the bottom the track pushes up and has to beat gravity too: FN = mg + mv²/r (7 g's here!).",
           "At the top gravity helps: FN = mv²/r − mg. If that's negative, the coaster falls off. The last line is the lowest start height that works (2.5r)."]),
     walk("P4CIRCLE", "Ball on a string in a vertical circle", "A 0.4 kg ball on a 0.9 m string goes 4 m/s at the top. Find the tension at the top, side and bottom.",
          ["LOOPS+COASTERS", "STRING TOP/BOTTM"], [0.4, 0.9, "THE TOP", 4], [".4", ".9", "4"],
          ["It asks where the speed is given (top, bottom or constant speed), then uses energy to get the other one.",
           "Tension is biggest at the bottom and smallest at the top. The difference is always 6mg when only gravity changes the speed."]),
     walk("P4CIRCLE", "Over a hill", "An 800 kg car goes 15 m/s over the top of a hill with radius 30 m. Find the normal force. How fast before it leaves the road?",
          ["LOOPS+COASTERS", "HILLS AND DIPS"], [800, 15, 30, "TOP OF A HILL"], ["800", "15", "30"],
          ["Over a hill you feel lighter: FN = mg − mv²/r. Above √(gr) the normal force would be negative, so the car goes airborne."]),
     walk("P4CIRCLE", "Car on a flat curve", "An 1800 kg car takes a 40 m radius flat curve at 14 m/s. What friction force is needed, and what's the smallest μ?",
          ["CURVES+STRINGS", "FLAT CURVE"], [1800, 14, 40], ["1800", "14", "40"],
          ["Friction is the force that turns the car. If μ is smaller than this, the car skids outward (really: it keeps going straight)."]),
     walk("P4CIRCLE", "Conical pendulum", "A 0.4 kg ball on a 1.5 m string swings in a horizontal circle with the string 30° from vertical. Find the tension, speed and period.",
          ["CURVES+STRINGS", "CONICAL PEND"], [1.5, 30, 0.4], ["1.5", "30", ".4"],
          ["The vertical part of the tension holds up the weight, and the sideways part is the center force."]),
     walk("P4CIRCLE", "Gravity between two people (scientific notation)", "Find the gravitational force between two 70 kg people 1 m apart.",
          ["GRAVITY+ORBITS", "FORCE GMM/R²"], [70, 70, 1], ["70", "70", "1"],
          ["The answer is about 3.27 × 10⁻⁷ N. The program shows it in scientific notation instead of rounding it to 0."]),
     walk("P4CIRCLE", "Satellite orbit (type 0 for Earth)", "A satellite orbits 400 km above Earth. Find its speed and period.",
          ["GRAVITY+ORBITS", "ORBIT SPEED+T"], [0, 0, 400000], ["0", "0", "400000"],
          [f"Type {k('0')} for the planet's mass and radius and it uses Earth's (5.97ᴇ24 kg, 6.37ᴇ6 m). For other planets, type the mass like 6.42 {k('2nd')} {k(',')} 23.",
           "The orbit radius is from Earth's <b>center</b>, so it adds Earth's radius to the height for you."]),
     walk("P4CIRCLE", "Ratio question", "A car goes around a curve. If its speed doubles and the radius is cut in half, what happens to the center force?",
          ["MORE", "RATIO QUESTIONS", "CENTER FORCE"], [1, 2, 0.5], ["1", "2", ".5"],
          ["Type how many times each thing changes (1 = the same). F = mv²/r, so the force goes up 2² ÷ ½ = 8 times."]),
    ]
    return chapter("calc-ch-c5", "Calculator Program", "TI-84 program", [
        topic("calc-c5", "P4CIRCLE: circular motion and gravity, with the work shown", intro + install(["P4CIRCLE"], True), sub="TI-84 Plus CE program for Unit 4."),
        topic("calc-map-c5", "The menus", map_html("P4CIRCLE", ["P4CIRCLE UNIT 4", "CIRCLE BASICS", "CURVES+STRINGS", "LOOPS+COASTERS", "LOOPS MORE", "GRAVITY+ORBITS", "GRAVITY MORE"]),
              sub="Every main menu. FIND WHAT? on the main menu sends you to the right solver by what you're solving for."),
        topic("calc-walk-c5", "Walkthroughs", "".join(W), sub="Real screens from the program, with the exact keys to press."),
    ])

def unit12_calc_chapter(n):
    if n == 1:
        name, sfx = "P1MOTION", "c1"
        intro = phys_install_intro(name, "It solves kinematics: any three of v₀, v, a, t and Δx, free fall, projectiles, vectors and graphs.", [
            ("find a speed, distance, acceleration or time", "FIND WHAT?"), ("dropped or thrown straight up", "FIND WHAT? → (what you want) → DROPPED/THROWN UP"),
            ("projectiles", "PROJECTILES"), ("slope or area of a graph", "GRAPHS")])
        W = [walk(name, "Dropped from a height", "A rock is dropped from 45 m. How long does it fall and how fast does it hit?",
                  ["FIND WHAT?", "FINAL SPEED V", "DROPPED FROM H"], [45], ["45"], ["It uses g = 9.8 like your class."]),
             walk(name, "Any three of v₀, v, a, t, Δx", "A car speeds up from 10 m/s with a = 2 m/s² for 5 s. How far does it go?",
                  ["FIND WHAT?", "DISTANCE DX", "V0, A, T"], [10, 2, 5], ["10", "2", "5"], ["Pick what you want, then which three you know."])]
        maps = ["P1MOTION UNIT 1", "FIND WHAT?"]
    else:
        name, sfx = "P2FORCE", "c2"
        intro = phys_install_intro(name, "It solves Newton's laws: boxes pushed or pulled at angles with friction, ramps, elevators and scales, pulleys and connected blocks.", [
            ("box pushed or pulled, maybe at an angle", "BOXES+FRICTION → PUSH/PULL A BOX"), ("elevator or scale reading", "BOXES+FRICTION → ELEVATOR/SCALE"),
            ("ramps", "RAMPS"), ("pulleys, Atwood machines, blocks pushed together", "PULLEYS+ROPES")])
        W = [walk(name, "Pulling a box at an angle", "A 50 kg box is pulled with 200 N at 37° above horizontal. μs = 0.5 and μk = 0.2. Does it move, and what's its acceleration?",
                  ["BOXES+FRICTION", "PUSH/PULL A BOX"], [50, 200, 37, 1, 0.5, 0.2], ["50", "200", "37", "1", ".5", ".2"],
                  ["For an angle it asks pull up (1) or push down (2).", "Pulling up at an angle lifts some weight off the floor, so the normal force (and friction) gets smaller."]),
             walk(name, "Elevator scale", "A 60 kg person stands on a scale in an elevator accelerating upward at 2 m/s². What does the scale read?",
                  ["BOXES+FRICTION", "ELEVATOR/SCALE"], [60, 2], ["60", "2"], [f"Accelerating down? Type the acceleration negative with {k('(-)')}."])]
        maps = ["P2FORCE UNIT 2", "BOXES+FRICTION"]
    return chapter(f"calc-ch-{sfx}", "Calculator Program", "TI-84 program", [
        topic(f"calc-{sfx}", f"{name}: the unit's solver program", intro + install([name], True), sub="TI-84 Plus CE program for this unit."),
        topic(f"calc-map-{sfx}", "The menus", map_html(name, maps)),
        topic(f"calc-walk-{sfx}", "Walkthroughs", "".join(W), sub="Real screens from the program."),
    ])
