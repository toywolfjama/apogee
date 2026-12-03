"""My class, Unit 2: Newton's Laws (g = 9.8 m/s²)."""
import math
from gen_unit import *
from class_extra import extras, U2
from class_common import S, class_page, ext_link, CLASS_G_NOTE, APChapters
g = 9.8
sin, cos, rad = math.sin, math.cos, math.radians
close(50 * cos(rad(30)), 43.3); close(50 * sin(rad(30)), 25); close(math.degrees(math.atan2(4, 3)), 53.1); close(20 * cos(rad(40)), 15.3); close(20 * sin(rad(40)), 12.9)
close(70 * g, 686); close(70 * 1.6, 112); close(100 / 80, 1.25); close(100 / 400, 0.25)
close(10 * g / (2 * sin(rad(30))), 98); close(10 * g / (2 * sin(rad(60))), 56.6)
close(5 * g * sin(rad(25)), 20.7); close(5 * g * cos(rad(25)), 44.4)
close(60 * (g + 2), 708); close(60 * (g - 2), 468)
close(4.1 / (0.6 * g), 0.697); close(3.2 / (0.6 * g), 0.544); close(0.3 * 20 * g, 58.8); close((80 - 58.8) / 20, 1.06)
close(g * 0.5, 4.9); close(10 * g * cos(rad(30)), 84.9); close(2 * g / 6, 3.27); close(4 * 2 * g / 6, 13.07)

AP = APChapters()
CORE = f'''<p>Unit 1 described motion. This unit explains it. A <b>force</b> is a push or pull from an interaction between two objects, and the <b>net force</b> (all the forces added as vectors) decides how an object's velocity changes.</p>
{eq("ΣF = ma")}
{sim(S({"type": "fbd", "m": 10, "forces": [{"l": "F app", "F": 50, "dir": 0}, {"l": "f", "F": 20, "dir": 180}, {"l": "Fn", "F": 98, "dir": 90}, {"l": "mg", "F": 98, "dir": 270}], "obj": "box", "ask": ["a"]}), "Forces add as vectors; what's left over accelerates the box")}
<div class="grid2"><div class="mini"><h4>What's in this unit</h4><p>Right triangles and components, Newton's three laws, inertia, mass vs. weight, net force and free-body diagrams, static equilibrium, elevators, friction (μ<sub>s</sub> and μ<sub>k</sub>), inclines, multi-object systems, third-law pairs in space, gravity at Earth's center, and ranking tasks.</p></div>
<div class="mini"><h4>Your labs</h4><p>PhET Forces and Motion: Basics, the Free Body Diagram Station Lab and the Shoe Lab are explained in the Labs chapter, with sample data worked out.</p></div></div>
{box("plain", "g in this unit", CLASS_G_NOTE)}'''

TRIG = topic("trig-c2", "Right triangles, trig and vector components", f'''
<p>Forces often point at an angle. Split each one into an x-part and a y-part, work with the parts, then recombine if you need to.</p>
{eq("SOH CAH TOA: sinθ = opp/hyp, cosθ = adj/hyp, tanθ = opp/adj")}
<p>For a vector of size F at angle θ above the horizontal:</p>
{eq("F<sub>x</sub> = F cosθ &nbsp;&nbsp;&nbsp; F<sub>y</sub> = F sinθ")}
{sim({"type": "vector", "mag": 10, "ang": 37}, "Any vector splits into a horizontal and a vertical part")}
{worked("A 50 N force points 30° above the horizontal. Find its components.", "F<sub>x</sub> = 50 cos30° = <b>43.3 N</b>. F<sub>y</sub> = 50 sin30° = <b>25.0 N</b>.")}
{worked("Add 3.0 N east and 4.0 N north.", "They're perpendicular, so use Pythagoras: √(3² + 4²) = <b>5.0 N</b>. Direction: tan⁻¹(4/3) = <b>53°</b> north of east.")}
{worked("You pull a sled with a 20 N rope at 40° above the ground. How much of the pull moves the sled forward, and how much lifts it?", "Forward: 20 cos40° = <b>15.3 N</b>. Up: 20 sin40° = <b>12.9 N</b>, which also makes the normal force (and so friction) smaller.")}
{box("tip", "Which one gets cos?", "The component next to the angle (adjacent) gets cos. If the angle is measured from the vertical, the vertical part gets cos instead.")}
''', pill=("e", "UNIT 2"), sub="SOH CAH TOA and splitting forces into x and y.")

