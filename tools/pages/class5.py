"""My class, Unit 4: Circular Motion & Gravitation (g = 9.8 m/s², matching the class)."""
import math
from gen_unit import *
from class_extra import extras, U4
from class_common import S, class_page, ext_link, CLASS_G_NOTE
g = 9.8
pi = math.pi
# ---------- checks for every number used below ----------
close(2 * pi * 0.5 / 0.5, 6.28); close((2 * pi * 0.5 / 0.5) ** 2 / 0.5, 78.96)
close(2 * pi * 4 / 8, 3.14); close((2 * pi * 4 / 8) ** 2 / 4, 2.47)
close(15 ** 2 / 50, 4.5); close(1200 * 4.5, 5400)
close(2 * pi * 0.8 / 0.5, 10.05); close((2 * pi * 0.8 / 0.5) ** 2 / 0.8, 126.3); close(0.25 * (2 * pi * 0.8 / 0.5) ** 2 / 0.8, 31.6)
close(math.sqrt(0.6 * g * 50), 17.15); close(60 * 64 / 2.5, 1536); close(60 * g / 1536, 0.383)
close(math.sqrt(g * 0.6 * math.tan(math.radians(30))), 1.84); close(0.5 * g / math.cos(math.radians(30)), 5.66)
close(math.sqrt(g * 80 * math.tan(math.radians(20))), 16.89); close(1000 * g / math.cos(math.radians(20)), 10429)
close(500 * (144 / 10 - g), 2300); close(500 * (g + 40), 24900); close(1000 * (g - 100 / 30), 6467)
close(math.sqrt(g * 8), 8.85); close(60 * (g - 0.9), 534); close(60 * (g + 0.9), 642); close(math.sqrt(g * 1.3), 3.57)
close(60 * (g + 400 / 10), 2988)
close(0.015 * (2 * pi * 0.5 / 0.55) ** 2 / 0.5, 0.979, 0.01); close(0.1 * g, 0.98)

CORE = f'''<p>When something moves in a circle at a <b>constant speed</b>, it is still <b>accelerating</b>, because the direction of its velocity keeps changing. That acceleration points to the <b>center</b> of the circle, so it's called <b>centripetal</b> ("center-seeking") acceleration. By Newton's second law, something has to pull or push the object toward the center: the <b>net force points to the center</b> too.</p>
{eq("a<sub>c</sub> = v²/r &nbsp;&nbsp;&nbsp; ΣF = ma<sub>c</sub> = mv²/r")}
{sim(S({"type": "ucmdv"}), "The velocity turns, so Δv (and the acceleration) points to the center")}
<div class="grid2"><div class="mini"><h4>What's on this unit</h4><p>Vocabulary and main concepts, centripetal acceleration, centripetal (net) force, and free-body diagrams: which real forces point to the center, and in which direction. Then out into space: Newton's law of universal gravitation (F = Gm₁m₂/r²), how g depends on distance, and satellites in orbit.</p></div>
<div class="mini"><h4>The one rule</h4><p>"Centripetal force" is not a new force. It's the job that real forces (tension, friction, gravity, the normal force) do. On a free-body diagram you only draw the real forces; their sum toward the center equals mv²/r.</p></div></div>
{box("plain", "g in this unit", CLASS_G_NOTE)}'''

VOCAB = topic("vocab-c5", "Vocabulary and main ideas", f'''
<p>These are the words your packet and test use. Know what each one means and its units.</p>
<table class="tbl"><tr><th>Term</th><th>Meaning</th><th>Units</th></tr>
<tr><td><b>Uniform circular motion</b></td><td>Moving in a circle at a <i>constant speed</i>.</td><td></td></tr>
<tr><td><b>Radius r</b></td><td>Distance from the center to the object (not the diameter).</td><td>m</td></tr>
<tr><td><b>Period T</b></td><td>Time for one full trip around.</td><td>s</td></tr>
<tr><td><b>Frequency f</b></td><td>Trips per second. f = 1/T.</td><td>Hz = 1/s</td></tr>
<tr><td><b>Tangential velocity</b></td><td>The velocity: its size is the speed and its direction is tangent to the circle (along the edge, at 90° to the radius).</td><td>m/s</td></tr>
<tr><td><b>Centripetal acceleration a<sub>c</sub></b></td><td>The acceleration toward the center caused by the changing direction.</td><td>m/s²</td></tr>
<tr><td><b>Centripetal force F<sub>c</sub></b></td><td>The net force toward the center, provided by real forces.</td><td>N</td></tr>
<tr><td><b>Inertia</b></td><td>An object's tendency to keep moving in a straight line at constant speed.</td><td></td></tr>
<tr><td><b>Centrifugal "force"</b></td><td>The outward push you <i>feel</i>. It's not a real force; it's your inertia trying to go straight while something turns you.</td><td></td></tr></table>
{eq("v = 2πr/T &nbsp;&nbsp;&nbsp; f = 1/T")}
{worked("A ball on a 0.50 m string goes around 2 times every second. Find its period and speed.", "f = 2 Hz, so T = 1/f = <b>0.50 s</b>. One trip covers the circumference 2πr: v = 2π(0.50)/0.50 = <b>6.28 m/s</b>.")}
{worked("A carousel horse is 4.0 m from the center and goes around once every 8.0 s. How fast is it moving?", "v = 2πr/T = 2π(4.0)/8.0 = <b>3.14 m/s</b>.")}
{box("tip", "rpm", "rpm means revolutions per minute. Divide by 60 to get revolutions per second (f). 30 rpm = 0.5 rev/s, so T = 2 s.")}
''', pill=("e", "UNIT 5.1"), sub="Period, frequency, speed and the direction of the velocity.")

INERTIA = topic("inertia-c5", "What happens when the string breaks", f'''
<p>The velocity is always tangent to the circle. If the force toward the center disappears (the string snaps, the road turns to ice), nothing turns the object anymore, so by Newton's first law it moves off in a <b>straight line along the tangent</b>, the direction it was already going. It does <b>not</b> fly straight outward.</p>
{sim(S({"type": "circle", "r": 1, "v": 3, "m": 0.5, "mode": "string", "release": True}), "String released: the ball leaves along the tangent")}
{box("warn", "The outward feeling", "In a car turning left, you feel pushed to the right. Nothing is pushing you right: your body keeps going straight (inertia) while the car turns left underneath you, until the door pushes you left, toward the center.")}
''', pill=("e", "UNIT 5.1"), sub="Inertia, not a force outward.")

ACCEL = topic("accel-c5", "Centripetal acceleration", f'''
<p>Even at constant speed, the velocity changes direction every instant. The change Δv points toward the center (see the animation in the overview), and its size is</p>
{eq("a<sub>c</sub> = v²/r = 4π²r/T²")}
<p>Velocity and acceleration are always <b>perpendicular</b> in uniform circular motion: v is tangent, a points to the center. That's why the speed doesn't change; the acceleration only turns the velocity.</p>
{sim(S({"type": "circle", "r": 50, "v": 15, "m": 1200, "mode": "car", "ask": ["a"]}), "A car on a 50 m radius curve at 15 m/s")}
{worked("A car drives around a curve of radius 50 m at 15 m/s. What is its centripetal acceleration?", "a<sub>c</sub> = v²/r = 15²/50 = <b>4.5 m/s²</b>, toward the center of the curve.")}
<h4>How a<sub>c</sub> changes</h4>
<table class="tbl"><tr><th>Change</th><th>Effect on a<sub>c</sub></th><th>Why</th></tr>
<tr><td>Double the speed (same r)</td><td><b>4×</b></td><td>v is squared</td></tr>
<tr><td>Triple the speed (same r)</td><td><b>9×</b></td><td>3² = 9</td></tr>
<tr><td>Double the radius (same speed)</td><td><b>½</b></td><td>r is in the bottom</td></tr>
<tr><td>Double the radius (same period)</td><td><b>2×</b></td><td>a = 4π²r/T²: going farther in the same time means more speed</td></tr></table>
''', pill=("e", "UNIT 5.2"), sub="Constant speed, but still accelerating.",
 det=("Where v²/r comes from", '''<p>In a short time Δt the object moves an arc of length vΔt and its velocity turns through the same angle θ that the radius turns. The triangle made by the two radii and the triangle made by v₁, v₂ and Δv are similar, so Δv/v = (vΔt)/r. Dividing by Δt: a = Δv/Δt = v²/r. Using v = 2πr/T gives the other form, a = 4π²r/T².</p>'''))

