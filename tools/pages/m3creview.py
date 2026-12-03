"""Math 3C Cumulative Semester Review (Units 1, 2, 3A, 3B and 4)."""
from m3c_common import *
from math import sqrt, pi, sin, cos, acos, radians, degrees
TAGS = {"1": "Unit 1: Quadratics", "2": "Unit 2: Circles", "3a": "Unit 3A: Polygons & area", "3b": "Unit 3B: 3D figures", "4": "Unit 4: Triangles"}
U = {"1": "m3c-1.html", "2": "m3c-2.html", "3a": "m3c-3a.html", "3b": "m3c-3b.html", "4": "m3c-4.html"}
# number checks
close(82 / 360 * 34 * pi, 24.33); close(60 / 360 * 225 * pi, 117.81); close(75 / 360 * 24 * pi, 15.71); close(40 / 360 * 81 * pi, 28.27)
close(0.5 * 8 * 11 * sin(radians(40)), 28.28); close(10 * sin(radians(60)) / sin(radians(40)), 13.47)
close(sqrt(49 + 81 - 126 * cos(radians(50))), 7.00); close(degrees(acos(-0.1)), 95.74)
close(degrees(acos(0.28)), 73.74); close(0.5 * 100 * sin(radians(73.74)), 48, 0.02)
assert 8 + 16 + 1 == 25 and 9 + 49 - 42 == 16 and 36 + 64 == 100 and 21 + 4 == 25 and 4 + 25 - 13 == 16

def link(u, ch, text): return f'<a href="{U[u]}#{ch}">{text}</a>'

CORE = f'''<p>The cumulative semester assessment is <b>Wednesday 12/16</b> and covers every Math 3C unit this semester. This page pulls them together: a "which tool do I use?" guide, every problem type from Cumulative Review #2 explained step by step, a one-page formula sheet, then mixed practice and a full timed practice test.</p>
{plain("Cumulative tests feel hard because the problems come mixed up, not because any one skill is new. The real skill is <b>recognizing the problem type</b>. Each one has a short recipe, and once you know which recipe it is you're most of the way there.")}
{mini(("A 6-day plan", "<ol class='steps'><li>Day 1: Unit 1 (quadratics, radicals). Do the Unit 1 practice.</li><li>Day 2: Unit 2 (circles).</li><li>Day 3: Unit 3A and 3B.</li><li>Day 4: Unit 4.</li><li>Day 5: Mixed practice below; redo anything you missed on the unit pages.</li><li>Day 6: Timed practice test. Review the rubric.</li></ol>"), ("Units", f"<ul><li>{link('1', 'overview-m1', 'Unit 1: Quadratics')}</li><li>{link('2', 'overview-m2', 'Unit 2: Circles')}</li><li>{link('3a', 'overview-m3a', 'Unit 3A: Polygons &amp; area')}</li><li>{link('3b', 'overview-m3b', 'Unit 3B: 3D figures')}</li><li>{link('4', 'overview-m4', 'Unit 4: Solving triangles')}</li></ul>"))}'''

WHICH = topic("which-mr", "Which tool do I use?", f'''
{table(["If the problem looks like…", "It's…", "Do this"], [
 ["ax² + bx + c = something, 'solve by factoring'", "Unit 1", "Move everything to one side (= 0), then factor"],
 ["'roots in a + bi form'", "Unit 1", "Quadratic formula (or complete the square); √(negative) = i√"],
 ["√ + √, √ × √", "Unit 1", "Simplify each radical, then combine like radicals or multiply insides"],
 ["|…| = number", "Unit 1", "Isolate, split into two, check"],
 ["x² + y² + Dx + Ey + F = 0, 'center and radius'", "Unit 2", "Complete the square for x and for y"],
 ["'circle with center … containing the point …'", "Unit 2", "r² = (x₁ − h)² + (y₁ − k)²"],
 ["inscribed / central angle, arc in degrees", "Unit 2", "Central = arc; inscribed = ½ arc"],
 ["tangent segment, radius, distance to a point", "Unit 2", "Right angle at the radius: Pythagorean theorem"],
 ["arc length, sector area, shaded sector", "Unit 3A", "θ/360 of 2πr or πr²; use 360 − θ for the big slice"],
 ["regular polygon area", "Unit 3A", "Apothem from a right triangle; A = ½aP"],
 ["volume, surface area, frustum, spun shape, scale factor", "Unit 3B", "Name the solid, then use its formula; k, k², k³"],
 ["non-right triangle", "Unit 4", "Matching side-angle pair → Law of Sines. Otherwise → Law of Cosines"],
])}
''', sub="Spot the type, then use its recipe.")