MASS = topic("mass-c2", "Inertia, mass and weight", f'''
<p><b>Inertia</b> is an object's resistance to a change in its motion. <b>Mass</b> (kg) measures inertia and is the same everywhere. <b>Weight</b> (N) is the gravitational force on the object, W = mg, and depends on where you are.</p>
<table class="tbl"><tr><th></th><th>Mass</th><th>Weight</th></tr><tr><td>Measures</td><td>amount of matter / inertia</td><td>gravity's pull</td></tr><tr><td>Unit</td><td>kg</td><td>N</td></tr><tr><td>70 kg person on Earth</td><td>70 kg</td><td>686 N</td></tr><tr><td>Same person on the Moon (g = 1.6 m/s²)</td><td>70 kg</td><td>112 N</td></tr><tr><td>Same person in deep space</td><td>70 kg</td><td>≈ 0</td></tr></table>
{box("tip", "Why it matters in space", "An astronaut is weightless but not massless. Shoving a heavy satellite is still hard, because its inertia (mass) is the same as on Earth.")}
<h4>Gravity at Earth's center</h4>
<p>If you could stand at Earth's center, the planet's mass would surround you equally in every direction, so all those pulls cancel: your <b>weight would be zero</b>. Your <b>mass would still be 70 kg</b>. Gravity gets weaker as you go down a tunnel (less mass below you pulls you in) and weaker as you go up away from the surface (you're farther away). It's strongest at the surface.</p>
''', pill=("e", "UNIT 2"), sub="Mass doesn't change; weight does.")

PAIRS = topic("pairs-c2", "Newton's third law pairs (including in space)", f'''
<p>When A pushes on B, B pushes back on A with a force that is <b>equal in size and opposite in direction</b>. The two forces act on <b>different objects</b>, so they never cancel each other out.</p>
<ul><li>The pair always has the same type: a contact push answers a contact push, gravity answers gravity.</li><li>"Earth pulls the ball down" pairs with "the ball pulls Earth up", not with the normal force.</li></ul>
{worked("An 80 kg astronaut floating in space pushes a 400 kg satellite with 100 N. What happens to each?", "Both feel 100 N, in opposite directions. The astronaut: a = 100/80 = <b>1.25 m/s²</b> backward. The satellite: a = 100/400 = <b>0.25 m/s²</b> forward. Same force, but the less massive astronaut accelerates more.")}
<h4>Turning a bolt in space</h4>
<p>On Earth you stand on the floor and friction holds you still while you turn a wrench. In space, when the wrench twists the bolt clockwise, the bolt twists the wrench (and you) counterclockwise. With nothing to brace against, <b>you spin the opposite way</b> instead of the bolt turning. That's why space tools are designed to cancel the reaction, and astronauts use foot restraints.</p>
''', pill=("e", "UNIT 2"), sub="Equal and opposite, on different objects.")

EQUIL = topic("equil-c2", "Static equilibrium", f'''
<p>An object at rest (or moving at constant velocity) has zero acceleration, so the net force is zero in every direction:</p>
{eq("ΣF<sub>x</sub> = 0 &nbsp;&nbsp;&nbsp; ΣF<sub>y</sub> = 0")}
{worked("A 10 kg sign hangs from two ropes, each at 30° above the horizontal. Find the tension in each rope.", "By symmetry the horizontal parts cancel. Vertically: 2T sin30° = mg → 2T(0.50) = 98 → T = <b>98 N</b> in each rope.")}
{worked("Same sign, but the ropes are at 60° above the horizontal. Now what?", "2T sin60° = 98 → T = <b>56.6 N</b>. Steeper ropes need less tension; nearly flat ropes need a huge tension.")}
{worked("A 5.0 kg box sits still on a 25° ramp. Find the friction and normal forces.", "Along the ramp: f<sub>s</sub> = mg sin25° = 49(0.423) = <b>20.7 N</b> up the ramp. Perpendicular: F<sub>n</sub> = mg cos25° = <b>44.4 N</b>.")}
{box("warn", "Equilibrium ≠ no forces", "A book at rest has two forces on it (weight and normal). They balance, so the net force is zero. A car cruising at constant speed has forces too; they just add up to zero.")}
''', pill=("e", "UNIT 2"), sub="Net force zero in x and in y.")