FORCE = topic("force-c5", "Centripetal (net) force", f'''
<p>Newton's second law along the line toward the center:</p>
{eq("ΣF<sub>toward center</sub> = mv²/r")}
<p>The forces pointing toward the center count as positive, forces pointing away count as negative, and their sum has to come out to mv²/r. If they add up to less than that, the object can't stay on the circle; it drifts outward (really: it goes straighter than the circle).</p>
{sim(S({"type": "ucm", "case": "table", "m": 0.25, "v": 10.05, "r": 0.8, "ask": ["T"]}), "A ball whirled on a string on a smooth table (top view)")}
{worked("A 0.25 kg ball on a 0.80 m string goes around a smooth table once every 0.50 s. Find the speed, the acceleration and the tension.", "v = 2πr/T = 2π(0.80)/0.50 = 10.05 m/s. a<sub>c</sub> = v²/r = 10.05²/0.80 = 126 m/s². Tension is the only force toward the center: T = ma<sub>c</sub> = 0.25(126) = <b>31.6 N</b>.")}
{worked("A 1200 kg car rounds a 50 m radius curve at 15 m/s. How much friction must the road supply?", "f<sub>s</sub> = mv²/r = 1200(15²)/50 = <b>5400 N</b>, pointing toward the center of the curve.")}
{box("tip", "Centripetal force is a job, not a force", "Ask: which real force (or part of a force) points to the center? Tension for a ball on a string, friction for a car on a flat curve, gravity for the Moon, the normal force for a rider pressed against a spinning wall.")}
''', pill=("e", "UNIT 5.2"), sub="Newton's second law, pointed at the center.")

STEPS = '''<ol class="steps">
 <li><b>Find the center of the circle.</b> The net force always points there. Mark that direction "+".</li>
 <li><b>Draw only real forces</b>, each starting on the object:
  <ul><li><b>Gravity</b> mg: always straight down.</li><li><b>Normal force</b>: perpendicular to the surface, pushing away from it.</li><li><b>Tension</b>: along the string or rope, pulling.</li><li><b>Friction</b>: along the surface. On a flat curve, static friction points to the center.</li></ul></li>
 <li><b>Never draw</b> a "centripetal force" arrow (it's the sum of what you drew) or a "centrifugal force" arrow (it doesn't exist).</li>
 <li><b>Write ΣF toward the center = mv²/r</b>: forces toward the center are +, forces away are −. In the other direction, the forces balance (ΣF = 0).</li>
 <li><b>Solve</b>, then check the answer makes sense (for example, the normal force at the top of a hill should be less than mg).</li>
</ol>'''

TABLE = '''<table class="tbl"><tr><th>Situation</th><th>What points to the center</th><th>Equation</th></tr>
<tr><td>Ball on a string, horizontal circle (smooth table)</td><td>Tension</td><td>T = mv²/r</td></tr>
<tr><td>Car turning on a flat road</td><td>Static friction</td><td>f<sub>s</sub> = mv²/r</td></tr>
<tr><td>Moon or satellite in orbit</td><td>Gravity</td><td>F<sub>g</sub> = mv²/r</td></tr>
<tr><td>Rider pinned to the wall of a rotor ride</td><td>Normal force from the wall</td><td>F<sub>n</sub> = mv²/r (friction holds you up: f<sub>s</sub> = mg)</td></tr>
<tr><td>Ball on a string swinging in a cone (swing ride)</td><td>Horizontal part of tension</td><td>T sinθ = mv²/r, T cosθ = mg</td></tr>
<tr><td>Car on a banked curve, no friction</td><td>Horizontal part of the normal force</td><td>F<sub>n</sub> sinθ = mv²/r, F<sub>n</sub> cosθ = mg</td></tr>
<tr><td>Car at the top of a hill</td><td>Gravity minus normal</td><td>mg − F<sub>n</sub> = mv²/r</td></tr>
<tr><td>Car at the bottom of a dip</td><td>Normal minus gravity</td><td>F<sub>n</sub> − mg = mv²/r</td></tr>
<tr><td>Coaster at the top of a loop (inside)</td><td>Normal plus gravity (both down)</td><td>F<sub>n</sub> + mg = mv²/r</td></tr>
<tr><td>Coaster at the bottom of a loop</td><td>Normal minus gravity</td><td>F<sub>n</sub> − mg = mv²/r</td></tr>
<tr><td>Bucket or ball on a string, top of a vertical circle</td><td>Tension plus gravity (both down)</td><td>T + mg = mv²/r</td></tr>
<tr><td>Same, bottom of the circle</td><td>Tension minus gravity</td><td>T − mg = mv²/r</td></tr></table>'''

FBD = topic("fbd-c5", "Free-body diagrams in uniform circular motion", f'''
<p>This is the cheat sheet for figuring out the forces and their directions. Use the same steps every time.</p>
{STEPS}
<h4>Every situation in one table</h4>
{TABLE}
<h4>Horizontal circles</h4>
{sim(S({"type": "ucm", "case": "flat", "m": 1200, "v": 15, "r": 50, "mu": 0.6}), "Car on a flat curve: static friction points to the center")}
{sim(S({"type": "ucm", "case": "flat", "m": 1200, "v": 22, "r": 50, "mu": 0.6}), "Same curve, too fast: friction maxes out and the car slides off along a straight line")}
{worked("What is the fastest a car can take a flat 50 m curve if μ<sub>s</sub> = 0.60?", "At the limit, friction is at its max: μ<sub>s</sub>mg = mv²/r. The mass cancels: v = √(μ<sub>s</sub>gr) = √(0.60 × 9.8 × 50) = <b>17.1 m/s</b> (about 62 km/h). Any car, heavy or light, has the same limit.")}
{sim(S({"type": "ucm", "case": "rotor", "m": 60, "v": 8, "r": 2.5, "ask": ["N"]}), "Rotor ride: the wall pushes you toward the center")}
{worked("A 60 kg rider spins at 8.0 m/s inside a rotor of radius 2.5 m and the floor drops away. Find the normal force and the smallest μ<sub>s</sub> that keeps the rider from sliding down.", "Toward the center: F<sub>n</sub> = mv²/r = 60(64)/2.5 = <b>1536 N</b>. Up and down: f<sub>s</sub> = mg = 588 N. f<sub>s</sub> ≤ μ<sub>s</sub>F<sub>n</sub>, so μ<sub>s</sub> ≥ 588/1536 = <b>0.38</b>.")}
{sim(S({"type": "ucm", "case": "orbit", "m": 500, "v": 7700, "r": 6.7e6}), "A satellite: gravity is the only force, and it points to Earth's center")}
{sim(S({"type": "ucm", "case": "cone", "m": 0.5, "r": 0.6, "ang": 30, "ask": ["T"]}), "Conical pendulum (a swing ride): only the horizontal part of tension points to the center")}
{sim(S({"type": "ucm", "case": "bank", "m": 1000, "r": 80, "ang": 20, "ask": ["v"]}), "Banked curve: tilting the road tips the normal force toward the center")}
{box("warn", "Direction check", "On a flat curve, friction points toward the center, not backward. The car isn't sliding forward against the road; it's trying to keep going straight (outward relative to the curve), so static friction pushes it inward.")}
''', pill=("e", "UNIT 5.3"), sub="Which real forces point to the center, and which way each one points.",
 det=("Banked curves and swing rides in detail", '''<p>On a banked curve with no friction, the normal force is tilted toward the center by the bank angle θ. Its vertical part holds the car up (F<sub>n</sub> cosθ = mg) and its horizontal part turns the car (F<sub>n</sub> sinθ = mv²/r). Dividing the two equations: tanθ = v²/(rg). At exactly that speed no friction is needed; going faster needs friction down the slope, going slower needs friction up the slope.</p>
<p>A swing ride or conical pendulum works the same way with tension instead of the normal force: T cosθ = mg and T sinθ = mv²/r, so tanθ = v²/(rg). Faster swings hang out at a bigger angle.</p>'''))

