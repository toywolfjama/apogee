"""My class: AP Physics 1 semester review (Units 1-4 of the class), g = 9.8 m/s².
Run after class1.py, class2.py, class3.py and class5.py: it samples their published question banks."""
import random, re
from math import sqrt
from gen_unit import page, topic, chapter, worked, box, eq, quiz_section, close, shuffle
from class_common import _data_block, fix_anchors
from class_extra import plain, howto, trap, U1, U2, U3, U4

ROOT = "/home/claude/ap-physics-study/courses/ap-physics-1/"
TAGS = {"1": "Unit 1: Kinematics", "2": "Unit 2: Newton's laws", "3": "Unit 3: Energy & momentum", "4": "Unit 4: Circular motion & gravity"}
SRC = {"1": ("class-1", "quiz-c1", "exam-c1"), "2": ("class-2", "quiz-c2", "exam-c2"), "3": ("class-3", "quiz-c3", "exam-c3"), "4": ("class-4", "quiz-c5", "exam-c5")}

close(25 ** 2 / (2 * 0.7 * 9.8), 45.55); close(sqrt(2 * 9.8 * 1.5), 5.42); close(sqrt(2 * 4.9 * 3), 5.42); close(2.5 * 0.5, 1.25)
close(30000 / 2500, 12); close(0.5 * 1500 * 400 - 0.5 * 2500 * 144, 120000); close(6.67e-11 * 7.35e22 / 1.74e6 ** 2, 1.62)
close(sqrt(2 * 9.8 * 5), 9.90); close(98 / 4.9, 20); close(sqrt(98) / 2.45, 4.04); close(1.0 / 0.5, 2.0); close(4 / 19.6, 0.204); close(0.5 * 9.8 + 0.5 * 4 / 0.8, 7.4)

def L(u, ch, t): return f'<a href="{u}.html#{ch}">{t}</a>'

CORE = f'''<p>This page pulls your whole semester of AP Physics 1 together: Kinematics, Newton's Laws, Energy &amp; Momentum, and Circular Motion &amp; Gravity. Start with "Which tool?", skim the big ideas and the equation sheet, work the mixed problems, then take the timed practice test.</p>
{plain("A cumulative physics test isn't harder physics, it's mixed-up physics. The skill that wins points is <b>recognizing which tool a problem needs</b>, and noticing when a problem needs two tools in a row (for example, momentum for a collision and then energy for the swing afterward).")}
<div class="grid2"><div class="mini"><h4>Your units</h4><ul><li>{L("class-1", "overview-c1", "Unit 1: Kinematics")}</li><li>{L("class-2", "overview-c2", "Unit 2: Newton's Laws")}</li><li>{L("class-3", "overview-c3", "Unit 3: Energy &amp; Momentum")}</li><li>{L("class-4", "overview-c5", "Unit 4: Circular Motion &amp; Gravity")}</li></ul></div>
<div class="mini"><h4>A 5-day plan</h4><ol class="steps"><li>Day 1: Units 1 and 2 big ideas + their Concept Checks.</li><li>Day 2: Unit 3 big ideas, packet problems, ranking tasks.</li><li>Day 3: Unit 4, same routine.</li><li>Day 4: The mixed problems and mixed practice below.</li><li>Day 5: Timed practice test, then redo every miss on its unit page.</li></ol></div></div>'''