ELEV = topic("elev-c2", "Elevators and apparent weight", f'''
<p>A bathroom scale reads the <b>normal force</b> it pushes up with, your <b>apparent weight</b>. In an accelerating elevator, Newton's second law (up positive):</p>
{eq("F<sub>n</sub> − mg = ma &nbsp;→&nbsp; F<sub>n</sub> = m(g + a)")}
{sim(S({"type": "elevator", "m": 60, "a": 2, "ask": ["N"]}), "60 kg person, elevator accelerating upward at 2 m/s²")}
<table class="tbl"><tr><th>Elevator is…</th><th>Acceleration</th><th>Scale reads</th></tr>
<tr><td>at rest or moving at constant speed (up or down)</td><td>0</td><td>mg (normal)</td></tr>
<tr><td>moving up and speeding up</td><td>up</td><td>more than mg</td></tr>
<tr><td>moving down and slowing down</td><td>up</td><td>more than mg</td></tr>
<tr><td>moving up and slowing down</td><td>down</td><td>less than mg</td></tr>
<tr><td>moving down and speeding up</td><td>down</td><td>less than mg</td></tr>
<tr><td>falling freely (cable cut)</td><td>−g</td><td>0</td></tr></table>
{worked("A 60 kg person rides an elevator. Find the scale reading when it accelerates up at 2.0 m/s², when it accelerates down at 2.0 m/s², and when it moves at constant speed.", "Up: F<sub>n</sub> = 60(9.8 + 2.0) = <b>708 N</b>. Down: 60(9.8 − 2.0) = <b>468 N</b>. Constant speed: 60(9.8) = <b>588 N</b>.")}
{box("tip", "Direction of a, not of v", "Only the acceleration matters. Moving down while slowing down means a points up, so you feel heavier, like at the bottom of an elevator ride.")}
''', pill=("e", "UNIT 2"), sub="Why you feel heavier or lighter.")

RANK = topic("rank-c2", "Ranking tasks", f'''
<p>Ranking tasks give several cases and ask you to order a quantity. Write the Newton's-law equation for one case, then apply it to each. Ties are common, so look for them.</p>
{worked("Rank the normal force on the same 10 kg box: (A) sitting on the floor, (B) on the floor with you pushing down on it with 20 N, (C) on the floor with you pulling up with 20 N, (D) on the floor of an elevator accelerating up at 2 m/s².", "A: 98 N. B: 98 + 20 = 118 N. C: 98 − 20 = 78 N. D: 10(9.8 + 2) = 118 N. Ranking: <b>B = D &gt; A &gt; C</b>.")}
{worked("Rank the acceleration: (A) 2 kg with a 10 N net force, (B) 4 kg with 10 N, (C) 4 kg with 20 N, (D) 1 kg with 4 N.", "a = F/m: A = 5, B = 2.5, C = 5, D = 4 m/s². Ranking: <b>A = C &gt; D &gt; B</b>.")}
{worked("The same box sits on ramps of 10°, 30° and 50°. Rank the normal force.", "F<sub>n</sub> = mg cosθ, and cos gets smaller as θ grows: <b>10° &gt; 30° &gt; 50°</b>.")}
''', sub="Order the cases with one equation.")