VERT = topic("vertical-c5", "Vertical circles: loops, hills, buckets and Ferris wheels", f'''
<p>In a vertical circle, gravity always points down, so it helps at the top (it points toward the center) and works against you at the bottom (it points away). The supporting force, normal or tension, changes size to make up the difference. A scale under you reads the normal force, so that's your <b>apparent weight</b>.</p>
<div class="grid2"><div class="mini"><h4>Top (center is below you)</h4><p>Inside a loop or on a string: F<sub>n</sub> + mg = mv²/r. On top of a hill: mg − F<sub>n</sub> = mv²/r, so F<sub>n</sub> &lt; mg and you feel <b>lighter</b>.</p></div>
<div class="mini"><h4>Bottom (center is above you)</h4><p>F<sub>n</sub> − mg = mv²/r, so F<sub>n</sub> = mg + mv²/r and you feel <b>heavier</b>.</p></div></div>
{sim(S({"type": "ucm", "case": "loopTop", "m": 500, "v": 12, "r": 10, "ask": ["N"]}), "Coaster cart at the top of a 10 m loop at 12 m/s")}
{worked("A 500 kg coaster cart goes over the top of a loop of radius 10 m at 12 m/s. What normal force does the track exert?", "Both forces point down, toward the center: F<sub>n</sub> + mg = mv²/r. F<sub>n</sub> = 500(12²/10) − 500(9.8) = 7200 − 4900 = <b>2300 N</b>, downward.")}
{sim(S({"type": "ucm", "case": "loopBottom", "m": 500, "v": 20, "r": 10, "ask": ["N"]}), "Same cart at the bottom of the loop at 20 m/s")}
{worked("A 60 kg rider goes through the bottom of a 10 m radius loop at 20 m/s. What does the seat push with?", "F<sub>n</sub> − mg = mv²/r → F<sub>n</sub> = 60(9.8) + 60(20²/10) = 588 + 2400 = <b>2988 N</b>, about 5 times the rider's weight.")}
<h4>Minimum speed at the top</h4>
<p>The slower you go over the top, the smaller the normal force (or tension). The slowest you can go is when it reaches zero and gravity alone supplies mv²/r:</p>
{eq("mg = mv²/r &nbsp;→&nbsp; v<sub>min</sub> = √(gr)")}
{sim(S({"type": "ucm", "case": "stringTop", "m": 0.2, "v": 2, "r": 0.8}), "Ball on a string too slow at the top: the string goes slack and it falls inside the circle")}
{worked("What's the slowest a coaster can go over the top of a loop with radius 8.0 m?", "v<sub>min</sub> = √(gr) = √(9.8 × 8.0) = <b>8.85 m/s</b>. The mass cancels, so it's the same for an empty cart or a full one.")}
{worked("You swing a bucket of water in a vertical circle of radius 1.3 m. How fast must it go at the top so the water stays in?", "v ≥ √(gr) = √(9.8 × 1.3) = <b>3.6 m/s</b>. At exactly that speed the water is in free fall along with the bucket, so it doesn't fall out.")}
<h4>Hills, dips and Ferris wheels</h4>
{sim(S({"type": "ucm", "case": "hill", "m": 1000, "v": 10, "r": 30, "ask": ["N"]}), "Car over the top of a hill")}
{worked("A 1000 kg car drives over a hilltop with radius 30 m at 10 m/s. Find the normal force.", "mg − F<sub>n</sub> = mv²/r → F<sub>n</sub> = 1000(9.8) − 1000(10²/30) = 9800 − 3333 = <b>6467 N</b>, less than its weight. At √(gr) = 17.1 m/s it would leave the road.")}
{sim(S({"type": "ucm", "case": "dip", "m": 1000, "v": 10, "r": 30}), "Same car at the bottom of a dip: you feel pressed into the seat")}
{sim(S({"type": "ucm", "case": "ferrisTop", "m": 60, "v": 3, "r": 10, "ask": ["N"]}), "Ferris wheel, top: you feel a little lighter")}
{worked("A 60 kg rider on a Ferris wheel of radius 10 m moves at 3.0 m/s. Find the seat's force at the top and at the bottom.", "mv²/r = 60(9)/10 = 54 N. Top: F<sub>n</sub> = 588 − 54 = <b>534 N</b>. Bottom: F<sub>n</sub> = 588 + 54 = <b>642 N</b>.")}
''', pill=("e", "UNIT 5.3"), sub="Where you feel heavy, where you feel light, and the slowest you can go over the top.")


G_ = 6.67e-11; ME = 5.97e24; RE = 6.37e6
close(G_ * 70 * 70, 3.27e-7, 1e-9); close(G_ * ME * 70 / RE ** 2, 687); close(G_ * ME * 7.35e22 / 3.84e8 ** 2, 1.98e20, 1e18)
close(G_ * ME / RE ** 2, 9.81); close(G_ * ME / (RE + 4e5) ** 2, 8.69); close(math.sqrt(G_ * ME / 6.77e6), 7669, 5)
close(2 * pi * 6.77e6 / math.sqrt(G_ * ME / 6.77e6) / 60, 92.4); close(math.sqrt(G_ * ME / 3.84e8), 1018); close(2 * pi * 3.84e8 / 1018 / 86400, 27.4)

LAW = topic("law-c5", "Newton's law of universal gravitation", f"""
<p>Every object with mass pulls on every other object with mass. Newton figured out that the same force that makes an apple fall also holds the Moon in its orbit:</p>
{eq("F<sub>g</sub> = Gm₁m₂/r² &nbsp;&nbsp;&nbsp; G = 6.67 × 10⁻¹¹ N·m²/kg²")}
<ul><li><b>r</b> is the distance between the <b>centers</b> of the two objects, not the gap between their surfaces. For something on or above Earth, r = Earth's radius + the height.</li>
<li>The two forces are a <b>third-law pair</b>: Earth pulls the Moon exactly as hard as the Moon pulls Earth.</li>
<li>G is tiny, so gravity is only noticeable when at least one object is enormous, like a planet.</li></ul>
{sim({"type": "gravlaw"}, "Double the distance and the force drops to a quarter; triple it and it drops to a ninth")}
{worked("Two 70 kg students sit 1.0 m apart. How hard do they pull on each other?", "F = (6.67 × 10⁻¹¹)(70)(70)/1.0² = <b>3.3 × 10⁻⁷ N</b>, far too small to notice.")}
{worked("How hard does Earth (5.97 × 10²⁴ kg, radius 6.37 × 10⁶ m) pull on a 70 kg person at its surface?", "F = (6.67 × 10⁻¹¹)(5.97 × 10²⁴)(70)/(6.37 × 10⁶)² = <b>687 N</b>. That's just mg = 70 × 9.8: your weight <i>is</i> this force.")}
{worked("Find the force between Earth and the Moon (7.35 × 10²² kg, 3.84 × 10⁸ m away).", "F = (6.67 × 10⁻¹¹)(5.97 × 10²⁴)(7.35 × 10²²)/(3.84 × 10⁸)² = <b>2.0 × 10²⁰ N</b>, the same on each of them.")}
""", pill=("e", "UNIT 5.4"), sub="Every mass pulls on every other mass.")

INV = topic("inverse-c5", "The inverse-square law (ratio problems)", f"""
<p>Most test questions don't make you plug in G. They ask what happens to the force when something changes. Multiply the changes together:</p>
<table class="tbl"><tr><th>Change</th><th>New force</th></tr>
<tr><td>Double one mass</td><td>2F</td></tr><tr><td>Double both masses</td><td>4F</td></tr>
<tr><td>Double the distance</td><td>F/4</td></tr><tr><td>Triple the distance</td><td>F/9</td></tr><tr><td>Halve the distance</td><td>4F</td></tr>
<tr><td>Double both masses and double the distance</td><td>4F/4 = F</td></tr></table>
{worked("A satellite weighs 800 N on the launch pad. What is the gravitational force on it in orbit one Earth radius above the surface?", "One Earth radius <i>above the surface</i> means r = 2R from the center, twice as far. F = 800/2² = <b>200 N</b>. (A classic trap: the height above the surface isn't r.)")}
{box("warn", "Distance from the center", "If a question says “at a height equal to Earth's radius,” r doubles. If it says “at 3 Earth radii from the center,” r triples. Read carefully.")}
""", pill=("e", "UNIT 5.4"), sub="Double the distance, a quarter of the force.")

GFIELD = topic("gfield-c5", "Where g = 9.8 m/s² comes from", f"""
<p>Set your weight equal to the gravitational force and the mass m cancels:</p>
{eq("mg = GMm/r² &nbsp;→&nbsp; g = GM/r²")}
<p>So g isn't a universal constant. It depends on the planet's mass M and how far you are from its center. At Earth's surface: g = (6.67 × 10⁻¹¹)(5.97 × 10²⁴)/(6.37 × 10⁶)² = 9.8 m/s². On the Moon it's 1.6 m/s², on Mars 3.7 m/s².</p>
{worked("What is g at the height of the International Space Station, 400 km up?", "r = 6.37 × 10⁶ + 0.40 × 10⁶ = 6.77 × 10⁶ m. g = GM/r² = <b>8.7 m/s²</b>, still about 89% of the surface value. Astronauts float because they're falling, not because gravity is gone.")}
{worked("A planet has twice Earth's mass and twice its radius. What is g on its surface?", "g ∝ M/r²: 2/2² = ½. g = <b>4.9 m/s²</b>.")}
{box("tip", "Deep inside", "Going down into Earth, g gets smaller too, because less of the planet is below you. At the very center it's zero (Unit 2 covered this).")}
""", pill=("e", "UNIT 5.4"), sub="g depends on the planet and the distance.")