WALK = topic("walk-mr", "Cumulative Review #2, explained", f'''
<p>Every problem type from the Cumulative Review #2 homework, worked out so you can see <i>how</i> to get each answer, not just what it is.</p>
<h4>Solve by factoring (#1–2)</h4>
{steps("3x² − 18x + 11 = −5x + 7", [
 ("a|3x² − 13x + 4 = 0|s", "Get everything on one side: add 5x and subtract 7 on both sides."),
 ("b|a · c = 12 → −12 and −1|v", "AC method: two numbers that multiply to 12 and add to −13."),
 ("c|3x² − 12x − x + 4|e", "Split the middle."),
 ("d|3x(x − 4) − 1(x − 4)|e", "Factor each pair."),
 ("e|(3x − 1)(x − 4) = 0|e", "Common binomial."),
 ("f|x = 1/3 or x = 4|g", "Set each factor to 0."),
])}
{worked("4x² − 8x + 13 = 10", "Subtract 10: 4x² − 8x + 3 = 0 → (2x − 1)(2x − 3) = 0 → <b>x = 1/2, x = 3/2</b>.")}
<h4>Roots in a + bi form (#3–4)</h4>
{steps("x² + 12x + 61 = 0", [
 ("a|x = (−12 ± √(144 − 244)) / 2|s", "Quadratic formula with a = 1, b = 12, c = 61."),
 ("b|x = (−12 ± √(−100)) / 2|v", "144 − 244 = −100. Negative: complex roots."),
 ("c|x = (−12 ± 10i) / 2|e", "√(−100) = 10i."),
 ("d|x = −6 ± 5i|g", "Divide both parts by 2."),
])}
{box("tip", "Faster: complete the square", "x² + 6x + 13 = 0 → (x + 3)² = −13 + 9 = −4 → x + 3 = ±2i → x = −3 ± 2i.")}
<h4>Center and radius (#5–6)</h4>
{worked("x² + y² + 12x + 20y + 36 = 0", "(x² + 12x + 36) + (y² + 20y + 100) = −36 + 36 + 100 → (x + 6)² + (y + 10)² = 100. <b>Center (−6, −10), radius 10.</b>")}
<h4>Equation from a center and a point (#7–11)</h4>
{worked("Center (6, 3), containing (15, −1)", "r² = (15 − 6)² + (−1 − 3)² = 81 + 16 = 97 → <b>(x − 6)² + (y − 3)² = 97</b>. Don't take the square root; the equation wants r².")}
{worked("Center (0, 3), containing (√60, −6)", "r² = (√60)² + (−6 − 3)² = 60 + 81 = 141 → <b>x² + (y − 3)² = 141</b>. (√60)² is just 60.")}
<h4>Radicals (#12–15)</h4>
{worked("−10√175 + √112", "√175 = √(25 · 7) = 5√7, so −10√175 = −50√7. √112 = √(16 · 7) = 4√7. Total: <b>−46√7</b>.")}
{worked("4√5 · 5√15", "Outsides: 4 · 5 = 20. Insides: √75 = 5√3. 20 · 5√3 = <b>100√3</b>.")}
{worked("6√3 · 10√21", "60√63 = 60 · 3√7 = <b>180√7</b>.")}
<h4>Arcs and sectors (#16–20)</h4>
{howto("do any arc or sector problem", ["Write the fraction θ/360.", "Arc length = fraction × 2πr. Sector area = fraction × πr².", "If they give the arc or area and want the angle or radius, plug in what you know and solve. The π's cancel.", "Check which slice is shaded. Big slice? Use 360 − θ."])}
{worked("AB = 9 and arc BC = 7π. Find ∠BAC.", "θ/360 · 18π = 7π → θ/360 = 7/18 → <b>θ = 140°</b>.")}
{worked("Arc MN = 11π/9, ∠MLN = 110°. Shaded = the big sector.", "110/360 · 2πr = 11π/9 → r = 2. Shaded angle 250°: 250/360 · 4π = <b>25π/9</b>.")}
{worked("NO = 2, shaded sector = 8π/5. Find ∠ONP.", "θ/360 · 4π = 8π/5 → θ/360 = 2/5 → <b>144°</b>.")}
''', sub="How to get every answer on the homework.")