LABS = topic("labs-c2", "Your Unit 2 labs, explained", f'''
<h4>PhET Forces and Motion: Basics</h4>
<p>In the {ext_link("https://phet.colorado.edu/en/simulations/forces-and-motion-basics", "PhET simulation")}, you push a crate with and without friction. Things it shows: balanced forces (net force 0) means the speed doesn't change, not that the crate stops; a bigger net force gives a bigger acceleration; a heavier crate accelerates less for the same push; static friction matches your push until it maxes out, then the crate breaks free and kinetic friction (a bit smaller) takes over.</p>
<h4>Free Body Diagram Station Lab</h4>
<p>At each station you drew an FBD. Every time: dot for the object, one arrow per force, labels (F<sub>g</sub> or mg, F<sub>n</sub>, T, f, F<sub>app</sub>), lengths that show which forces balance. If the object isn't accelerating, the arrows must cancel.</p>
<h4>Shoe Lab (friction)</h4>
<p>You pulled a shoe with a spring scale. The force needed to <b>start</b> it moving gives the maximum static friction; the force to keep it moving at <b>constant speed</b> gives kinetic friction. On a level table the normal force equals the shoe's weight.</p>
{eq("μ = f / F<sub>n</sub>")}
<table class="tbl"><tr><th>Shoe mass</th><th>F<sub>n</sub> = mg</th><th>Force to start</th><th>Force to keep sliding</th></tr><tr><td>0.60 kg</td><td>5.88 N</td><td>4.1 N</td><td>3.2 N</td></tr></table>
{worked("Find μ<sub>s</sub> and μ<sub>k</sub> from the sample data.", "μ<sub>s</sub> = 4.1/5.88 = <b>0.70</b>. μ<sub>k</sub> = 3.2/5.88 = <b>0.54</b>. μ<sub>s</sub> &gt; μ<sub>k</sub>: it's harder to start sliding than to keep sliding.")}
{worked("A 20 kg box (μ<sub>k</sub> = 0.30) is pushed across the floor with 80 N. Find its acceleration.", "f<sub>k</sub> = μ<sub>k</sub>mg = 0.30(196) = 58.8 N. a = (80 − 58.8)/20 = <b>1.06 m/s²</b>.")}
{box("tip", "\"That Mu You Do\"", "μ has no units and doesn't depend on the contact area or the speed; it depends on the two surfaces. Adding weight to the shoe raises the friction force, but μ stays the same.")}
''', sub="What each lab measured and how to analyze it.")

REVIEW = topic("review-c2", "Review sheet", f'''
<table class="tbl"><tr><th>Idea</th><th>Equation</th></tr>
<tr><td>Newton's second law</td><td>ΣF = ma</td></tr><tr><td>Weight</td><td>W = F<sub>g</sub> = mg</td></tr><tr><td>Friction</td><td>f<sub>s</sub> ≤ μ<sub>s</sub>F<sub>n</sub>, f<sub>k</sub> = μ<sub>k</sub>F<sub>n</sub></td></tr>
<tr><td>Incline</td><td>along: mg sinθ, perpendicular: F<sub>n</sub> = mg cosθ</td></tr><tr><td>Components</td><td>F<sub>x</sub> = F cosθ, F<sub>y</sub> = F sinθ</td></tr><tr><td>Elevator</td><td>F<sub>n</sub> = m(g + a)</td></tr><tr><td>Equilibrium</td><td>ΣF<sub>x</sub> = 0, ΣF<sub>y</sub> = 0</td></tr></table>
<ul><li><b>First law</b>: no net force → constant velocity (including rest).</li><li><b>Second law</b>: net force → acceleration in the same direction.</li><li><b>Third law</b>: equal and opposite forces on different objects.</li></ul>
<h4>Common mistakes</h4>
<ul><li>Drawing a "force of motion" in the direction something moves.</li><li>Pairing weight with the normal force as a third-law pair.</li><li>Using F<sub>n</sub> = mg on a ramp, in an elevator or when someone pushes down or pulls up.</li><li>Using μ<sub>s</sub> once the object is sliding.</li><li>Thinking mass changes in space.</li></ul>
''', sub="Everything for the test on one screen.")

