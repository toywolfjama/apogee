"""My class, Unit 3: Energy & Momentum (work, energy, power, momentum and impulse; g = 9.8 m/s²)."""
import math
from gen_unit import *
from class_extra import extras, U3
from class4 import CORE as MCORE, CARTS, ANCHOR
from class_common import _data_block
from class_common import S, class_page, ext_link, CLASS_G_NOTE, APChapters
g = 9.8
close(0.5 * 200 * 0.1 ** 2, 1.0); close(math.sqrt(2 * 1 / 0.05), 6.32); close(1 / (0.05 * g), 2.04)
close(2 * g * 5, 98); close(math.sqrt(2 * g * 5), 9.9); close(60 * g * 20, 11760); close(math.sqrt(2 * g * 20), 19.8); close(math.sqrt(2 * 8760 / 60), 17.09)
close(0.65 ** 2, 0.4225); close(0.5 * g * 0.4, 1.96); close(0.5 * 0.5 * 2.2 ** 2, 1.21); close(0.75 / 0.8, 0.94)
close(60 * g * 3 / 4, 441); close(500 * g * 20 / 10, 9800); close(50 * 4 * math.cos(math.radians(30)), 173.2); close(0.5 * 1000 * 400 / 40, 5000)

AP = APChapters()
CORE = f'''<p>Energy is the bookkeeping version of mechanics. Instead of tracking forces moment by moment, you compare the total energy at two moments: what's there at the start, plus any work done from outside, equals what's there at the end, plus anything lost to friction or bouncing.</p>
{eq("K<sub>1</sub> + U<sub>1</sub> + W<sub>ext</sub> = K<sub>2</sub> + U<sub>2</sub> + ΔE<sub>th</sub>")}
{sim(S({"type": "rollercoaster", "pts": [[0, 30], [8, 30, "A"], [40, 6, "B"], [70, 18, "C"], [100, 2, "D"], [112, 2]]}), "Energy sloshes between kinetic and potential along a coaster")}
<div class="grid2"><div class="mini"><h4>What's in this unit</h4><p>Work, kinetic energy, gravitational and spring (elastic) potential energy, the work-energy theorem, power, conservation of energy with bar charts and "stickman" problems, energy dissipation (friction and bouncing), and tracking energy through a roller coaster. That's ebook chapters 7.1–7.7.</p></div>
<div class="mini"><h4>Your labs</h4><p>PhET Energy Skate Park, the Energy and Power Lab, and the Energy Dissipation of a Cube &amp; Lacrosse Ball Lab are explained in the Labs chapter.</p></div></div>
{box("plain", "g in this unit", CLASS_G_NOTE)}'''

SPRING = topic("spring-c3", "Spring (elastic) potential energy", f'''
<p>A stretched or compressed spring stores energy. The force grows as you stretch it (F = kx), so the energy is the area under the force–stretch graph, a triangle:</p>
{eq("U<sub>s</sub> = ½kx²")}
<p>k is the spring constant (N/m): a stiff spring has a big k. x is how far it's stretched or compressed from its natural length, in meters.</p>
{sim(S({"type": "hooke", "k": 50, "masses": [0.5, 1, 1.5]}), "Hang more mass, the spring stretches more: the slope of F vs. x is k")}
{worked("A spring with k = 200 N/m is compressed 10 cm. How much energy does it store?", "x = 0.10 m. U<sub>s</sub> = ½(200)(0.10²) = <b>1.0 J</b>.")}
{worked("That spring launches a 0.050 kg ball straight up. How fast does it leave, and how high does it go?", "All the spring energy becomes kinetic: ½(0.050)v² = 1.0 → v = <b>6.3 m/s</b>. Then all of it becomes height: 0.050(9.8)h = 1.0 → h = <b>2.0 m</b>.")}
{box("warn", "Squared", "Doubling the compression stores 4 times the energy, not twice. And x is in meters: 10 cm is 0.10 m.")}
''', pill=("e", "UNIT 3"), sub="U = ½kx².")