SHEET = topic("sheet-mr", "Formula sheet", f'''
{table(["Unit", "Must know"], [
 ["1", "Vertex form y = a(x − h)² + k; x = (−b ± √(b² − 4ac))/2a; discriminant; i² = −1; simplify radicals; |x| = c → x = ±c; piecewise; domain and range"],
 ["2", "A = πr², C = 2πr; central = arc; inscribed = ½ arc; tangent ⟂ radius; (x − h)² + (y − k)² = r²; complete the square; tangent slope = −1/(radius slope)"],
 ["3A", "SOH CAH TOA; 45-45-90 (x, x, x√2); 30-60-90 (x, x√3, 2x); A = ½aP; arc = θ/360 · 2πr; sector = θ/360 · πr²"],
 ["3B", "V = Bh; V = ⅓Bh; V = 4/3πr³; SA = 4πr²; cone SA = πr² + πrℓ; frustum = big − small; scale k, k², k³"],
 ["4", "Area = ½ab sin C; a/sin A = b/sin B; c² = a² + b² − 2ab cos C; SSA can have 0, 1 or 2 triangles"],
])}
''', sub="Everything on one screen.")

CONCEPT = check([
 q("You see 'x² + y² − 8x + 2y − 8 = 0'. What's the first move?", ["Complete the square for x and for y", "Use the quadratic formula", "Factor", "Take the square root"], 0, "That's a circle in general form.", "2"),
 q("'Solve by factoring: 2x² + 5x + 1 = −2.' What do you do before factoring?", ["Add 2 to both sides so it equals 0", "Divide by 2", "Subtract 5x", "Nothing"], 0, "Factoring only works when one side is 0.", "1"),
 q("The shaded part of a circle is bigger than half. Which angle do you use?", ["360° minus the given angle", "the given angle", "half the given angle", "180°"], 0, "Use the slice that's shaded.", "3a"),
 q("A triangle has sides 5, 7, 9 and no angles given. Which law?", ["Law of Cosines", "Law of Sines", "SOH CAH TOA", "Pythagorean theorem"], 0, "No angle-side pair.", "4"),
 q("A cone's volume vs. a cylinder with the same base and height:", ["⅓", "½", "the same", "3 times"], 0, "Three cones fill it.", "3b"),
 q("What does a negative discriminant tell you?", ["Two complex roots; the graph never touches the x-axis", "One real root", "Two real roots", "No roots at all"], 0, "b² − 4ac < 0.", "1"),
 q("Why is r² (not r) on the right side of a circle equation?", ["It comes from the distance formula squared", "It's a typo", "Because r is negative", "It makes the circle bigger"], 0, "Distance² = (x − h)² + (y − k)².", "2"),
 q("If two similar solids have scale factor 3, their volumes compare…", ["27 : 1", "3 : 1", "9 : 1", "6 : 1"], 0, "k³.", "3b"),
])