PQ = [
 {"t": "n", "q": "An object's inertia depends on its…", "o": ["mass", "speed", "weight only on Earth", "net force"], "a": 0, "x": "Inertia is measured by mass."},
 {"t": "n", "q": "A 50 kg astronaut stands on the Moon (g = 1.6 m/s²). What are her mass and weight?", "o": ["50 kg; 80 N", "8.2 kg; 80 N", "50 kg; 490 N", "80 kg; 50 N"], "a": 0, "x": "Mass doesn't change. Weight = 50 × 1.6 = 80 N."},
 {"t": "n", "q": "If you could stand at the very center of Earth, your weight would be…", "o": ["zero", "the same as at the surface", "twice as large", "infinite"], "a": 0, "x": "Earth's mass pulls equally in every direction and the pulls cancel."},
 {"t": "n", "q": "An astronaut pushes off a space station with 50 N. The force on the astronaut is…", "o": ["50 N in the opposite direction", "0, since there's no gravity", "less than 50 N, because the station is heavier", "more than 50 N"], "a": 0, "x": "Third law: equal and opposite."},
 {"t": "n", "q": "\"Earth pulls down on a ball.\" What is the third-law partner of this force?", "o": ["The ball pulls up on Earth", "The ground pushes up on the ball", "Air pushes on the ball", "The ball pushes down on the ground"], "a": 0, "x": "Same interaction, opposite objects: gravity on the ball ↔ gravity on Earth."},
 {"t": "n", "q": "The net force on a moving object is zero. The object…", "o": ["keeps moving at constant velocity", "slows down to a stop", "speeds up", "must be at rest"], "a": 0, "x": "First law."},
 {"t": "f", "q": "A 5.0 kg box is pushed with 20 N while friction is 5.0 N. What is its acceleration?", "o": ["3.0 m/s²", "4.0 m/s²", "5.0 m/s²", "15 m/s²"], "a": 0, "x": "ΣF = 20 − 5 = 15 N. a = 15/5 = 3.0 m/s²."},
 {"t": "n", "q": "What net force gives a 1200 kg car an acceleration of 2.5 m/s²?", "o": ["3000 N", "480 N", "1200 N", "30,000 N"], "a": 0, "x": "F = ma = 1200 × 2.5."},
 {"t": "f", "q": "What is the horizontal component of a 40 N force at 60° above the horizontal?", "o": ["20 N", "34.6 N", "40 N", "23 N"], "a": 0, "x": "40 cos60° = 20 N."},
 {"t": "f", "q": "Forces of 6 N east and 8 N north act on an object. What is the size of the net force?", "o": ["10 N", "14 N", "2 N", "48 N"], "a": 0, "x": "√(36 + 64) = 10 N.", "sim": {"type": "vector", "A": [6, 0], "B": [8, 90], "scale": 14}},
 {"t": "f", "q": "A 10 kg box slides across a floor with 29.4 N of friction. What is μ<sub>k</sub>?", "o": ["0.30", "2.94", "0.10", "3.3"], "a": 0, "x": "μ<sub>k</sub> = f/F<sub>n</sub> = 29.4/98 = 0.30."},
 {"t": "f", "q": "In the Shoe Lab, which is usually larger?", "o": ["The force to start the shoe sliding", "The force to keep it sliding", "They're always equal", "It depends on the area of the sole"], "a": 0, "x": "μ<sub>s</sub> &gt; μ<sub>k</sub>."},
 {"t": "f", "q": "An 8.0 kg block slides down a frictionless 30° ramp. What is its acceleration?", "o": ["4.9 m/s²", "8.5 m/s²", "9.8 m/s²", "2.5 m/s²"], "a": 0, "x": "a = g sin30° = 4.9 m/s².", "sim": S({"type": "incline", "m": 8, "ang": 30, "mus": 0, "muk": 0, "ask": ["a"]})},
 {"t": "f", "q": "What is the normal force on that 8.0 kg block on the 30° ramp?", "o": ["67.9 N", "78.4 N", "39.2 N", "8.0 N"], "a": 0, "x": "F<sub>n</sub> = mg cos30° = 78.4(0.866) = 67.9 N."},
 {"t": "e", "q": "A 20 kg sign hangs from two ropes, each 30° above the horizontal. What is the tension in each?", "o": ["196 N", "98 N", "113 N", "392 N"], "a": 0, "x": "2T sin30° = 196 → T = 196 N."},
 {"t": "e", "q": "A 70 kg person stands on a scale in an elevator accelerating upward at 1.5 m/s². What does it read?", "o": ["791 N", "686 N", "581 N", "105 N"], "a": 0, "x": "F<sub>n</sub> = 70(9.8 + 1.5) = 791 N.", "sim": S({"type": "elevator", "m": 70, "a": 1.5, "ask": ["N"]})},
 {"t": "e", "q": "An elevator moves down at a constant speed. A 70 kg person's scale reads…", "o": ["686 N", "more than 686 N", "less than 686 N", "0"], "a": 0, "x": "Constant velocity: a = 0, so F<sub>n</sub> = mg."},
 {"t": "e", "q": "An elevator is moving up but slowing down. The scale reads…", "o": ["less than your weight", "more than your weight", "exactly your weight", "zero"], "a": 0, "x": "Slowing while moving up means a points down."},
 {"t": "e", "q": "The same box rests on the floor while (A) nothing else touches it, (B) you push down on it, (C) you pull up on it. Rank the normal force.", "o": ["B &gt; A &gt; C", "A = B = C", "C &gt; A &gt; B", "A &gt; B &gt; C"], "a": 0, "x": "Pushing down adds to the floor's job; pulling up takes some of it away."},
 {"t": "f", "q": "A 4.0 kg block on a frictionless table is tied over a pulley to a hanging 2.0 kg mass. What is the acceleration?", "o": ["3.3 m/s²", "4.9 m/s²", "9.8 m/s²", "2.0 m/s²"], "a": 0, "x": "The hanging weight (19.6 N) accelerates both: a = 19.6/6.0 = 3.3 m/s².", "sim": S({"type": "pulley", "m1": 4, "m2": 2, "mode": "table", "ask": ["a"]})},
 {"t": "f", "q": "A book sits at rest on a table. Which free-body diagram is right?", "o": ["Weight down, normal force up, equal sizes", "Weight down only", "Weight down, normal up and a smaller \"force of rest\"", "Normal force down, weight up"], "a": 0, "x": "Two forces, balanced."},
]
close(70 * (g + 1.5), 791); close(8 * g * cos(rad(30)), 67.9); close(2 * g / 6, 3.27)