BARS = topic("bars-c3", "Energy bar charts and stickman problems", f'''
<p>A bar chart (sometimes drawn as an LOL diagram) shows the energy at the start and the end of a process, with the system in the middle. The bars on both sides have to add up to the same total.</p>
<ol class="steps"><li>Draw the stickman (or object) at the start and at the end, and choose a zero height.</li><li>Bars at the start: K (moving?), U<sub>g</sub> (above zero?), U<sub>s</sub> (spring squished?).</li><li>Work from outside the system (a push or pull) adds energy; friction moves energy into thermal (ΔE<sub>th</sub>).</li><li>Bars at the end, so both sides balance.</li><li>Turn the chart into an equation and solve.</li></ol>
{worked("A 2.0 kg ball is dropped from 5.0 m. Draw the bars and find its speed at the ground.", "Start: U<sub>g</sub> = 2(9.8)(5) = 98 J, K = 0. End: U<sub>g</sub> = 0, so K = 98 J. ½(2)v² = 98 → v = <b>9.9 m/s</b>.")}
{worked("A 60 kg skier starts from rest at the top of a 20 m hill. How fast is she at the bottom with no friction? With 3000 J lost to friction?", "No friction: K = U<sub>g</sub> = 60(9.8)(20) = 11,760 J → v = √(2 × 9.8 × 20) = <b>19.8 m/s</b>. With friction: K = 11,760 − 3000 = 8760 J → v = √(2 × 8760/60) = <b>17.1 m/s</b>.")}
{box("tip", "Mass often cancels", "When only gravity and kinetic energy are involved, every term has m in it. ½mv² = mgh → v = √(2gh) for any mass.")}
''', pill=("e", "UNIT 3"), sub="Same total energy before and after.")

DISS = topic("diss-c3", "Energy dissipation", f'''
<p>Friction, air resistance and bouncing don't destroy energy. They turn mechanical energy (K + U) into <b>thermal energy</b> and sound, which you can't get back as motion. That's "dissipated" energy.</p>
{eq("ΔE<sub>th</sub> = f<sub>k</sub> d")}
<h4>Bouncing balls</h4>
<p>At the top of each bounce the ball is momentarily at rest, so its energy is all U<sub>g</sub> = mgh. The fraction of energy it keeps equals the fraction of height it gets back.</p>
{sim(S({"type": "bounce", "m": 0.5, "v": 4, "vf": -3.2, "dt": 0.02}), "A ball comes back slower than it hit: some kinetic energy became heat and sound")}
{worked("A ball dropped from 1.0 m bounces to 0.65 m. What fraction of its energy was lost? How high is the second bounce?", "It kept 0.65/1.0 = 65%, so <b>35% was lost</b>. If each bounce keeps 65%, the next one reaches 0.65 × 0.65 m = <b>0.42 m</b>.")}
<h4>The cube and lacrosse ball lab</h4>
<p>A cube slides down a ramp (friction) and a lacrosse ball bounces (deformation). For each, compare the energy at the start (mgh) with the energy left (½mv² or mgh of the bounce). The difference is the energy dissipated.</p>
{worked("A 0.50 kg cube slides from rest down a 0.80 m ramp that drops 0.40 m and reaches the bottom at 2.2 m/s. How much energy was dissipated, and what was the friction force?", "Start: U<sub>g</sub> = 0.50(9.8)(0.40) = 1.96 J. End: K = ½(0.50)(2.2²) = 1.21 J. Dissipated: <b>0.75 J</b> (about 38%). f = ΔE<sub>th</sub>/d = 0.75/0.80 = <b>0.94 N</b>.")}
''', pill=("e", "UNIT 3"), sub="Where the \"missing\" energy goes.")