WHICH = topic("which-pr", "Which tool do I use?", f'''
<div class="tblwrap"><table><tr><th>If the problem gives or asks for…</th><th>Use</th><th>Key equation</th></tr>
<tr><td>time, distance, speed, constant acceleration</td><td>Kinematics</td><td>v = v₀ + at, Δx = v₀t + ½at², v² = v₀² + 2aΔx</td></tr>
<tr><td>forces and acceleration (pushes, friction, ramps, elevators, tension)</td><td>Newton's 2nd law + FBD</td><td>ΣF = ma, f = μN</td></tr>
<tr><td>heights and speeds with no time (ramps, coasters, drops, springs)</td><td>Conservation of energy</td><td>K₁ + U₁ = K₂ + U₂ (+ losses)</td></tr>
<tr><td>a force acting over a distance</td><td>Work</td><td>W = Fd cos θ = ΔK</td></tr>
<tr><td>how fast work is done</td><td>Power</td><td>P = W/t</td></tr>
<tr><td>collisions, explosions, objects pushing apart</td><td>Conservation of momentum</td><td>Σp before = Σp after</td></tr>
<tr><td>a force acting for a time, or an F–t graph</td><td>Impulse</td><td>J = FΔt = Δp</td></tr>
<tr><td>anything moving in a circle</td><td>Centripetal force</td><td>ΣF<sub>center</sub> = mv²/r, v = 2πr/T</td></tr>
<tr><td>two masses attracting, orbits, g on a planet or at a height</td><td>Universal gravitation</td><td>F = Gm₁m₂/r², g = GM/r², v = √(GM/r)</td></tr></table></div>
{box("tip", "Two-step problems", "Collision then swing or slide: momentum for the collision, energy for the rest. Loop-the-loop: circular motion at the top (v² = gr for the minimum), energy to get there. Sliding to a stop: Newton for a, then kinematics for distance (or energy in one step).")}
''', sub="Spot the type, then use its tool.")

BIG = topic("big-pr", "Big ideas from every unit", f'''
{plain("Slope tells you a rate, area tells you a total. Acceleration is how fast velocity changes, not how fast you're going. In free fall, everything accelerates at 9.8 m/s² down, even at the top.", "Unit 1: Kinematics")}
{plain("Forces change motion; they don't keep it going. a = F<sub>net</sub>/m. Third-law pairs act on different objects. The normal force is whatever it needs to be (not always mg). Scales read the normal force.", "Unit 2: Newton's laws")}
{plain("Energy changes form but the total stays the same; friction turns it into heat. Work needs force along the motion. Momentum is conserved in every collision; kinetic energy only in elastic ones. Longer contact time means smaller force.", "Unit 3: Energy & momentum")}
{plain("Turning at constant speed is acceleration toward the center. 'Centripetal force' is a job some real force does. Gravity weakens with the square of distance. Orbiting astronauts are falling, not gravity-free.", "Unit 4: Circular motion & gravity")}
''', sub="Every unit in four boxes.")

SHEET = topic("sheet-pr", "Equation sheet (g = 9.8 m/s²)", '''
<div class="tblwrap"><table><tr><th>Unit</th><th>Equations</th></tr>
<tr><td>Kinematics</td><td>v = v₀ + at · Δx = v₀t + ½at² · v² = v₀² + 2aΔx · Δx = ½(v₀ + v)t · free fall a = −9.8 m/s²</td></tr>
<tr><td>Newton's laws</td><td>ΣF = ma · W = mg · f<sub>s</sub> ≤ μ<sub>s</sub>N · f<sub>k</sub> = μ<sub>k</sub>N · ramp: mg sin θ along, mg cos θ into</td></tr>
<tr><td>Energy</td><td>K = ½mv² · U<sub>g</sub> = mgh · U<sub>s</sub> = ½kx² · W = Fd cos θ · W<sub>net</sub> = ΔK · P = W/t = Fv</td></tr>
<tr><td>Momentum</td><td>p = mv · J = FΔt = Δp · m₁v₁ + m₂v₂ = m₁v₁′ + m₂v₂′ · stick: (m₁ + m₂)v</td></tr>
<tr><td>Circular</td><td>a<sub>c</sub> = v²/r · F<sub>c</sub> = mv²/r · v = 2πr/T · top of loop v<sub>min</sub> = √(gr)</td></tr>
<tr><td>Gravity</td><td>F = Gm₁m₂/r² · g = GM/r² · orbit v = √(GM/r) · G = 6.67 × 10⁻¹¹ N·m²/kg²</td></tr></table></div>''', sub="Everything on one screen.")