ORBIT = topic("orbit-c5", "Satellites and orbits", f"""
<p>An orbiting satellite is in uniform circular motion, and gravity is the only force on it, so gravity <i>is</i> the centripetal force:</p>
{eq("GMm/r² = mv²/r &nbsp;→&nbsp; v = √(GM/r) &nbsp;&nbsp;&nbsp; T = 2πr/v")}
{sim({"type": "orbits"}, "A satellite twice as far out moves slower and takes 2.8 times as long per orbit")}
<ul><li>The satellite's mass m cancels: a tiny probe and the huge ISS at the same height move at the same speed.</li>
<li>Higher orbit → <b>slower</b> speed and <b>longer</b> period.</li>
<li>A satellite is always falling toward Earth; it's just moving sideways so fast that the ground curves away beneath it.</li>
<li>In a circular orbit, gravity is perpendicular to the velocity, so it does <b>no work</b> and the speed stays constant.</li></ul>
{worked("How fast does the ISS (r = 6.77 × 10⁶ m) orbit, and how long does one orbit take?", "v = √(GM/r) = √((6.67 × 10⁻¹¹)(5.97 × 10²⁴)/(6.77 × 10⁶)) = <b>7.7 km/s</b> (about 27,600 km/h). T = 2πr/v = 2π(6.77 × 10⁶)/7670 = 5550 s ≈ <b>92 minutes</b>.")}
{worked("Check it with the Moon (r = 3.84 × 10⁸ m).", "v = √(GM/r) = 1020 m/s. T = 2π(3.84 × 10⁸)/1020 = 2.37 × 10⁶ s = <b>27.4 days</b>, which is the Moon's real orbit.")}
{sim(S({"type": "ucm", "case": "orbit", "m": 420000, "v": 7670, "r": 6.77e6}), "The ISS's free-body diagram: only gravity, pointing to Earth's center")}
""", pill=("e", "UNIT 5.4"), sub="Gravity is the centripetal force.",
 det=("Why astronauts feel weightless", "<p>You feel your weight through the floor pushing up on you (the normal force). In orbit, you and the station fall together with the same acceleration, so the floor never pushes on you: apparent weight = 0. It's the same feeling as the instant an elevator's cable snaps, or the top of a drop ride. Gravity on an ISS astronaut is still about 89% of what it is on the ground.</p>"))

SOLVE = topic("solve-c5", "Solving problems, step by step", f'''
<ol class="steps">
 <li>Write down what you know. Convert: km/h ÷ 3.6 = m/s, rpm ÷ 60 = rev/s, diameter ÷ 2 = radius.</li>
 <li>If you have the period or rpm, get the speed first: v = 2πr/T.</li>
 <li>Draw the free-body diagram and mark the center.</li>
 <li>Write ΣF toward center = mv²/r, then solve for the unknown.</li>
 <li>Check units and size: forces in N, the normal force at the top of a hill smaller than mg, at the bottom of a dip bigger.</li>
</ol>
{worked("A 0.20 kg ball on a 0.50 m string goes around a smooth table at 90 rpm. Find the tension.", "f = 90/60 = 1.5 rev/s, T = 1/1.5 = 0.667 s. v = 2π(0.50)/0.667 = 4.71 m/s. Tension = mv²/r = 0.20(4.71²)/0.50 = <b>8.9 N</b>.")}
{worked("A 1500 kg car takes a 60 m radius curve at 72 km/h. How much friction is needed?", "72 ÷ 3.6 = 20 m/s. f<sub>s</sub> = mv²/r = 1500(400)/60 = <b>10,000 N</b>.")}
{worked("A string can hold 50 N before it breaks. What's the fastest you can whirl a 0.50 kg ball on 1.0 m of it in a horizontal circle?", "T<sub>max</sub> = mv²/r → v = √(T<sub>max</sub>r/m) = √(50 × 1.0/0.50) = <b>10 m/s</b>.")}
<h4>Ranking tasks</h4>
<p>Ranking tasks give several cases and ask you to order them. Work out each value with mv²/r (or a<sub>c</sub> = v²/r), even roughly, before you rank.</p>
{worked("Rank the friction needed by four cars on flat curves. A: 1000 kg, 10 m/s, r = 50 m. B: 1000 kg, 20 m/s, r = 100 m. C: 2000 kg, 10 m/s, r = 25 m. D: 500 kg, 20 m/s, r = 50 m.", "F = mv²/r: A = 2000 N, B = 4000 N, C = 8000 N, D = 4000 N. Ranking: <b>C &gt; B = D &gt; A</b>.")}
''', sub="The same five steps work for every problem in the packet.")
close(1 / 1.5, 0.667, 0.01); close(2 * pi * 0.5 * 1.5, 4.71); close(0.2 * (2 * pi * 0.5 * 1.5) ** 2 / 0.5, 8.88)
close(1500 * 400 / 60, 10000); close(math.sqrt(50 * 1 / 0.5), 10)

MISTAKES = topic("mistakes-c5", "Common mistakes", '''<ul class="checks">
<li><b>Drawing a "centripetal force" arrow on the free-body diagram.</b> Only draw real forces. The centripetal force is their sum.</li>
<li><b>Drawing an outward "centrifugal force."</b> It isn't real. The outward feeling is your inertia.</li>
<li><b>Saying a released object flies outward.</b> It leaves along the tangent, in a straight line.</li>
<li><b>Thinking constant speed means zero acceleration.</b> The direction changes, so it accelerates toward the center.</li>
<li><b>Using the diameter as r.</b> Always the radius.</li>
<li><b>Forgetting to turn rpm or period into speed.</b> v = 2πr/T, with T in seconds.</li>
<li><b>Setting F<sub>n</sub> = mg in a vertical circle.</b> At the top of a hill it's less than mg; at the bottom of a dip or loop it's more.</li>
<li><b>Sign errors at the top of a loop.</b> Both the normal force (or tension) and gravity point down, toward the center: F<sub>n</sub> + mg = mv²/r.</li>
<li><b>Thinking the net force is zero at the top of a loop.</b> The net force is mv²/r toward the center everywhere on the circle.</li>
<li><b>Thinking a heavier cart needs more speed at the top.</b> v<sub>min</sub> = √(gr): mass cancels.</li>
<li><b>Using the height above the surface as r in Gm₁m₂/r².</b> r is measured from the planet's center.</li>
<li><b>Saying there's no gravity in orbit.</b> At the ISS, g is still 8.7 m/s²; astronauts float because they're falling.</li>
<li><b>Thinking gravity does work on an orbiting satellite.</b> In a circular orbit, gravity is perpendicular to the velocity, so it does no work and the speed stays constant.</li>
</ul>''')

LAB = topic("lab-c5", "Lab: the whirling stopper", f'''
<p>A common circular motion lab: a rubber stopper on a string is whirled in a horizontal circle above your head. The string runs through a tube and holds a hanging mass at the bottom. The hanging weight Mg is the tension, and the tension is the centripetal force on the stopper.</p>
{eq("Mg = mv²/r, with v = 2πr/T")}
<h4>Sample data</h4>
<table class="tbl"><tr><th>Stopper mass m</th><th>Radius r</th><th>Hanging mass M</th><th>Time for 10 trips</th></tr><tr><td>0.015 kg</td><td>0.50 m</td><td>0.100 kg</td><td>5.5 s</td></tr></table>
{worked("Use the sample data to check whether Mg = mv²/r.", "T = 5.5/10 = 0.55 s. v = 2π(0.50)/0.55 = 5.71 m/s. mv²/r = 0.015(5.71²)/0.50 = 0.98 N. Mg = 0.100(9.8) = 0.98 N. They match.")}
<h4>Graphing it</h4>
<p>Repeat with different hanging masses. Plot the force (Mg) on the y-axis and v² on the x-axis. Since F = (m/r)v², the graph is a straight line through the origin with <b>slope = m/r</b>. With m = 0.015 kg and r = 0.50 m, the slope should be 0.030 kg/m.</p>
<h4>Error sources to mention</h4>
<ul><li>The string isn't perfectly horizontal, so only part of the tension points to the center.</li><li>Friction between the string and the tube.</li><li>The radius changes while whirling; timing 10 trips instead of 1 reduces the timing error.</li></ul>
<p>Want to try it virtually? {ext_link("https://www.physicsclassroom.com/Physics-Interactives/Circular-and-Satellite-Motion", "The Physics Classroom's Uniform Circular Motion Interactive")} lets you change speed and radius and watch the vectors.</p>
''', sub="Hanging weight = tension = centripetal force.")