PQ = check([
 q("Solve by factoring: 2x² + 5x + 1 = −2.", ["x = −3/2, −1", "x = 3/2, 1", "x = −1/2, −3", "x = −3, −1"], 0, "2x² + 5x + 3 = (2x + 3)(x + 1).", "1"),
 q("Solve by factoring: 2x² − 3x + 5 = 4x + 2.", ["x = 1/2, 3", "x = −1/2, −3", "x = 1, 3/2", "x = 3/2, 2"], 0, "2x² − 7x + 3 = (2x − 1)(x − 3).", "1"),
 q("Roots of x² − 8x + 25 = 0:", ["4 ± 3i", "−4 ± 3i", "4 ± 9i", "8 ± 3i"], 0, "(8 ± √(64 − 100))/2 = (8 ± 6i)/2.", "1"),
 q("Roots of x² + 10x + 34 = 0:", ["−5 ± 3i", "5 ± 3i", "−5 ± 9i", "−10 ± 3i"], 0, "(x + 5)² = −9.", "1"),
 q("Simplify 3√50 − √8.", ["13√2", "15√2", "17√2", "3√42"], 0, "15√2 − 2√2.", "1"),
 q("Simplify 2√6 · 3√10.", ["12√15", "6√60", "5√16", "36√15"], 0, "6√60 = 6 · 2√15.", "1"),
 q("Vertex of y = −3(x + 2)² + 5:", ["(−2, 5)", "(2, 5)", "(−2, −5)", "(5, −2)"], 0, "h = −2, k = 5.", "1"),
 q("Solve |2x − 3| = 7.", ["x = 5 or −2", "x = 5 only", "x = 2 or −5", "x = −2 only"], 0, "2x − 3 = ±7.", "1"),
 q("Center and radius of x² + y² − 8x + 2y − 8 = 0:", ["(4, −1), 5", "(−4, 1), 5", "(4, −1), 25", "(8, −2), 4"], 0, "(x − 4)² + (y + 1)² = 8 + 16 + 1 = 25.", "2"),
 q("Center and radius of x² + y² + 6x − 14y + 42 = 0:", ["(−3, 7), 4", "(3, −7), 4", "(−3, 7), 16", "(−3, 7), √42"], 0, "9 + 49 − 42 = 16.", "2"),
 q("Circle with center (−1, 4) containing (5, −4):", ["(x + 1)² + (y − 4)² = 100", "(x − 1)² + (y + 4)² = 100", "(x + 1)² + (y − 4)² = 10", "(x + 1)² + (y − 4)² = 28"], 0, "36 + 64 = 100.", "2"),
 q("Circle with center (0, −2) containing (√21, 0):", ["x² + (y + 2)² = 25", "x² + (y − 2)² = 25", "x² + (y + 2)² = 5", "x² + (y + 2)² = 17"], 0, "21 + 4 = 25.", "2"),
 q("Circle with radius √45 and center (−3, 1):", ["(x + 3)² + (y − 1)² = 45", "(x − 3)² + (y + 1)² = 45", "(x + 3)² + (y − 1)² = √45", "(x + 3)² + (y − 1)² = 2025"], 0, "r² = 45.", "2"),
 q("An inscribed angle intercepts a 124° arc. The angle is…", ["62°", "124°", "248°", "56°"], 0, "Half.", "2"),
 q("Tangent length from a point 17 from the center of a circle with radius 8:", ["15", "9", "25", "√353"], 0, "8² + t² = 17².", "2"),
 q("Radius 6 and arc length 5π. The central angle is…", ["150°", "75°", "300°", "30°"], 0, "θ/360 · 12π = 5π.", "3a"),
 q("Arc length for 75° in a circle of radius 12:", ["5π ≈ 15.71", "10π ≈ 31.42", "30π ≈ 94.25", "2.5π ≈ 7.85"], 0, "75/360 · 24π.", "3a"),
 q("Sector area for 40° and radius 9 (nearest hundredth):", ["28.27", "6.28", "56.55", "254.47"], 0, "40/360 · 81π = 9π.", "3a"),
 q("Radius 3 and sector area 3π/2. The angle is…", ["60°", "30°", "120°", "90°"], 0, "θ/360 · 9π = 3π/2.", "3a"),
 q("∠ = 135° and its minor arc is 3π. Area of the larger sector?", ["10π", "6π", "16π", "12π"], 0, "135/360 · 2πr = 3π → r = 4; 225/360 · 16π.", "3a"),
 q("30-60-90 with hypotenuse 16. The long leg:", ["8√3", "8", "16√3", "8√2"], 0, "x = 8, long leg x√3.", "3a"),
 q("Regular hexagon with side 4. Area:", ["24√3", "48√3", "12√3", "96"], 0, "Apothem 2√3, P = 24.", "3a"),
 q("Volume of a cone with r = 6 and slant height 10:", ["96π", "120π", "360π", "288π"], 0, "h = 8: ⅓π(36)(8).", "3b"),
 q("Surface area of a sphere with diameter 10:", ["100π", "400π", "500π/3", "25π"], 0, "r = 5: 4π(25).", "3b"),
 q("Similar cylinders with heights 3 and 6. Small volume 20 → large volume:", ["160", "40", "80", "120"], 0, "k = 2, k³ = 8.", "3b"),
 q("A right triangle with legs 5 and 12 spun around the leg of 12 makes a cone with volume…", ["100π", "240π", "300π", "60π"], 0, "r = 5, h = 12: ⅓π(25)(12).", "3b"),
 q("Area of a triangle with sides 8 and 11 and a 40° angle between them (nearest hundredth):", ["28.28", "33.70", "56.57", "44.00"], 0, "½(8)(11) sin 40°.", "4"),
 q("A = 40°, B = 60°, a = 10. Find b.", ["13.47", "7.42", "11.70", "15.56"], 0, "b = 10 sin 60°/sin 40°.", "4"),
 q("a = 7, b = 9, C = 50°. Find c.", ["7.00", "11.40", "8.02", "5.81"], 0, "c² = 49 + 81 − 126 cos 50°.", "4"),
 q("Sides 5, 7, 9. The largest angle is…", ["95.74°", "84.26°", "57.12°", "29.40°"], 0, "cos C = (25 + 49 − 81)/70 = −0.1.", "4"),
])
close(sqrt(49 + 81 - 126 * cos(radians(50))), 7.00)