EX = {"title": "Unit 2 Practice Test: Newton's Laws", "mcqMinutes": 24, "frqMinutes": 15, "tags": {"n": "Newton's laws", "f": "Forces & friction", "e": "Equilibrium & elevators"},
 "mcq": [
  {"t": "n", "k": "concept", "q": "A hockey puck slides on frictionless ice. To keep it moving at constant speed you need…", "o": ["no force at all", "a constant forward force", "an increasing force", "a force equal to its weight"], "a": 0, "x": "First law."},
  {"t": "n", "k": "calc", "q": "A 1000 kg car has a 4000 N forward force and 1000 N of friction. What is its acceleration?", "o": ["3.0 m/s²", "4.0 m/s²", "5.0 m/s²", "1.0 m/s²"], "a": 0, "x": "(4000 − 1000)/1000 = 3.0 m/s²."},
  {"t": "f", "k": "concept", "q": "You push a 12 kg crate with 30 N and it doesn't move. The friction on it is…", "o": ["30 N", "0", "117.6 N", "more than 30 N"], "a": 0, "x": "Static friction matches the push up to its maximum."},
  {"t": "f", "k": "calc", "q": "A sled is pulled with 100 N at 37° above the horizontal. What is the horizontal part of the pull?", "o": ["80 N", "60 N", "100 N", "75 N"], "a": 0, "x": "100 cos37° ≈ 80 N."},
  {"t": "f", "k": "calc", "q": "A 15 kg box (μ<sub>k</sub> = 0.40) is pushed across the floor at constant velocity. How hard is it pushed?", "o": ["58.8 N", "147 N", "6.0 N", "0 N"], "a": 0, "x": "Constant velocity: push = f<sub>k</sub> = 0.40(147) = 58.8 N."},
  {"t": "e", "k": "calc", "q": "A 60 kg person is in an elevator accelerating downward at 3.0 m/s². What is the normal force?", "o": ["408 N", "588 N", "768 N", "180 N"], "a": 0, "x": "60(9.8 − 3.0) = 408 N."},
  {"t": "e", "k": "calc", "q": "A 12 kg sign hangs from two cables, each 45° above the horizontal. Tension in each?", "o": ["83 N", "59 N", "118 N", "166 N"], "a": 0, "x": "2T sin45° = 117.6 → T = 83 N."},
  {"t": "n", "k": "concept", "q": "A truck and a small car collide. Which feels the larger force?", "o": ["Neither: the forces are equal", "The truck", "The car", "Whichever was faster"], "a": 0, "x": "Third law."},
  {"t": "f", "k": "calc", "q": "A 20 kg box slides down a frictionless 20° ramp. What is its acceleration?", "o": ["3.4 m/s²", "9.2 m/s²", "9.8 m/s²", "6.7 m/s²"], "a": 0, "x": "g sin20° = 3.35 m/s²."},
  {"t": "f", "k": "calc", "q": "A 5.0 kg hanging mass pulls a 15 kg block across a frictionless table. What is the acceleration?", "o": ["2.45 m/s²", "3.27 m/s²", "9.8 m/s²", "4.9 m/s²"], "a": 0, "x": "a = 49/(5 + 15) = 2.45 m/s²."},
  {"t": "n", "k": "concept", "q": "An astronaut tries to tighten a bolt in space without bracing herself. What happens?", "o": ["She turns the opposite way", "The bolt turns normally", "Nothing moves", "She drifts toward the bolt"], "a": 0, "x": "The bolt twists back on her (third law), and nothing holds her still."},
  {"t": "n", "k": "calc", "q": "A 30 kg probe lands on a planet where g = 3.7 m/s². What are its mass and weight there?", "o": ["30 kg; 111 N", "30 kg; 294 N", "8.1 kg; 30 N", "111 kg; 30 N"], "a": 0, "x": "Mass stays 30 kg; weight = 30 × 3.7."},
 ],
 "frq": [
  {"q": "A 5.0 kg block sits on a ramp at 30°. Between the block and the ramp, μ<sub>s</sub> = 0.60 and μ<sub>k</sub> = 0.40.",
   "parts": [
    {"p": "(a) Describe the free-body diagram of the block.", "rubric": [["Weight straight down, normal perpendicular to the ramp", 1], ["Friction along the ramp, pointing up the slope", 1]], "answer": "mg straight down, F<sub>n</sub> perpendicular to the ramp surface, f<sub>s</sub> up the ramp."},
    {"p": "(b) Does the block slide? Justify with numbers.", "rubric": [["mg sin30° = 24.5 N", 1], ["Max static friction μ<sub>s</sub>mg cos30° = 25.5 N &gt; 24.5 N, so it stays", 1]], "answer": "Down-slope pull 24.5 N; maximum static friction 0.60 × 42.4 = 25.5 N. 24.5 &lt; 25.5, so it stays put (friction = 24.5 N)."},
    {"p": "(c) The ramp is raised to 40°. Show the block slides, and find its acceleration.", "rubric": [["31.5 N &gt; max static 22.5 N", 1], ["a = g(sin40° − 0.40 cos40°) ≈ 3.3 m/s²", 1]], "answer": "mg sin40° = 31.5 N; max static friction = 0.60 × 37.5 = 22.5 N, so it slides. a = 9.8(0.643 − 0.40 × 0.766) = 3.3 m/s² down the ramp."},
    {"p": "(d) As the ramp angle increases, what happens to the normal force? Explain.", "rubric": [["Decreases", 1], ["F<sub>n</sub> = mg cosθ and cos decreases", 1]], "answer": "It decreases, since F<sub>n</sub> = mg cosθ and cosθ gets smaller as θ grows."},
   ]},
 ]}