REVIEW = topic("review-c5", "Review sheet", f'''
<table class="tbl"><tr><th>Equation</th><th>Use it for</th></tr>
<tr><td>v = 2πr/T</td><td>Speed from period (T in seconds)</td></tr>
<tr><td>f = 1/T</td><td>Frequency from period; rpm ÷ 60 = f</td></tr>
<tr><td>a<sub>c</sub> = v²/r = 4π²r/T²</td><td>Centripetal acceleration (toward the center)</td></tr>
<tr><td>ΣF<sub>toward center</sub> = mv²/r</td><td>Every force problem</td></tr>
<tr><td>v<sub>min</sub> = √(gr)</td><td>Slowest speed at the top of a vertical circle</td></tr>
<tr><td>v<sub>max</sub> = √(μ<sub>s</sub>gr)</td><td>Fastest speed on a flat curve</td></tr>
<tr><td>F<sub>g</sub> = Gm₁m₂/r²</td><td>Gravity between any two masses (r center to center)</td></tr>
<tr><td>g = GM/r²</td><td>Gravitational field (g) at distance r from a planet's center</td></tr>
<tr><td>v = √(GM/r), T = 2πr/v</td><td>Circular orbit speed and period</td></tr></table>
<h4>Know without thinking</h4>
<ul><li>Velocity: tangent. Acceleration and net force: toward the center. They're perpendicular.</li><li>Released: straight line along the tangent.</li><li>Top of a hill or Ferris wheel: feel lighter. Bottom of a dip or loop: feel heavier.</li><li>Tension in a vertical circle is greatest at the bottom.</li><li>Gravity: double r → ¼ the force. Higher orbit → slower and longer period. Satellite mass cancels.</li></ul>
<p>Extra practice: {ext_link("https://www.physicsclassroom.com/review-session/circular-and-satellite-motion", "The Physics Classroom review session: circular and satellite motion")}.</p>
''', sub="Everything on one screen.")