CHAL = check([
 q("Solve 3x² + 7 = 2x² − 6x − 6 and write the roots in a + bi form.", ["−3 ± 2i", "3 ± 2i", "−3 ± 4i", "−6 ± 2i"], 0, "x² + 6x + 13 = 0 → (x + 3)² = −4.", "1"),
 q("Tangent line to (x − 2)² + (y + 1)² = 25 at (5, 3):", ["y = −3/4x + 27/4", "y = 4/3x − 11/3", "y = −4/3x + 29/3", "y = 3/4x − 3/4"], 0, "Radius slope 4/3 → tangent −3/4: y − 3 = −3/4(x − 5).", "2"),
 q("A square with side 8 has a quarter circle of radius 8 drawn from one corner. Area of the square outside the quarter circle:", ["64 − 16π", "64 − 64π", "64 − 4π", "16π − 64"], 0, "Quarter circle: ¼π(64) = 16π.", "3a"),
 q("A cone r = 6, h = 9 has its top 3 units cut off. The frustum's volume is…", ["104π", "108π", "4π", "96π"], 0, "Small cone r = 2, h = 3: 4π. Big 108π. 108π − 4π.", "3b"),
 q("A = 30°, a = 6, b = 10 (SSA). How many triangles?", ["2", "1", "0", "infinitely many"], 0, "h = 10 sin 30° = 5; 5 < 6 < 10, so two.", "4"),
 q("Two similar spheres have surface areas 36π and 100π. The ratio of their volumes is…", ["27 : 125", "9 : 25", "3 : 5", "36 : 100"], 0, "k² = 9/25 → k = 3/5 → k³.", "3b"),
 q("Find the center of the circle with diameter endpoints (−4, 7) and (2, −1), and its radius.", ["(−1, 3), 5", "(−1, 3), 10", "(3, −4), 5", "(−3, 4), 5"], 0, "Midpoint; half of √(36 + 64).", "2"),
 q("f(x) = 2x − 1 for x < 3 and −x + 8 for x ≥ 3. Solve f(x) = 6.", ["no solution", "x = 2", "x = 3.5", "x = 2 or 3.5"], 0, "First piece: 2x − 1 = 6 → x = 3.5, but that's not < 3. Second piece: −x + 8 = 6 → x = 2, but that's not ≥ 3. Neither works.", "1"),
])
close(108 * pi - 4 * pi, 104 * pi)