STEPS = topic("steps-c3", "How to approach an energy problem", f'''
<ol class="steps">
 <li><b>Pick the system</b> (usually the object + Earth, plus the spring if there is one).</li>
 <li><b>Pick two moments</b>: where you know the most, and where the question is.</li>
 <li><b>Choose a zero height</b>, usually the lowest point.</li>
 <li><b>List every energy</b> at each moment: K = ½mv², U<sub>g</sub> = mgh, U<sub>s</sub> = ½kx². Cross out the zeros.</li>
 <li><b>Add any outside work</b> (a push, a motor) on the start side and any <b>friction loss</b> (f<sub>k</sub>d) on the end side.</li>
 <li><b>Solve</b>, then check: speeds can't be imaginary, heights can't be higher than energy allows.</li>
</ol>
{box("tip", "Energy or kinematics?", "If the path curves (hills, ramps, pendulums) or a spring is involved, use energy. It doesn't care about the shape of the path, only the heights and speeds at the two moments. If you need time, use kinematics or momentum.")}
<h4>Work and the work-energy theorem</h4>
{eq("W = Fd cosθ &nbsp;&nbsp;&nbsp; W<sub>net</sub> = ΔK")}
{worked("You push a box 4.0 m with 50 N, (a) straight along the floor and (b) at 30° below the horizontal. How much work do you do?", "(a) W = 50(4.0) = <b>200 J</b>. (b) Only the part along the motion counts: W = 50(4.0)cos30° = <b>173 J</b>.")}
{worked("A 1000 kg car going 20 m/s brakes to a stop in 40 m. What is the average braking force?", "W<sub>net</sub> = ΔK: −F(40) = 0 − ½(1000)(20²) = −200,000 J → F = <b>5000 N</b>.")}
''', sub="The same six steps for every problem.")

LABS = topic("labs-c3", "Your Unit 3 labs, explained", f'''
<h4>PhET Energy Skate Park</h4>
<p>In {ext_link("https://phet.colorado.edu/en/simulations/energy-skate-park", "Energy Skate Park")}, turn on the bar graph and pie chart. With friction off, the total stays constant as K and U<sub>g</sub> trade back and forth: the skater is fastest at the lowest point and never rises above the starting height. Turn friction on and a thermal bar grows while the total of K + U shrinks. A heavier skater has more of every kind of energy, but the same speed at each height.</p>
<h4>Energy and Power Lab</h4>
<p>You timed yourself running up stairs (or lifting something). Power is how fast you do work:</p>
{eq("P = W/t = mgh/t")}
{worked("A 60 kg student runs up 3.0 m of stairs in 4.0 s. What power?", "W = mgh = 60(9.8)(3.0) = 1764 J. P = 1764/4.0 = <b>441 W</b>. Walking up slowly does the same work, just with less power.")}
{worked("An elevator motor lifts 500 kg up 20 m in 10 s. What power does it need?", "P = mgh/t = 500(9.8)(20)/10 = <b>9800 W</b> (9.8 kW).")}
<h4>Tracking Energy worksheet and the roller coaster</h4>
<p>Pick points along the track. At each one: the higher the point, the more U<sub>g</sub> and the less K. Without friction, K + U<sub>g</sub> is the same everywhere, so the speed only depends on the height. The cart can't reach any point higher than where it started from rest. With friction, each later point has a little less total.</p>
''', sub="What each lab measured and how to analyze it.")

REVIEW = topic("review-c3", "Review sheet", f'''
<table class="tbl"><tr><th>Quantity</th><th>Equation</th><th>Unit</th></tr>
<tr><td>Work</td><td>W = Fd cosθ</td><td>J</td></tr><tr><td>Kinetic energy</td><td>K = ½mv²</td><td>J</td></tr><tr><td>Gravitational PE</td><td>U<sub>g</sub> = mgh</td><td>J</td></tr><tr><td>Spring PE</td><td>U<sub>s</sub> = ½kx²</td><td>J</td></tr>
<tr><td>Work-energy theorem</td><td>W<sub>net</sub> = ΔK</td><td>J</td></tr><tr><td>Power</td><td>P = W/t = ΔE/t</td><td>W</td></tr><tr><td>Conservation</td><td>K₁ + U₁ + W<sub>ext</sub> = K₂ + U₂ + ΔE<sub>th</sub></td><td>J</td></tr></table>
<h4>Common mistakes</h4>
<ul><li>Forgetting to square v (or x) or to halve.</li><li>Using cm instead of m in ½kx².</li><li>Counting work done by a force perpendicular to the motion (like the normal force on a level floor): it's zero.</li><li>Expecting a ball to bounce back to its full height.</li><li>Thinking the heavier object reaches the bottom of a frictionless slide faster.</li></ul>
<p>Extra practice from your teacher's list: {ext_link("https://www.physicsclassroom.com/review-session/work-and-energy", "The Physics Classroom review session: work and energy")}.</p>
''', sub="Everything for the test on one screen.")