# ---------- practice questions ----------
PQ = [
 {"t": "c", "q": "An object moves in a circle at constant speed. Its acceleration is…", "o": ["toward the center", "zero", "forward along the path", "outward, away from the center"], "a": 0, "x": "The direction of the velocity changes, so it accelerates, and that acceleration points to the center."},
 {"t": "c", "q": "In uniform circular motion, the velocity points…", "o": ["tangent to the circle", "toward the center", "away from the center", "along the radius"], "a": 0, "x": "Velocity is along the path, at 90° to the radius."},
 {"t": "c", "q": "A ball whirls on a string in a horizontal circle. The string breaks. What path does the ball take (seen from above)?", "o": ["A straight line along the tangent", "Straight outward along the radius", "It keeps curving, but in a bigger circle", "A spiral outward"], "a": 0, "x": "With no force toward the center, inertia keeps it moving straight in the direction it was going.", "sim": S({"type": "circle", "r": 1, "v": 3, "m": 0.5, "mode": "string", "release": True})},
 {"t": "c", "q": "A 0.40 kg ball on a 0.60 m string moves around a smooth table at 3.0 m/s. What is the tension?", "o": ["6.0 N", "1.8 N", "2.0 N", "3.9 N"], "a": 0, "x": "T = mv²/r = 0.40(9)/0.60 = 6.0 N.", "sim": S({"type": "ucm", "case": "table", "m": 0.4, "v": 3, "r": 0.6, "ask": ["T"]})},
 {"t": "c", "q": "A child sits 2.0 m from the center of a merry-go-round that turns once every 4.0 s. What is the child's speed?", "o": ["3.14 m/s", "0.50 m/s", "1.57 m/s", "6.28 m/s"], "a": 0, "x": "v = 2πr/T = 2π(2.0)/4.0 = 3.14 m/s."},
 {"t": "c", "q": "For the same child (r = 2.0 m, T = 4.0 s), what is the centripetal acceleration?", "o": ["4.9 m/s²", "1.6 m/s²", "9.8 m/s²", "3.1 m/s²"], "a": 0, "x": "a = v²/r = 3.14²/2.0 = 4.9 m/s²."},
 {"t": "c", "q": "A car's speed around a curve doubles. The friction needed to keep it on the curve…", "o": ["becomes 4 times as large", "doubles", "halves", "stays the same"], "a": 0, "x": "F = mv²/r and v is squared."},
 {"t": "c", "q": "At the same speed, a car takes a curve with 3 times the radius. The centripetal force needed…", "o": ["is 1/3 as large", "is 3 times as large", "is 1/9 as large", "is 9 times as large"], "a": 0, "x": "F = mv²/r: r is in the denominator."},
 {"t": "f", "q": "A car rounds a flat curve at constant speed. Which force points toward the center of the curve?", "o": ["Static friction from the road", "Centrifugal force", "The normal force", "The engine's forward force"], "a": 0, "x": "On a flat road, only friction can push sideways toward the center.", "sim": S({"type": "ucm", "case": "flat", "m": 1200, "v": 15, "r": 50, "mu": 0.6})},
 {"t": "f", "q": "Which force keeps the Moon moving in a circle around Earth?", "o": ["Earth's gravity", "The Moon's inertia", "Centrifugal force", "The Sun's gravity alone"], "a": 0, "x": "Gravity points to Earth's center and provides the centripetal force."},
 {"t": "f", "q": "Which is the correct free-body diagram for a car at the very top of a hill?", "o": ["mg down and a smaller normal force up", "mg down and an equal normal force up", "mg down, normal force up and a centripetal force down", "mg down, normal force up and a centrifugal force up"], "a": 0, "x": "Only real forces. The net force points down (to the center), so F<sub>n</sub> &lt; mg.", "sim": S({"type": "ucm", "case": "hill", "m": 1000, "v": 10, "r": 30})},
 {"t": "v", "q": "A 1000 kg car drives over a hilltop of radius 40 m at 12 m/s. What is the normal force on it?", "o": ["6200 N", "9800 N", "13,400 N", "3600 N"], "a": 0, "x": "F<sub>n</sub> = mg − mv²/r = 9800 − 1000(144/40) = 9800 − 3600 = 6200 N.", "sim": S({"type": "ucm", "case": "hill", "m": 1000, "v": 12, "r": 40, "ask": ["N"]})},
 {"t": "v", "q": "How fast can a car go over a hilltop of radius 40 m before its wheels leave the road?", "o": ["19.8 m/s", "14.0 m/s", "39.2 m/s", "9.9 m/s"], "a": 0, "x": "F<sub>n</sub> = 0 when mg = mv²/r: v = √(gr) = √(9.8 × 40) = 19.8 m/s."},
 {"t": "v", "q": "What is the minimum speed at the top of a roller coaster loop with radius 12 m?", "o": ["10.8 m/s", "117.6 m/s", "15.3 m/s", "7.7 m/s"], "a": 0, "x": "v<sub>min</sub> = √(gr) = √(9.8 × 12) = 10.8 m/s."},
 {"t": "v", "q": "A 60 kg rider passes the bottom of a loop of radius 15 m at 18 m/s. What force does the seat exert?", "o": ["1884 N", "1296 N", "588 N", "708 N"], "a": 0, "x": "F<sub>n</sub> = mg + mv²/r = 588 + 60(324/15) = 588 + 1296 = 1884 N.", "sim": S({"type": "ucm", "case": "loopBottom", "m": 60, "v": 18, "r": 15, "ask": ["N"]})},
 {"t": "v", "q": "A coaster goes over the top of a loop faster than the minimum speed. The net force on a rider there is…", "o": ["downward, toward the center", "zero", "upward", "along the track"], "a": 0, "x": "The net force is always mv²/r toward the center."},
 {"t": "f", "q": "In a rotor ride, the floor drops away but riders stay pinned to the wall. What holds them up?", "o": ["Static friction from the wall", "The normal force from the wall", "Centrifugal force", "Air pressure"], "a": 0, "x": "Friction acts along the wall and balances mg. The normal force points to the center.", "sim": S({"type": "ucm", "case": "rotor", "m": 60, "v": 8, "r": 2.5})},
 {"t": "f", "q": "In that rotor ride, which force points toward the center?", "o": ["The normal force from the wall", "Static friction", "Gravity", "Centrifugal force"], "a": 0, "x": "The wall pushes inward on the rider: F<sub>n</sub> = mv²/r."},
 {"t": "c", "q": "What is the top speed for a flat curve of radius 30 m if μ<sub>s</sub> = 0.50?", "o": ["12.1 m/s", "147 m/s", "3.8 m/s", "17.1 m/s"], "a": 0, "x": "v = √(μ<sub>s</sub>gr) = √(0.50 × 9.8 × 30) = 12.1 m/s."},
 {"t": "c", "q": "A 1500 kg car takes a 60 m radius curve at 20 m/s. How much friction does the road supply?", "o": ["10,000 N", "500 N", "30,000 N", "14,700 N"], "a": 0, "x": "f<sub>s</sub> = mv²/r = 1500(400)/60 = 10,000 N."},
 {"t": "c", "q": "A car goes around a curve of radius 80 m at 72 km/h. What is its centripetal acceleration?", "o": ["5.0 m/s²", "64.8 m/s²", "0.9 m/s²", "9.8 m/s²"], "a": 0, "x": "72 ÷ 3.6 = 20 m/s. a = 20²/80 = 5.0 m/s²."},
 {"t": "v", "q": "Where does a rider on a Ferris wheel turning at constant speed feel lightest?", "o": ["At the top", "At the bottom", "Halfway up", "The same everywhere"], "a": 0, "x": "At the top, F<sub>n</sub> = mg − mv²/r, the smallest the seat force gets.", "sim": S({"type": "ucm", "case": "ferrisTop", "m": 60, "v": 3, "r": 10})},
 {"t": "c", "q": "A 0.20 kg ball on a 0.50 m string goes around a smooth table at 90 rpm. What is the tension?", "o": ["8.9 N", "4.7 N", "2.0 N", "44 N"], "a": 0, "x": "f = 1.5 rev/s, v = 2πrf = 4.71 m/s, T = mv²/r = 0.20(22.2)/0.50 = 8.9 N."},
 {"t": "c", "q": "Rank the centripetal force. A: 1 kg, 2 m/s, r = 1 m. B: 2 kg, 2 m/s, r = 2 m. C: 1 kg, 4 m/s, r = 2 m. D: 2 kg, 1 m/s, r = 1 m.", "o": ["C &gt; A = B &gt; D", "A = B = C = D", "C &gt; B &gt; A &gt; D", "D &gt; A &gt; B &gt; C"], "a": 0, "x": "mv²/r: A = 4 N, B = 4 N, C = 8 N, D = 2 N."},
 {"t": "v", "q": "A bucket of water is swung in a vertical circle at exactly the minimum speed at the top. At that moment, the force on the water from the bucket is…", "o": ["zero: gravity alone supplies mv²/r", "equal to mg, upward", "equal to mg, downward", "larger than mg"], "a": 0, "x": "At v = √(gr), mg = mv²/r, so the bucket doesn't need to push on the water."},
 {"t": "f", "q": "Astronauts in a space station orbiting Earth feel weightless because…", "o": ["they and the station fall toward Earth together", "there's no gravity in orbit", "they are too far from Earth for gravity to matter", "centrifugal force cancels gravity"], "a": 0, "x": "Gravity is still about 90% as strong there. Everything is in free fall around Earth, so nothing presses on anything.", "sim": S({"type": "ucm", "case": "orbit", "m": 500, "v": 7700, "r": 6.7e6})},
]
PQ += [
 {"t": "g", "q": "The distance between two objects doubles. The gravitational force between them becomes…", "o": ["¼ as large", "½ as large", "2 times as large", "4 times as large"], "a": 0, "x": "F ∝ 1/r²: 1/2² = ¼.", "sim": {"type": "gravlaw"}},
 {"t": "g", "q": "The distance between two objects triples. The force becomes…", "o": ["1/9 as large", "1/3 as large", "1/6 as large", "9 times as large"], "a": 0, "x": "1/3² = 1/9."},
 {"t": "g", "q": "One object's mass doubles and the distance stays the same. The gravitational force…", "o": ["doubles", "quadruples", "halves", "stays the same"], "a": 0, "x": "F ∝ m₁m₂."},
 {"t": "g", "q": "Both masses double and the distance between them doubles. The force…", "o": ["stays the same", "doubles", "quadruples", "drops to ¼"], "a": 0, "x": "(2 × 2)/2² = 1."},
 {"t": "g", "q": "Compare Earth's pull on the Moon with the Moon's pull on Earth.", "o": ["They are equal", "Earth's pull is 81 times larger", "The Moon's pull is larger", "The Moon doesn't pull on Earth"], "a": 0, "x": "A third-law pair: equal and opposite. (Earth accelerates much less because it's more massive.)"},
 {"t": "g", "q": "An astronaut weighs 800 N on Earth's surface. What is the gravitational force on her at a height of one Earth radius above the surface?", "o": ["200 N", "400 N", "800 N", "0 N"], "a": 0, "x": "One radius above the surface is 2R from the center: 800/2² = 200 N."},
 {"t": "g", "q": "A planet has the same radius as Earth but 3 times its mass. What is g at its surface?", "o": ["29.4 m/s²", "3.3 m/s²", "9.8 m/s²", "88 m/s²"], "a": 0, "x": "g = GM/r² ∝ M: 3 × 9.8."},
 {"t": "g", "q": "A planet has Earth's mass but twice its radius. What is g at its surface?", "o": ["2.45 m/s²", "4.9 m/s²", "19.6 m/s²", "39.2 m/s²"], "a": 0, "x": "g ∝ 1/r²: 9.8/4."},
 {"t": "g", "q": "What is the gravitational force between two 1000 kg cars whose centers are 2.0 m apart? (G = 6.67 × 10⁻¹¹ N·m²/kg²)", "o": ["1.7 × 10⁻⁵ N", "3.3 × 10⁻⁵ N", "6.7 × 10⁻⁸ N", "9800 N"], "a": 0, "x": "F = (6.67 × 10⁻¹¹)(1000)(1000)/2.0² = 1.7 × 10⁻⁵ N."},
 {"t": "g", "q": "The speed of a satellite in a circular orbit depends on…", "o": ["the planet's mass and the orbit's radius only", "the satellite's mass", "the satellite's mass and the orbit's radius", "nothing: all satellites move at 7.7 km/s"], "a": 0, "x": "v = √(GM/r): the satellite's mass cancels."},
 {"t": "g", "q": "Satellite B orbits farther from Earth than satellite A. Compared with A, B has…", "o": ["a lower speed and a longer period", "a higher speed and a longer period", "a lower speed and a shorter period", "the same speed and period"], "a": 0, "x": "v = √(GM/r) shrinks with r, and it has farther to go.", "sim": {"type": "orbits"}},
 {"t": "g", "q": "The ISS orbits at r = 6.77 × 10⁶ m from Earth's center (M = 5.97 × 10²⁴ kg). What is its orbital speed?", "o": ["7.7 km/s", "0.77 km/s", "77 km/s", "11 km/s"], "a": 0, "x": "v = √(GM/r) = √((6.67 × 10⁻¹¹)(5.97 × 10²⁴)/(6.77 × 10⁶)) = 7670 m/s."},
]
close(0.4 * 9 / 0.6, 6); close(2 * pi * 2 / 4, 3.14); close((2 * pi * 2 / 4) ** 2 / 2, 4.93)
close(1000 * (g - 144 / 40), 6200); close(math.sqrt(g * 40), 19.8); close(math.sqrt(g * 12), 10.84)
close(60 * (g + 324 / 15), 1884); close(math.sqrt(0.5 * g * 30), 12.12); close(1500 * 400 / 60, 10000); close(400 / 80, 5)