EXQ = check([
 q("Solve by factoring: 6x² + x − 2 = 0.", ["x = 1/2, −2/3", "x = −1/2, 2/3", "x = 2, −3", "x = 1/3, −1/2"], 0, "(2x − 1)(3x + 2).", "1", "calc"),
 q("Roots of x² − 4x + 20 = 0:", ["2 ± 4i", "−2 ± 4i", "2 ± 16i", "4 ± 2i"], 0, "(x − 2)² = −16.", "1", "calc"),
 q("Simplify 5√12 + 2√27.", ["16√3", "7√39", "10√3", "13√3"], 0, "10√3 + 6√3.", "1", "calc"),
 q("Simplify 3√14 · 2√7.", ["42√2", "6√98", "6√21", "21√2"], 0, "6√98 = 6 · 7√2.", "1", "calc"),
 q("Range of y = 2(x − 1)² − 4:", ["y ≥ −4", "y ≤ −4", "x ≥ 1", "all reals"], 0, "Opens up from −4.", "1", "concept"),
 q("Center and radius of x² + y² + 4x − 10y + 13 = 0:", ["(−2, 5), 4", "(2, −5), 4", "(−2, 5), 16", "(−2, 5), √13"], 0, "4 + 25 − 13 = 16.", "2", "calc"),
 q("Circle with center (3, −2) containing (−5, 4):", ["(x − 3)² + (y + 2)² = 100", "(x + 3)² + (y − 2)² = 100", "(x − 3)² + (y + 2)² = 10", "(x − 3)² + (y + 2)² = 28"], 0, "64 + 36.", "2", "calc"),
 q("Quadrilateral inscribed in a circle has ∠B = 104°. ∠D =", ["76°", "104°", "52°", "208°"], 0, "Supplementary.", "2", "calc"),
 q("Which line is tangent to x² + y² = 16 at (0, 4)?", ["y = 4", "x = 4", "y = x + 4", "y = −x + 4"], 0, "The radius is vertical, so the tangent is horizontal.", "2", "concept"),
 q("Radius 10, central angle 72°. Arc length:", ["4π", "20π", "2π", "8π"], 0, "72/360 = 1/5 of 20π.", "3a", "calc"),
 q("Radius 4, sector area 6π. Angle:", ["135°", "90°", "270°", "67.5°"], 0, "θ/360 · 16π = 6π → 3/8 of 360.", "3a", "calc"),
 q("45-45-90 with leg 9. Hypotenuse:", ["9√2", "18", "9√3", "4.5√2"], 0, "x√2.", "3a", "concept"),
 q("Regular octagon interior angle:", ["135°", "120°", "144°", "1080°"], 0, "6 · 180/8.", "3a", "calc"),
 q("Volume of a square pyramid with base 6 and height 10:", ["120", "360", "180", "60"], 0, "⅓(36)(10).", "3b", "calc"),
 q("Volume of a hemisphere with r = 6:", ["144π", "288π", "72π", "48π"], 0, "½ · 4/3π(216).", "3b", "calc"),
 q("Two similar prisms: areas 16 and 25. Volume ratio:", ["64 : 125", "16 : 25", "4 : 5", "256 : 625"], 0, "k = 4/5.", "3b", "calc"),
 q("A 3 × 7 rectangle spun around its side of length 7:", ["63π", "147π", "21π", "42π"], 0, "Cylinder r = 3, h = 7.", "3b", "calc"),
 q("Area of a triangle with sides 10 and 14 and an included angle of 30°:", ["35", "70", "60.62", "140"], 0, "½(10)(14)(½).", "4", "calc"),
 q("A = 50°, B = 70°, c = 12. First step?", ["C = 60°, then the Law of Sines", "Law of Cosines", "SOH CAH TOA", "Area formula"], 0, "AAS/ASA: find the third angle first.", "4", "concept"),
 q("a = 8, b = 5, C = 60°. c =", ["7", "9.43", "√89", "6.24"], 0, "c² = 64 + 25 − 80(½) = 49.", "4", "calc"),
 q("Sides 10, 10, 12. The angle between the 10s:", ["73.74°", "53.13°", "106.26°", "36.87°"], 0, "cos = (100 + 100 − 144)/200 = 0.28.", "4", "calc"),
 q("A = 40°, a = 12, b = 9 (SSA). How many triangles?", ["1", "2", "0", "infinitely many"], 0, "a > b, so only one.", "4", "concept"),
])