MIXED = topic("mixed-pr", "Mixed problems, step by step", f'''
{howto("attack a mixed problem", ["Draw it. Label everything you know.", "Split it into stages where the physics changes (before / during / after a collision, on the ramp / on the floor).", "Pick a tool for each stage using the table above.", "The answer from one stage is the starting value for the next."])}
{worked("A 1200 kg car brakes hard from 25 m/s on a road with μ<sub>k</sub> = 0.70. How far does it skid? (Newton + kinematics)", "Friction is the net force: μmg = ma → a = 0.70(9.8) = 6.86 m/s². v² = v₀² − 2aΔx → Δx = 625/(2 × 6.86) = <b>45.6 m</b>. The mass cancels, so a truck skids just as far.")}
{worked("A block slides 3.0 m down a frictionless 30° ramp from rest. How fast is it at the bottom? (two ways)", "Energy: h = 3.0 sin 30° = 1.5 m, v = √(2gh) = <b>5.42 m/s</b>. Newton: a = g sin 30° = 4.9 m/s², v² = 2(4.9)(3.0) → same 5.42 m/s. Energy was faster.")}
{worked("From what height must a cart start (from rest, no friction) to just make it around a loop of radius 0.50 m? (circular + energy)", "Top of the loop at minimum speed: mg = mv²/r → v² = gr. Energy: mgh = mg(2r) + ½m(gr) → h = 2.5r = <b>1.25 m</b>.")}
{worked("A 1500 kg car at 20 m/s rear-ends a 1000 kg car at rest. They lock together. Find the speed after and the kinetic energy lost. (momentum + energy)", "1500(20) = 2500v → <b>v = 12 m/s</b>. K before ½(1500)(400) = 300 kJ; after ½(2500)(144) = 180 kJ. Lost: <b>120 kJ</b>.")}
{worked("The Moon has M = 7.35 × 10²² kg and R = 1.74 × 10⁶ m. Find g on its surface and a 60 kg student's weight there. (gravity)", "g = GM/R² = <b>1.62 m/s²</b>. W = 60(1.62) = <b>97 N</b>, about 1/6 of the 588 N on Earth. Mass is still 60 kg.")}
{trap("Using energy conservation across a sticky collision. Kinetic energy is lost in the collision itself. Use momentum for the collision, then energy afterward.")}
''', sub="Problems that need two tools in a row.")

# ----- question banks: sample each unit's own practice, concept and test questions -----
rnd = random.Random(2026)
def sample(items, k, unit, keep_k=False):
    out = []
    for it in rnd.sample(items, min(k, len(items))):
        d = dict(it); d["t"] = unit
        if not keep_k: d.pop("k", None)
        out.append(d)
    return out

PQ, CONCEPT, EXQ = [], [], []
for u, X in zip("1234", (U1, U2, U3, U4)):
    page_id, quiz_id, exam_id = SRC[u]
    PQ += sample(_data_block(page_id, quiz_id), 9, u)
    PQ += sample(X["rank"], 2, u)
    CONCEPT += sample(X["concept"], 3, u)
    EXQ += sample(_data_block(page_id, exam_id)["mcq"], 6, u, keep_k=True)
rnd.shuffle(PQ); rnd.shuffle(CONCEPT); rnd.shuffle(EXQ)
shuffle(PQ, 91); shuffle(CONCEPT, 92); shuffle(EXQ, 93)