CHAL = [
 {"t": "f", "q": "A 0.20 kg ball on a 1.0 m string swings in a horizontal circle with the string at 30° from vertical (a conical pendulum). What is the tension?", "o": ["2.26 N", "1.96 N", "1.13 N", "3.92 N"], "a": 0, "x": "Vertical: T cos30° = mg → T = 0.20(9.8)/0.866 = 2.26 N. (Then r = 1.0 sin30° = 0.50 m and v = √(gr tan30°) = 1.68 m/s.)", "sim": S({"type": "ucm", "case": "cone", "m": 0.2, "r": 0.5, "ang": 30, "ask": ["T"]})},
 {"t": "f", "q": "A curve of radius 100 m is banked at 15°. At what speed can a car take it with no friction at all?", "o": ["16.2 m/s", "31.3 m/s", "8.1 m/s", "26.2 m/s"], "a": 0, "x": "tanθ = v²/(rg) → v = √(rg tanθ) = √(100 × 9.8 × 0.268) = 16.2 m/s.", "sim": S({"type": "ucm", "case": "bank", "m": 1000, "r": 100, "ang": 15, "ask": ["v"]})},
 {"t": "v", "q": "A 0.50 kg ball on a 0.80 m string moves in a vertical circle. At the bottom its speed is 5.0 m/s. What is the tension there?", "o": ["20.5 N", "15.6 N", "10.7 N", "4.9 N"], "a": 0, "x": "T − mg = mv²/r → T = 0.50(9.8) + 0.50(25/0.80) = 4.9 + 15.6 = 20.5 N.", "sim": S({"type": "ucm", "case": "stringBottom", "m": 0.5, "v": 5, "r": 0.8, "ask": ["T"]})},
 {"t": "v", "q": "A cart starts from rest and rolls without friction into a loop of radius 8.0 m. What's the lowest starting height (above the bottom of the loop) that gets it around the top?", "o": ["20 m", "16 m", "8 m", "12 m"], "a": 0, "x": "At the top, v² ≥ gr. Energy from the start to the top (height 2r): mgh = mg(2r) + ½mv² → h = 2r + r/2 = 2.5r = 20 m. This combines energy with circular motion."},
 {"t": "f", "q": "A rotor ride has radius 3.0 m and the wall has μ<sub>s</sub> = 0.40. What's the minimum speed that keeps riders from sliding down?", "o": ["8.6 m/s", "3.4 m/s", "5.4 m/s", "11.8 m/s"], "a": 0, "x": "f<sub>s</sub> = mg ≤ μ<sub>s</sub>mv²/r → v ≥ √(gr/μ<sub>s</sub>) = √(9.8 × 3.0/0.40) = 8.6 m/s. Mass cancels."},
 {"t": "v", "q": "A string breaks at 30 N. A 0.50 kg ball swings on 1.0 m of it in a vertical circle. What is the fastest it can go through the bottom?", "o": ["7.1 m/s", "7.7 m/s", "5.5 m/s", "10 m/s"], "a": 0, "x": "At the bottom T − mg = mv²/r → v = √((30 − 4.9)(1.0)/0.50) = 7.1 m/s. The bottom is where the string breaks first."},
 {"t": "v", "q": "A Ferris wheel of radius 20 m turns so riders feel weightless at the top. What is its period?", "o": ["9.0 s", "14 s", "4.5 s", "63 s"], "a": 0, "x": "Weightless: v = √(gr) = √196 = 14 m/s. T = 2πr/v = 2π(20)/14 = 9.0 s."},
 {"t": "c", "q": "Two identical coins sit on a turntable, one at r and one at 2r. As the turntable slowly speeds up, which slides first, and why?", "o": ["The outer coin: at the same period it needs twice the friction", "The inner coin: it has less speed", "Both at the same time: they have the same mass", "Neither ever slides"], "a": 0, "x": "Same period: a = 4π²r/T², so the outer coin needs twice the centripetal acceleration (twice the friction) and hits the friction limit first."},
]
CHAL += [
 {"t": "g", "q": "A geostationary satellite orbits once every 24 hours (8.64 × 10⁴ s). Roughly how far from Earth's center is it? (GM for Earth = 3.98 × 10¹⁴ m³/s²)", "o": ["4.2 × 10⁷ m", "6.4 × 10⁶ m", "3.8 × 10⁸ m", "1.2 × 10⁷ m"], "a": 0, "x": "GM/r² = 4π²r/T² → r³ = GMT²/(4π²) = 7.5 × 10²² m³ → r = 4.2 × 10⁷ m (about 36,000 km above the surface)."},
 {"t": "g", "q": "Earth is 81 times as massive as the Moon. Between them, where do their pulls on a spacecraft cancel?", "o": ["90% of the way from Earth to the Moon", "Halfway", "81% of the way", "99% of the way"], "a": 0, "x": "GM<sub>E</sub>/x² = GM<sub>m</sub>/(d − x)² → x/(d − x) = √81 = 9 → x = 0.9d."},
 {"t": "g", "q": "A satellite in a low orbit just above a planet's surface moves at speed v. How fast would it move in a circular orbit at a height of one planet radius above the surface?", "o": ["v/√2", "v/2", "v/4", "v√2"], "a": 0, "x": "v = √(GM/r) and r doubles, so v drops by a factor of √2."},
]
close(0.2 * g / math.cos(math.radians(30)), 2.263); close((3.98e14 * 86400 ** 2 / (4 * pi ** 2)) ** (1 / 3), 4.22e7, 1e6); close(math.sqrt(100 * g * math.tan(math.radians(15))), 16.2)
close(0.5 * g + 0.5 * 25 / 0.8, 20.5); close(math.sqrt(g * 3 / 0.4), 8.57); close(math.sqrt((30 - 4.9) / 0.5), 7.09)
close(2 * pi * 20 / 14, 8.98); close(math.sqrt(g * 20), 14)

EX = {"title": "Unit 4 Practice Test: Circular Motion & Gravitation", "mcqMinutes": 36, "frqMinutes": 25, "tags": {"c": "Circular motion", "f": "Forces & FBDs", "v": "Vertical circles", "g": "Gravitation"},
 "mcq": [
  {"t": "f", "k": "concept", "q": "A car rounds a curve at constant speed. The net force on it points…", "o": ["toward the center of the curve", "forward", "away from the center", "nowhere: it's zero"], "a": 0, "x": "Changing direction needs a net force toward the center."},
  {"t": "c", "k": "calc", "q": "An object goes around a circle of radius 0.40 m once every 0.25 s. What is its speed?", "o": ["10 m/s", "1.6 m/s", "5.0 m/s", "0.10 m/s"], "a": 0, "x": "v = 2π(0.40)/0.25 = 10.05 m/s."},
  {"t": "c", "k": "calc", "q": "For that object (r = 0.40 m, v ≈ 10 m/s), what is the centripetal acceleration?", "o": ["about 250 m/s²", "about 25 m/s²", "about 4 m/s²", "about 100 m/s²"], "a": 0, "x": "a = v²/r = 101/0.40 ≈ 253 m/s²."},
  {"t": "c", "k": "calc", "q": "A 2.0 kg puck on a string moves in a circle of radius 1.5 m on frictionless ice at 3.0 m/s. What is the tension?", "o": ["12 N", "4.0 N", "9.0 N", "6.0 N"], "a": 0, "x": "T = mv²/r = 2.0(9)/1.5 = 12 N."},
  {"t": "c", "k": "concept", "q": "At the same speed, the radius of a curve is cut in half. The centripetal force needed…", "o": ["doubles", "halves", "quadruples", "stays the same"], "a": 0, "x": "F = mv²/r."},
  {"t": "c", "k": "concept", "q": "Two horses on a carousel go around together (same period). One is twice as far from the center. Its centripetal acceleration is…", "o": ["twice as large", "half as large", "four times as large", "the same"], "a": 0, "x": "a = 4π²r/T² with the same T."},
  {"t": "f", "k": "concept", "q": "A car turning on a flat road hits a patch of ice with no friction. The car…", "o": ["continues in a straight line along the tangent", "slides straight outward", "keeps turning on a wider circle", "stops"], "a": 0, "x": "Without friction there's no force toward the center, so it goes straight."},
  {"t": "v", "k": "calc", "q": "At what speed does a driver feel weightless at the top of a hill of radius 25 m?", "o": ["15.7 m/s", "24.5 m/s", "245 m/s", "7.8 m/s"], "a": 0, "x": "F<sub>n</sub> = 0: v = √(gr) = √245 = 15.7 m/s."},
  {"t": "v", "k": "calc", "q": "A 70 kg person rides through a dip of radius 20 m at 10 m/s. What normal force acts on the person?", "o": ["1036 N", "686 N", "350 N", "336 N"], "a": 0, "x": "F<sub>n</sub> = mg + mv²/r = 686 + 70(100/20) = 686 + 350 = 1036 N."},
  {"t": "v", "k": "calc", "q": "A 50 kg rider goes over the top of a loop of radius 9.0 m at 12 m/s. What normal force does the seat exert?", "o": ["310 N", "800 N", "490 N", "1290 N"], "a": 0, "x": "F<sub>n</sub> + mg = mv²/r → F<sub>n</sub> = 50(16) − 490 = 310 N, downward."},
  {"t": "f", "k": "concept", "q": "Which of these is NOT a real force that can provide a centripetal force?", "o": ["Centrifugal force", "Tension", "Static friction", "Gravity"], "a": 0, "x": "Centrifugal force is the outward feeling from inertia, not a force."},
  {"t": "v", "k": "concept", "q": "A ball on a string moves in a vertical circle. Where is the tension greatest?", "o": ["At the bottom", "At the top", "Halfway up on either side", "It's the same everywhere"], "a": 0, "x": "At the bottom T = mg + mv²/r, and the ball is also moving fastest there."},
  {"t": "c", "k": "calc", "q": "What's the top speed for a 1200 kg car on a flat curve of radius 45 m with μ<sub>s</sub> = 0.80?", "o": ["18.8 m/s", "21.0 m/s", "6.0 m/s", "352.8 m/s"], "a": 0, "x": "v = √(μ<sub>s</sub>gr) = √(0.80 × 9.8 × 45) = 18.8 m/s. The mass doesn't matter."},
  {"t": "c", "k": "calc", "q": "A wheel turns at 120 rpm. What is its period?", "o": ["0.50 s", "2.0 s", "120 s", "0.0083 s"], "a": 0, "x": "120 rpm = 2 rev/s, so T = 1/2 = 0.50 s."},
  {"t": "g", "k": "concept", "q": "The distance between two asteroids is cut in half. The gravitational force between them becomes…", "o": ["4 times as large", "2 times as large", "½ as large", "¼ as large"], "a": 0, "x": "F ∝ 1/r²: 1/(½)² = 4."},
  {"t": "g", "k": "calc", "q": "What is g at a distance of 2 Earth radii from Earth's center?", "o": ["2.45 m/s²", "4.9 m/s²", "9.8 m/s²", "19.6 m/s²"], "a": 0, "x": "Twice as far: 9.8/2² = 2.45 m/s²."},
  {"t": "g", "k": "concept", "q": "A 500 kg satellite and a 2000 kg satellite orbit Earth at the same radius. Compared with the light one, the heavy one moves…", "o": ["at the same speed", "twice as fast", "half as fast", "4 times as fast"], "a": 0, "x": "v = √(GM/r) doesn't depend on the satellite's mass."},
  {"t": "f", "k": "concept", "q": "A satellite moves in a circular orbit at constant speed. How much work does gravity do on it during one orbit?", "o": ["Zero", "mgh", "mv²", "It depends on the satellite's mass"], "a": 0, "x": "Gravity points to the center, at 90° to the velocity, so it does no work and the speed doesn't change."},
 ],
 "frq": [
  {"q": "A 0.20 kg ball on a 0.50 m string is whirled in a vertical circle.",
   "parts": [
    {"p": "(a) Describe the free-body diagram of the ball at the top of the circle and at the bottom.", "rubric": [["Top: tension and gravity both point down (toward the center)", 1], ["Bottom: tension up, gravity down; no centripetal or centrifugal arrows", 1]], "answer": "Top: T down and mg down. Bottom: T up and mg down. Only real forces are drawn."},
    {"p": "(b) At the top, the ball moves at 3.0 m/s. Calculate the tension.", "rubric": [["T + mg = mv²/r", 1], ["T = 3.6 − 1.96 = 1.6 N", 1]], "answer": "T = mv²/r − mg = 0.20(9.0/0.50) − 0.20(9.8) = 3.6 − 1.96 = 1.6 N."},
    {"p": "(c) Calculate the minimum speed at the top for the string to stay tight.", "rubric": [["T = 0 so mg = mv²/r", 1], ["v = √(gr) = 2.2 m/s", 1]], "answer": "v<sub>min</sub> = √(gr) = √(9.8 × 0.50) = 2.2 m/s."},
    {"p": "(d) At the bottom, the ball moves at 5.0 m/s. Calculate the tension.", "rubric": [["T − mg = mv²/r", 1], ["T ≈ 12 N", 1]], "answer": "T = mg + mv²/r = 1.96 + 0.20(25/0.50) = 1.96 + 10 = 12 N."},
   ]},
  {"q": "A 1500 kg car rounds a flat, unbanked curve of radius 60 m. The coefficient of static friction between the tires and the road is 0.70.",
   "parts": [
    {"p": "(a) Which force keeps the car on the curve, and which way does it point?", "rubric": [["Static friction", 1], ["Toward the center of the curve", 1]], "answer": "Static friction from the road, pointing toward the center of the curve."},
    {"p": "(b) Calculate the maximum speed the car can have without sliding.", "rubric": [["μ<sub>s</sub>mg = mv²/r", 1], ["v = 20 m/s", 1]], "answer": "v = √(μ<sub>s</sub>gr) = √(0.70 × 9.8 × 60) = 20.3 m/s."},
    {"p": "(c) Convert that speed to km/h.", "rubric": [["× 3.6", 1], ["≈ 73 km/h", 1]], "answer": "20.3 × 3.6 ≈ 73 km/h."},
    {"p": "(d) A heavier truck with the same tires takes the same curve. Is its maximum speed greater than, less than or equal to the car's? Explain.", "rubric": [["Equal", 1], ["Mass cancels: friction and the needed force both grow with m", 1]], "answer": "Equal. The maximum friction μ<sub>s</sub>mg and the needed force mv²/r are both proportional to m, so m cancels."},
   ]},
 ]}