close(100 * cos(rad(37)), 79.9); close(0.4 * 15 * g, 58.8); close(60 * (g - 3), 408); close(12 * g / (2 * sin(rad(45))), 83.2)
close(g * sin(rad(20)), 3.35); close(5 * g / 20, 2.45); close(5 * g * sin(rad(30)), 24.5); close(0.6 * 5 * g * cos(rad(30)), 25.46)
close(5 * g * sin(rad(40)), 31.5); close(0.6 * 5 * g * cos(rad(40)), 22.5); close(g * (sin(rad(40)) - 0.4 * cos(rad(40))), 3.30)

TAGS = {"n": "Newton's laws", "f": "Forces & friction", "e": "Equilibrium & elevators"}
CH = [
 chapter("overview-c2", "Overview", "Overview", [topic("core-c2", "Core ideas", CORE)]),
 chapter("trig-ch-c2", "Trig & Components", "Trig", [TRIG]),
 AP.take("unit-2", "forces-u2", "Forces & FBDs", "FBDs"),
 AP.take("unit-2", "newton-u2", "Newton's Three Laws", "Laws"),
 chapter("mass-ch-c2", "Mass, Weight & Third-Law Pairs", "Mass & pairs", [MASS, PAIRS]),
 chapter("equil-ch-c2", "Static Equilibrium", "Equilibrium", [EQUIL]),
 chapter("elev-ch-c2", "Elevators", "Elevators", [ELEV]),
 AP.take("unit-2", "friction-ch-u2", "Friction & Inclines", "Friction"),
 AP.take("unit-2", "connected-ch-u2", "Multi-Object Systems", "Systems"),
 chapter("labs-ch-c2", "Labs", "Labs", [LABS]),
 chapter("review-ch-c2", "Review", "Review", [REVIEW]),
 chapter("practice-c2", "Practice Questions", "Practice", [quiz_section("practice-quiz-c2", "Practice questions", f"{len(PQ)} questions on everything in your Unit 2. Click an answer to check it. g = 9.8 m/s².", "quiz-c2", TAGS)]),
 chapter("exam-ch-c2", "Practice Test", "Practice Test", ['<section class="topic" id="exam-box-c2"><h2>Practice test</h2><p class="sub">12 multiple-choice questions (24 minutes) and 1 free-response question (15 minutes). No feedback until you submit.</p><div class="exam" data-src="exam-c2"></div></section>']),
]
_B, _P, _R, _C, _XD = extras(2, "c2", U2, TAGS, rank_pre=[RANK])
CH.insert(1, _B)
_i = next(i for i, c in enumerate(CH) if 'id="practice-c2"' in c)
CH[_i:_i] = [_P, _R, _C]
shuffle(PQ, 201); shuffle(EX["mcq"], 203)
DATA = {"quiz-c2": PQ, "exam-c2": EX, **AP.data}
DATA.update(_XD)
from ti_guide import unit12_calc_chapter
_j = next(i for i, c in enumerate(CH) if 'id="practice-c2"' in c)
CH.insert(_j, unit12_calc_chapter(2))
HTML = class_page(2, "Newton's Laws", "Newton's<br><span class=\"hl\">Laws</span>",
  f"Components and trig, Newton's three laws, mass vs. weight, free-body diagrams, equilibrium, elevators, friction, inclines, multi-object systems, third-law pairs in space, gravity at Earth's center and ranking tasks, plus your labs worked out. {len(PQ)} practice questions and a practice test.",
  "Newton's laws for AP Physics 1, in your class's order, with g = 9.8 m/s²: FBDs, friction, inclines, elevators, equilibrium and labs.", CH, DATA, sources=AP.sources)
if __name__ == "__main__":
    open("/home/claude/ap-physics-study/courses/ap-physics-1/class-2.html", "w").write(HTML)
    print("class 2 written:", len(PQ), len(EX["mcq"]))