PQ = [
 {"t": "w", "q": "You push a box 5.0 m with a 40 N force along the floor. How much work do you do?", "o": ["200 J", "8 J", "45 J", "0.125 J"], "a": 0, "x": "W = Fd = 40 × 5.0."},
 {"t": "w", "q": "You carry a box across a level room at constant velocity. How much work does your upward holding force do on the box?", "o": ["Zero", "mgd", "It depends on the speed", "mg"], "a": 0, "x": "The holding force is up and the motion is sideways: cos90° = 0."},
 {"t": "e", "q": "What is the kinetic energy of a 2.0 kg ball moving at 3.0 m/s?", "o": ["9.0 J", "6.0 J", "18 J", "3.0 J"], "a": 0, "x": "½(2)(9) = 9 J."},
 {"t": "e", "q": "If a car's speed doubles, its kinetic energy…", "o": ["quadruples", "doubles", "halves", "stays the same"], "a": 0, "x": "K ∝ v²."},
 {"t": "e", "q": "How much gravitational PE does a 3.0 kg box gain when lifted 2.0 m?", "o": ["58.8 J", "6.0 J", "29.4 J", "5.0 J"], "a": 0, "x": "mgh = 3(9.8)(2)."},
 {"t": "d", "q": "A spring with k = 400 N/m is compressed 5.0 cm. How much energy does it store?", "o": ["0.50 J", "1000 J", "20 J", "10 J"], "a": 0, "x": "½(400)(0.050²) = 0.50 J."},
 {"t": "e", "q": "A ball is dropped from 5.0 m. How fast is it moving just before it lands?", "o": ["9.9 m/s", "49 m/s", "7.0 m/s", "98 m/s"], "a": 0, "x": "v = √(2gh) = √98 = 9.9 m/s."},
 {"t": "e", "q": "A frictionless coaster starts from rest 30 m up. How fast is it going at a point 10 m up?", "o": ["19.8 m/s", "24.2 m/s", "14.0 m/s", "392 m/s"], "a": 0, "x": "It drops 20 m: v = √(2 × 9.8 × 20) = 19.8 m/s.", "sim": S({"type": "rollercoaster", "pts": [[0, 30], [8, 30, "A"], [40, 10, "B"], [52, 10]], "ask": "B"})},
 {"t": "e", "q": "A pendulum is released 0.20 m above its lowest point. How fast is it at the bottom?", "o": ["2.0 m/s", "3.9 m/s", "1.4 m/s", "4.0 m/s"], "a": 0, "x": "√(2 × 9.8 × 0.20) = √3.92 = 2.0 m/s.", "sim": S({"type": "pendulum", "h": 0.2, "L": 1.2})},
 {"t": "w", "q": "50 J of net work is done on a 4.0 kg cart that starts at rest. What is its final speed?", "o": ["5.0 m/s", "12.5 m/s", "25 m/s", "3.5 m/s"], "a": 0, "x": "W<sub>net</sub> = ΔK: 50 = ½(4)v² → v = 5.0 m/s."},
 {"t": "w", "q": "A motor does 300 J of work in 5.0 s. What is its power?", "o": ["60 W", "1500 W", "305 W", "0.017 W"], "a": 0, "x": "P = W/t."},
 {"t": "w", "q": "A 50 kg student climbs 4.0 m of stairs in 5.0 s. What power does she produce?", "o": ["392 W", "40 W", "1960 W", "200 W"], "a": 0, "x": "mgh/t = 50(9.8)(4)/5 = 392 W."},
 {"t": "d", "q": "A ball bounces back to 70% of the height it was dropped from. What percent of its energy was dissipated?", "o": ["30%", "70%", "49%", "0%"], "a": 0, "x": "Energy at the top of a bounce is mgh, so it kept 70% and lost 30%."},
 {"t": "d", "q": "Where does the \"lost\" energy of a bouncing ball go?", "o": ["Thermal energy and sound", "It's destroyed", "Into the ball's mass", "Into potential energy"], "a": 0, "x": "Energy is conserved; it becomes internal (thermal) energy and sound."},
 {"t": "d", "q": "A box slides 3.0 m across a floor against 6.0 N of kinetic friction. How much thermal energy is produced?", "o": ["18 J", "2 J", "9 J", "0.5 J"], "a": 0, "x": "ΔE<sub>th</sub> = f<sub>k</sub>d = 6 × 3."},
 {"t": "d", "q": "A spring storing 2.0 J launches a 0.10 kg ball on a frictionless floor. How fast does the ball go?", "o": ["6.3 m/s", "20 m/s", "40 m/s", "4.5 m/s"], "a": 0, "x": "½(0.10)v² = 2.0 → v = √40 = 6.3 m/s."},
 {"t": "e", "q": "A ball is thrown straight up. At the top of its flight, its energy is…", "o": ["all gravitational potential energy (K = 0)", "all kinetic energy", "zero", "half kinetic, half potential"], "a": 0, "x": "Thrown straight up, it stops at the top, so K = 0."},
 {"t": "d", "q": "A 60 kg skier starts from rest at the top of a 20 m hill and reaches the bottom at 15 m/s. How much energy went to friction?", "o": ["5010 J", "6750 J", "11,760 J", "0"], "a": 0, "x": "Start: mgh = 11,760 J. End: ½(60)(225) = 6750 J. Lost: 5010 J."},
]
close(0.5 * 400 * 0.05 ** 2, 0.5); close(math.sqrt(2 * g * 20), 19.8); close(math.sqrt(2 * g * 0.2), 1.98); close(50 * g * 4 / 5, 392); close(math.sqrt(40), 6.32); close(11760 - 6750, 5010)