close(2 * pi * 0.4 / 0.25, 10.05); close((2 * pi * 0.4 / 0.25) ** 2 / 0.4, 252.7); close(2 * 9 / 1.5, 12)
close(math.sqrt(g * 25), 15.65); close(70 * g + 70 * 5, 1036); close(50 * 16 - 50 * g, 310); close(math.sqrt(0.8 * g * 45), 18.78)
close(0.2 * 18 - 0.2 * g, 1.64); close(math.sqrt(g * 0.5), 2.21); close(0.2 * g + 0.2 * 50, 11.96); close(math.sqrt(0.7 * g * 60), 20.29)

TAGS = {"c": "Describing circles", "f": "Forces & FBDs", "v": "Vertical circles", "g": "Gravitation & orbits"}
CH = [
 chapter("overview-c5", "Overview", "Overview", [topic("core-c5", "Core ideas", CORE)]),
 chapter("vocab-ch-c5", "Vocabulary & Main Ideas", "Vocabulary", [VOCAB, INERTIA]),
 chapter("accel-ch-c5", "Centripetal Acceleration & Force", "a and F", [ACCEL, FORCE]),
 chapter("fbd-ch-c5", "Free-Body Diagrams", "FBDs", [FBD]),
 chapter("vertical-ch-c5", "Vertical Circles", "Vertical", [VERT]),
 chapter("gravity-ch-c5", "Universal Gravitation", "Gravitation", [LAW, INV, GFIELD]),
 chapter("orbit-ch-c5", "Satellites & Orbits", "Orbits", [ORBIT]),
 chapter("solve-ch-c5", "Solving Problems", "Solving", [SOLVE, MISTAKES]),
 chapter("lab-ch-c5", "Lab", "Lab", [LAB]),
 chapter("review-ch-c5", "Review", "Review", [REVIEW]),
 chapter("practice-c5", "Practice Questions", "Practice", [quiz_section("practice-quiz-c5", "Practice questions", f"{len(PQ)} questions, many with animated free-body diagrams. Click an answer to check it. g = 9.8 m/s².", "quiz-c5", TAGS)]),
 chapter("challenge-c5", "Challenge Questions", "Challenge", [quiz_section("challenge-quiz-c5", "Challenge questions", "Cones, banked curves, strings that break, a loop that mixes energy with circular motion, and orbits.", "quiz-challenge-c5", TAGS)], hard=True),
 chapter("exam-ch-c5", "Practice Test", "Practice Test", [f'<section class="topic" id="exam-box-c5"><h2>Practice test</h2><p class="sub">{len(EX["mcq"])} multiple-choice questions (36 minutes) and 2 free-response questions (25 minutes). No feedback until you submit.</p><div class="exam" data-src="exam-c5"></div></section>']),
]
_B, _P, _R, _C, _XD = extras(4, "c5", U4, TAGS)
CH.insert(1, _B)
_i = next(i for i, c in enumerate(CH) if 'id="practice-c5"' in c)
CH[_i:_i] = [_P, _R, _C]
shuffle(PQ, 501); shuffle(CHAL, 502); shuffle(EX["mcq"], 503)
DATA = {"quiz-c5": PQ, "quiz-challenge-c5": CHAL, "exam-c5": EX}
DATA.update(_XD)
from ti_guide import unit4_phys_calc_chapter
_j = next(i for i, c in enumerate(CH) if 'id="practice-c5"' in c)
CH.insert(_j, unit4_phys_calc_chapter())
HTML = class_page(4, "Circular Motion & Gravity", 'Circular Motion<br><span class="hl">&amp; Gravitation</span>',
  f"Vocabulary, centripetal acceleration, centripetal (net) force and free-body diagrams for every situation in the packet (strings, curves, rotor rides, loops, hills and Ferris wheels), then Newton's law of universal gravitation, g = GM/r² and satellites in orbit. Animated diagrams, worked examples with g = 9.8 m/s², {len(PQ) + len(CHAL)} practice questions and a timed practice test.",
  "Uniform circular motion and universal gravitation for AP Physics 1: centripetal force, free-body diagrams, F = Gm₁m₂/r², g and orbits, with animations and practice.", CH, DATA)
if __name__ == "__main__":
    open("/home/claude/ap-physics-study/courses/ap-physics-1/class-4.html", "w").write(HTML)
    print("class 4 (circular) written:", len(PQ), len(CHAL), len(EX["mcq"]))