FRQS = [
 {"q": "A 2.0 kg block starts from rest at the top of a frictionless ramp 5.0 m high. At the bottom it slides onto a rough, level floor with μ<sub>k</sub> = 0.25.", "parts": [
  {"p": "(a) Find the block's speed at the bottom of the ramp.", "rubric": [["mgh = ½mv²", 1], ["v = √(2 × 9.8 × 5.0) = 9.9 m/s", 1]], "answer": "v = √(2gh) = 9.90 m/s."},
  {"p": "(b) Draw the FBD on the floor and find the block's acceleration there.", "rubric": [["FBD: mg down, N up, friction backward", 1], ["a = μg = 2.45 m/s² (slowing)", 1]], "answer": "N = mg; f = μmg = ma → a = 0.25(9.8) = 2.45 m/s² opposite the motion."},
  {"p": "(c) How far does it slide on the floor? Use energy.", "rubric": [["mgh = μmgd", 1], ["d = h/μ = 20 m", 1]], "answer": "All 98 J of energy goes to friction: 98 = 0.25(2.0)(9.8)d → d = 20 m."},
  {"p": "(d) How long does it take to stop on the floor?", "rubric": [["t = v/a = 9.90/2.45 ≈ 4.0 s", 1]], "answer": "0 = 9.90 − 2.45t → t ≈ 4.04 s."},
 ]},
 {"q": "A 0.050 kg dart moving at 20 m/s sticks into a 0.45 kg block hanging at rest from a 0.80 m string.", "parts": [
  {"p": "(a) Find the speed of the block and dart right after the hit.", "rubric": [["Momentum: 0.050(20) = 0.50v", 1], ["v = 2.0 m/s", 1]], "answer": "1.0 = 0.50v → v = 2.0 m/s."},
  {"p": "(b) How high does the block swing?", "rubric": [["½mv² = mgh", 1], ["h = v²/2g ≈ 0.20 m", 1]], "answer": "h = 4/19.6 = 0.20 m."},
  {"p": "(c) How much kinetic energy was lost in the collision? Where did it go?", "rubric": [["10 J before, 1.0 J after", 1], ["9.0 J lost to heat, sound and deformation", 1]], "answer": "½(0.050)(400) = 10 J; ½(0.50)(4) = 1 J; 9 J lost to heat, sound and the dart digging in."},
  {"p": "(d) Find the string tension right after the hit, at the bottom of the swing.", "rubric": [["T − mg = mv²/r", 1], ["T = 4.9 + 2.5 = 7.4 N", 1]], "answer": "T = 0.50(9.8) + 0.50(4)/0.80 = 7.4 N."},
 ]},
]
EX = {"title": "AP Physics 1 Semester Review: Practice Test", "mcqMinutes": 45, "frqMinutes": 25, "tags": TAGS, "mcq": EXQ, "frq": FRQS}

CH = [
 chapter("overview-pr", "Overview", "Overview", [topic("core-pr", "Semester review: start here", CORE)]),
 chapter("which-ch-pr", "Which Tool?", "Which tool", [WHICH]),
 chapter("big-ch-pr", "Big Ideas", "Big ideas", [BIG]),
 chapter("sheet-ch-pr", "Equation Sheet", "Equations", [SHEET]),
 chapter("mixed-ch-pr", "Mixed Problems", "Mixed", [MIXED]),
 chapter("concept-pr", "Concept Check", "Concepts", [quiz_section("concept-quiz-pr", "Concept check", f"{len(CONCEPT)} 'do you get why?' questions from all four units.", "quiz-concept-pr", TAGS)]),
 chapter("practice-pr", "Mixed Practice", "Practice", [quiz_section("practice-quiz-pr", "Mixed practice", f"{len(PQ)} questions from all four units, shuffled together, including ranking tasks. g = 9.8 m/s².", "quiz-pr", TAGS)]),
 chapter("exam-ch-pr", "Practice Test", "Practice Test", [f'<section class="topic" id="exam-box-pr"><h2>Semester practice test</h2><p class="sub">{len(EXQ)} multiple-choice questions (45 minutes) and {len(FRQS)} free-response questions (25 minutes), from all four units. No feedback until you submit. Grade the free response with the rubric.</p><div class="exam" data-src="exam-pr"></div></section>']),
]
DATA = {"quiz-concept-pr": CONCEPT, "quiz-pr": PQ, "exam-pr": EX}
HTML = page("class-review", "AP Physics 1 (My class): Semester Review", "AP Physics 1 · My class · Semester review", 'Semester<br><span class="hl">Review</span>',
  f"Kinematics, Newton's laws, energy and momentum, and circular motion and gravity in one place: a which-tool guide, big ideas, an equation sheet, mixed problems worked step by step, {len(CONCEPT)} concept checks, {len(PQ)} mixed practice questions and a timed practice test.",
  "AP Physics 1 semester review in your class's order: which tool to use, equations, mixed problems and a cumulative practice test.", CH, DATA,
  footer="Margin · AP Physics 1 · My class · g = 9.8 m/s²", extra_js=("cs-sims.js",))
HTML = re.sub(r'<table class="tbl">(.*?)</table>', r'<div class="tblwrap"><table>\1</table></div>', HTML, flags=re.S)
if __name__ == "__main__":
    open(ROOT + "class-review.html", "w").write(HTML)
    print("physics review written:", len(CONCEPT), len(PQ), len(EXQ), len(FRQS))