EX = {"title": "Unit 3 Practice Test: Energy & Momentum", "mcqMinutes": 36, "frqMinutes": 25, "tags": {"w": "Work & power", "e": "Energy & conservation", "d": "Springs & dissipation", "m": "Momentum"},
 "mcq": [
  {"t": "w", "k": "concept", "q": "Which unit is the same as a joule?", "o": ["kg·m²/s²", "kg·m/s", "kg·m/s²", "N/m"], "a": 0, "x": "J = N·m = kg·m²/s²."},
  {"t": "w", "k": "calc", "q": "A 20 N force at 60° to the direction of motion acts over 10 m. Work done?", "o": ["100 J", "200 J", "173 J", "20 J"], "a": 0, "x": "20(10)cos60° = 100 J."},
  {"t": "e", "k": "calc", "q": "What is the kinetic energy of a 1500 kg car at 20 m/s?", "o": ["300,000 J", "30,000 J", "600,000 J", "15,000 J"], "a": 0, "x": "½(1500)(400)."},
  {"t": "e", "k": "concept", "q": "A car's speed triples. Its kinetic energy is multiplied by…", "o": ["9", "3", "6", "27"], "a": 0, "x": "3² = 9."},
  {"t": "e", "k": "calc", "q": "How much work does it take to lift a 2.0 kg book onto a shelf 1.5 m up?", "o": ["29.4 J", "3.0 J", "19.6 J", "14.7 J"], "a": 0, "x": "mgh = 2(9.8)(1.5)."},
  {"t": "e", "k": "calc", "q": "A child slides from rest down a frictionless slide 5.0 m tall. Speed at the bottom?", "o": ["9.9 m/s", "7.0 m/s", "49 m/s", "5.0 m/s"], "a": 0, "x": "√(2gh) = √98."},
  {"t": "d", "k": "calc", "q": "A spring (k = 800 N/m) compressed 0.10 m launches a 0.50 kg block on a frictionless floor. Block's speed?", "o": ["4.0 m/s", "16 m/s", "2.0 m/s", "8.0 m/s"], "a": 0, "x": "½kx² = 4.0 J = ½(0.5)v² → v = 4.0 m/s."},
  {"t": "w", "k": "calc", "q": "A motor lifts 200 kg up 15 m in 20 s. Its power is…", "o": ["1470 W", "150 W", "29,400 W", "735 W"], "a": 0, "x": "200(9.8)(15)/20 = 1470 W."},
  {"t": "e", "k": "concept", "q": "A ball rolls without friction down one hill and up the next. It rises to…", "o": ["the height it started from", "a lower height", "a greater height", "it depends on its mass"], "a": 0, "x": "Mechanical energy is conserved."},
  {"t": "w", "k": "calc", "q": "A car with 200,000 J of kinetic energy brakes to a stop in 50 m. Average braking force?", "o": ["4000 N", "10,000 N", "2000 N", "400 N"], "a": 0, "x": "F = ΔK/d = 200,000/50."},
  {"t": "d", "k": "calc", "q": "A 0.50 kg ball dropped from 2.0 m bounces back to 1.2 m. How much energy was dissipated?", "o": ["3.9 J", "9.8 J", "5.9 J", "0.8 J"], "a": 0, "x": "mg(2.0 − 1.2) = 0.5(9.8)(0.8) = 3.9 J."},
  {"t": "w", "k": "concept", "q": "A box slides across a level floor. Which force does no work on it?", "o": ["The normal force", "Kinetic friction", "A push along the floor", "Air resistance"], "a": 0, "x": "The normal force is perpendicular to the motion."},
 ],
 "frq": [
  {"q": "A 0.20 kg block is pushed against a spring (k = 500 N/m), compressing it 0.10 m on a level, frictionless track. When released, the block leaves the spring and slides up a frictionless ramp.",
   "parts": [
    {"p": "(a) Calculate the energy stored in the spring.", "rubric": [["U<sub>s</sub> = ½kx²", 1], ["2.5 J", 1]], "answer": "½(500)(0.10²) = 2.5 J."},
    {"p": "(b) Calculate the block's speed when it leaves the spring.", "rubric": [["½mv² = 2.5 J", 1], ["v = 5.0 m/s", 1]], "answer": "½(0.20)v² = 2.5 → v = 5.0 m/s."},
    {"p": "(c) Calculate how high up the ramp the block rises.", "rubric": [["mgh = 2.5 J", 1], ["h ≈ 1.3 m", 1]], "answer": "0.20(9.8)h = 2.5 → h = 1.28 m."},
    {"p": "(d) The ramp is replaced with a rough one, and 0.50 J is dissipated on the way up. How high does the block rise now? Sketch the energy bars.", "rubric": [["mgh = 2.5 − 0.5 = 2.0 J → h ≈ 1.0 m", 1], ["Bars: U<sub>s</sub> 2.5 J at start = U<sub>g</sub> 2.0 J + ΔE<sub>th</sub> 0.5 J at the top", 1]], "answer": "0.20(9.8)h = 2.0 → h = 1.02 m. Start: U<sub>s</sub> = 2.5 J. Top: U<sub>g</sub> = 2.0 J and thermal 0.5 J."},
   ]},
 ]}