FRQS = [
 {"q": "A circle has equation x² + y² + 4x − 10y + 13 = 0.", "parts": [
  {"p": "(a) Complete the square. Give the center and radius.", "rubric": [["(x + 2)² + (y − 5)² = 16", 1], ["Center (−2, 5), r = 4", 1]], "answer": "(x² + 4x + 4) + (y² − 10y + 25) = −13 + 4 + 25 = 16. Center (−2, 5), r = 4."},
  {"p": "(b) A 45° sector is cut from the circle. Find its arc length and area (exact).", "rubric": [["Arc = 45/360 · 8π = π", 1], ["Area = 45/360 · 16π = 2π", 1]], "answer": "Arc π ≈ 3.14; area 2π ≈ 6.28."},
  {"p": "(c) Write the tangent line at (2, 5). Explain.", "rubric": [["The radius from (−2, 5) to (2, 5) is horizontal", 1], ["So the tangent is vertical: x = 2", 1]], "answer": "The radius is horizontal, the tangent is perpendicular: x = 2."},
 ]},
 {"q": "A cone has radius 6 cm and slant height 10 cm.", "parts": [
  {"p": "(a) Find its height, volume and surface area (exact).", "rubric": [["h = 8", 1], ["V = 96π", 1], ["SA = 36π + 60π = 96π", 1]], "answer": "h = √(100 − 36) = 8. V = ⅓π(36)(8) = 96π. SA = π(36) + π(6)(10) = 96π."},
  {"p": "(b) Slice it down the middle. The cross-section is a triangle with sides 10, 10 and 12. Use the Law of Cosines to find the angle at the tip.", "rubric": [["cos θ = (100 + 100 − 144)/200 = 0.28", 1], ["θ ≈ 73.74°", 1]], "answer": "θ = cos⁻¹(0.28) ≈ 73.74°."},
  {"p": "(c) Find the cross-section's area two ways and show they agree.", "rubric": [["½ · 12 · 8 = 48", 1], ["½ · 10 · 10 · sin 73.74° ≈ 48", 1]], "answer": "½bh = 48; ½ab sin C = 50 sin 73.74° ≈ 48.00."},
 ]},
]

CH = [
 chapter("overview-mr", "Overview", "Overview", [topic("core-mr", "Cumulative review: start here", CORE)]),
 chapter("which-ch-mr", "Which Tool?", "Which tool", [WHICH]),
 chapter("walk-ch-mr", "Review #2 Explained", "Review #2", [WALK]),
 chapter("sheet-ch-mr", "Formula Sheet", "Formulas", [SHEET]),
]
from ti_guide import final_chapter
CH.append(final_chapter())
build_m3c("m3c-review", None, "Cumulative Review", 'Semester<br><span class="hl">Cumulative Review</span>',
  f"Everything for the 12/16 cumulative: which tool to use, every Cumulative Review #2 problem type worked out, a formula sheet, {len(CONCEPT)} concept checks, {len(PQ) + len(CHAL)} mixed practice questions and a full timed practice test.",
  "Math 3C cumulative semester review: quadratics, radicals, circles, polygons and sectors, 3D figures and triangle laws, with mixed practice and a practice test.",
  CH, PQ, CHAL, EXQ, FRQS, TAGS, minutes=(40, 25), calc_note="Calculator in degree mode. ", concept=CONCEPT,
  name="Math 3C Cumulative Review", kicker="Math 3C · Semester review")