close(20 * 10 * 0.5, 100); close(0.5 * 1500 * 400, 300000); close(2 * g * 1.5, 29.4); close(0.5 * 800 * 0.01, 4); close(math.sqrt(2 * 4 / 0.5), 4)
close(200 * g * 15 / 20, 1470); close(0.5 * g * 0.8, 3.92); close(2.5 / (0.2 * g), 1.276); close(2 / (0.2 * g), 1.02)

TAGS = {"w": "Work & power", "e": "Energy & conservation", "d": "Springs & dissipation", "m": "Momentum & impulse"}
CH = [
 chapter("overview-c3", "Overview", "Overview", [topic("core-c3", "Core ideas", CORE)]),
 AP.take("unit-3", "energy-work", "Work & Kinetic Energy", "Work"),
 chapter("spring-ch-c3", "Spring Energy", "Springs", [SPRING]),
 AP.take("unit-3", "conservation", "Conservation of Energy", "Conservation"),
 chapter("bars-ch-c3", "Bar Charts & Stickman Problems", "Bar charts", [BARS]),
 chapter("diss-ch-c3", "Energy Dissipation", "Dissipation", [DISS]),
 AP.take("unit-3", "coasters", "Tracking Energy: Roller Coasters", "Coasters"),
 AP.take("unit-3", "angles-power", "Angled Forces & Power", "Power"),
 chapter("steps-ch-c3", "How to Approach Problems", "Approach", [STEPS]),
 chapter("mom-intro-c3", "Momentum: Start Here", "Momentum", [topic("mcore-c3", "Momentum and impulse: core ideas", MCORE)]),
 AP.take("unit-4", "momentum-ch-u4", "Momentum", "p = mv"),
 AP.take("unit-4", "impulse-ch-u4", "Impulse", "Impulse"),
 AP.take("unit-4", "conservation-ch-u4", "Conservation of Momentum", "p conserved"),
 AP.take("unit-4", "collisions-ch-u4", "Collisions & Explosions", "Collisions"),
 chapter("carts-ch-c4", "Collision Carts", "Carts sim", [CARTS]),
 AP.take("unit-4", "multistep-ch-u4", "Momentum + Energy", "Mom + energy"),
 chapter("anchor-ch-c4", "Energy & Momentum Anchor Chart", "Anchor chart", [ANCHOR]),
 chapter("labs-ch-c3", "Labs", "Labs", [LABS]),
 chapter("review-ch-c3", "Review", "Review", [REVIEW]),
 chapter("practice-c3", "Energy Practice", "Energy practice", [quiz_section("practice-quiz-c3", "Energy practice questions", f"{len(PQ)} questions on everything in your Unit 3. Click an answer to check it. g = 9.8 m/s².", "quiz-c3", TAGS)]),
 AP.take("unit-4", "practice-u4", "Momentum Practice", "Momentum practice", note=False),
 AP.take("unit-4", "challenge-u4", "Momentum Challenge", "Challenge", note=False),
 chapter("exam-ch-c3", "Practice Test", "Practice Test", [f'<section class="topic" id="exam-box-c3"><h2>Practice test: Energy &amp; Momentum</h2><p class="sub">{len(EX["mcq"])} multiple-choice questions (36 minutes) and {len(EX["frq"])} free-response questions (25 minutes), like your 11/17 test. No feedback until you submit. Grade the free response with the rubric.</p><div class="exam" data-src="exam-c3"></div></section>']),
]
_E4 = _data_block("unit-4", "exam-u4")
EX["mcq"] += _E4["mcq"][:8]
EX["frq"] += _E4["frq"][:1]
_B, _P, _R, _C, _XD = extras(3, "c3", U3, TAGS)
CH.insert(1, _B)
_i = next(i for i, c in enumerate(CH) if 'id="practice-c3"' in c)
CH[_i:_i] = [_P, _R, _C]
shuffle(PQ, 301); shuffle(EX["mcq"], 303)
DATA = {"quiz-c3": PQ, "exam-c3": EX, **AP.data}
DATA.update(_XD)
from ti_guide import unit3_calc_chapter
_j = next(i for i, c in enumerate(CH) if 'id="practice-c3"' in c)
CH.insert(_j, unit3_calc_chapter())
HTML = class_page(3, "Energy & Momentum", 'Energy<br><span class="hl">&amp; Momentum</span>',
  f"Work, kinetic and potential energy, the work-energy theorem, power, conservation of energy with bar charts and dissipation, then momentum, impulse, collisions and explosions, matching your class's Energy & Momentum unit. Plain-language big ideas, packet problems solved step by step, ranking tasks, concept checks, practice and a timed test.",
  "Energy and momentum for AP Physics 1, in your class's order: work, energy, power, momentum, impulse and collisions, with g = 9.8 m/s².", CH, DATA, extra_js=("cs-sims.js",), sources=AP.sources)
if __name__ == "__main__":
    open("/home/claude/ap-physics-study/courses/ap-physics-1/class-3.html", "w").write(HTML)
    print("class 3 written:", len(PQ), len(EX["mcq"]))
