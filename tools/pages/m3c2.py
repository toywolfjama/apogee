"""Math 3C Unit 2: Circles."""
from m3c_common import *
from math import sqrt, pi
TAGS = {"p": "Parts & measure", "a": "Angles & arcs", "t": "Tangents", "e": "Circle equations", "l": "Tangent lines"}
close(25 * pi, 78.54); close(10 * pi, 31.42); close(2 * sqrt(5), 4.47); close(sqrt(27), 5.20)
# completing-the-square checks
assert 6**2 + 10**2 - 36 == 100 and 5**2 + 7**2 - 25 == 49 and 3**2 + 2**2 + 12 == 25 and 2**2 + 3**2 + 12 == 25
assert (2 + 10)**2 + (5 - 21)**2 == 400 and 40 + (11 - 8)**2 == 49 and 60 + 81 == 141 and 81 + 16 == 97
assert (4 - 1)**2 + (6 - 2)**2 == 25 and (5 - 2)**2 + (1 + 3)**2 == 25

PARTS_SVG = '''<svg viewBox="0 0 420 260" class="kgraph" role="img" aria-label="A circle labeled with center, radius, diameter, chord, tangent and secant" style="max-width:520px;width:100%;display:block;margin:10px auto">
<circle cx="190" cy="130" r="100" fill="none" stroke="#0F2A5F" stroke-width="2"/>
<line x1="90" y1="130" x2="290" y2="130" stroke="#2563EB" stroke-width="3"/><text x="150" y="150" fill="#2563EB" font-size="13" font-weight="700">diameter</text>
<line x1="190" y1="130" x2="261" y2="59" stroke="#EA580C" stroke-width="3"/><text x="232" y="108" fill="#EA580C" font-size="13" font-weight="700">radius</text>
<line x1="110" y1="190" x2="250" y2="210" stroke="#7C3AED" stroke-width="3"/><text x="150" y="222" fill="#7C3AED" font-size="13" font-weight="700">chord</text>
<line x1="290" y1="20" x2="290" y2="240" stroke="#059669" stroke-width="2.5"/><text x="296" y="40" fill="#059669" font-size="13" font-weight="700">tangent</text>
<line x1="40" y1="40" x2="250" y2="250" stroke="#DC2626" stroke-width="2" stroke-dasharray="6 4"/><text x="30" y="32" fill="#DC2626" font-size="13" font-weight="700">secant</text>
<circle cx="190" cy="130" r="4" fill="#0F2A5F"/><text x="176" y="122" fill="#0F2A5F" font-size="13" font-weight="700">O</text>
<circle cx="290" cy="130" r="4" fill="#059669"/><text x="300" y="150" fill="#059669" font-size="12">point of tangency</text>
</svg>'''

CORE = f'''<p>This unit is everything about circles: their parts, how big they are, the angles inside them, lines that just touch them, and how to write and graph a circle on the coordinate plane.</p>
{eq("A = πr² &nbsp;&nbsp; C = 2πr &nbsp;&nbsp; (x − h)² + (y − k)² = r²")}
{plain("Almost every circle problem comes down to one fact: every point on a circle is the same distance (the radius) from the center. The equation of a circle is just the distance formula saying that. Tangent problems use it too: a radius to a tangent point makes a right angle, so the Pythagorean theorem shows up everywhere.")}
{mini(("Learning targets", "<ul><li>Name the parts of a circle; find area and circumference.</li><li>Use central angles, inscribed angles and arcs.</li><li>Use tangent properties.</li><li>Write and graph the equation of a circle (no calculator), including completing the square.</li><li>Write the equation of a tangent line.</li><li>Give exact and approximate answers.</li></ul>"), ("Big formulas", "<ul><li>Central angle = its arc</li><li>Inscribed angle = ½ its arc</li><li>Tangent ⟂ radius</li><li>Two tangents from one point are equal</li><li>Tangent slope = negative reciprocal of the radius slope</li></ul>"))}'''

PARTS = topic("parts-m2", "Parts of a circle, area and circumference", f'''
{PARTS_SVG}
{table(["Part", "What it is"], [["Radius", "center to the circle"], ["Diameter", "chord through the center; d = 2r"], ["Chord", "segment with both ends on the circle"], ["Secant", "line that cuts through the circle at 2 points"], ["Tangent", "line that touches the circle at exactly 1 point"], ["Arc", "piece of the circle. Minor arc &lt; 180°, major arc &gt; 180°, semicircle = 180°"], ["Sector", "pizza slice: two radii and the arc between them"]])}
{howto("find area or circumference", ["Get the <b>radius</b>. If they give the diameter, halve it.", "Area: A = πr². Circumference: C = 2πr (or πd).", "Exact answer: leave π in (25π). Approximate: multiply it out at the very end (78.54)."])}
{worked("A circle has radius 5. Find the exact and approximate area and circumference.", "A = π(5)² = <b>25π ≈ 78.54</b>. C = 2π(5) = <b>10π ≈ 31.42</b>.")}
{worked("Going backwards: C = 18π. Find the area.", "2πr = 18π → r = 9. A = π(9)² = <b>81π</b>.")}
{worked("A = 50π. Find the radius.", "πr² = 50π → r² = 50 → r = √50 = <b>5√2 ≈ 7.07</b>.")}
{trap("Using the diameter in A = πr². A circle with diameter 12 has area 36π, not 144π.")}
''', pill=("p", "Parts"), sub="Vocabulary, A = πr², C = 2πr.")

ANGLES = topic("angles-m2", "Central angles, inscribed angles and arcs", f'''
{plain("An arc is measured in degrees by how far it turns around the center. A central angle sits at the center, so it matches its arc exactly. An inscribed angle sits out on the circle, farther away, so it only 'sees' half as much: it's half of its arc.")}
{lab(type="arc", arc=100, r=240)}
{table(["Angle", "Vertex", "Rule"], [["Central angle", "at the center", "= its arc"], ["Inscribed angle", "on the circle", "= ½ its arc"], ["Tangent–chord angle", "on the circle, one side tangent", "= ½ its arc"], ["Inscribed in a semicircle", "on the circle, sides go to the ends of a diameter", "= 90°"], ["Opposite angles of an inscribed quadrilateral", "", "add to 180°"]])}
{howto("solve an arc or angle problem", ["Find the arc the angle 'opens up to' (its intercepted arc).", "Is the vertex at the center? Angle = arc. On the circle? Angle = ½ arc.", "Remember the whole circle is 360° and a semicircle is 180°."])}
{worked("An inscribed angle intercepts an arc of 110°. Find the angle.", "½(110°) = <b>55°</b>.")}
{worked("An inscribed angle is 38°. Find its arc.", "Double it: <b>76°</b>.")}
{worked("Quadrilateral ABCD is inscribed in a circle and ∠A = 70°. Find ∠C.", "Opposite angles add to 180°: ∠C = <b>110°</b>.")}
{worked("Algebra: an inscribed angle is (3x − 5)° and its arc is (4x + 20)°. Find x.", "Arc = 2 × angle: 4x + 20 = 2(3x − 5) → 4x + 20 = 6x − 10 → x = 15. Angle 40°, arc 80°.")}
{box("tip", "Arc measure vs. arc length", "Arc measure is in degrees (how much it turns). Arc length is a distance (how long it is if you straightened it). Arc length and sector area are in Unit 3A, and on the cumulative review.")}
''', pill=("a", "Angles"), sub="Central = arc; inscribed = half the arc.")

TAN = topic("tan-m2", "Tangent properties", f'''
{plain("A tangent just kisses the circle. The radius drawn to that point always hits it at a perfect right angle. So any picture with a radius, a tangent and a line to the center is a right triangle, and you can use a² + b² = c².")}
<svg viewBox="0 0 300 200" class="kgraph" role="img" aria-label="Tangent segment from an outside point P meets the radius at a right angle" style="max-width:420px;width:100%;display:block;margin:10px auto">
<circle cx="120" cy="120" r="80" fill="none" stroke="#0F2A5F" stroke-width="2"/>
<line x1="120" y1="120" x2="168" y2="56" stroke="#EA580C" stroke-width="3"/><text x="112" y="84" fill="#EA580C" font-size="13" font-weight="700">r = 6</text>
<line x1="168" y1="56" x2="253.3" y2="120" stroke="#059669" stroke-width="3"/><text x="214" y="76" fill="#059669" font-size="13" font-weight="700">t = ?</text>
<line x1="120" y1="120" x2="253.3" y2="120" stroke="#2563EB" stroke-width="2.5" stroke-dasharray="6 4"/><text x="180" y="138" fill="#2563EB" font-size="13" font-weight="700">10</text>
<path d="M 176 62 L 170 70 L 162 64" fill="none" stroke="#0F2A5F" stroke-width="1.5"/>
<circle cx="120" cy="120" r="4" fill="#0F2A5F"/><circle cx="253.3" cy="120" r="4" fill="#0F2A5F"/><text x="260" y="124" font-size="13" font-weight="700" fill="#0F2A5F">P</text>
</svg>
{howto("solve a tangent problem", ["Draw the radius to the point of tangency. Mark the right angle.", "The segment from the center to the outside point is the <b>hypotenuse</b>.", "Use a² + b² = c² to find the missing side."])}
{worked("Radius 6, and the outside point is 10 from the center. Find the tangent length.", "6² + t² = 10² → t² = 64 → t = <b>8</b>.")}
{worked("Is the line tangent? Radius 5, segment 12, distance to center 13.", "5² + 12² = 169 = 13². It's a right angle, so <b>yes</b>, it's tangent.")}
<p><b>Two tangents from the same outside point are equal.</b> (Think of an ice cream cone: both sides of the cone are the same length.)</p>
{worked("PA and PB are tangent to the circle. PA = 3x + 2 and PB = 5x − 6. Find PA.", "3x + 2 = 5x − 6 → x = 4 → PA = <b>14</b>.")}
''', pill=("t", "Tangents"), sub="Tangent ⟂ radius; two tangents from a point are equal.")

EQN = topic("eqn-m2", "Equation of a circle and graphing it", f'''
{plain("(x − h)² + (y − k)² = r² is the distance formula in disguise: it says every point (x, y) is exactly r away from the center (h, k). Same sign flip as vertex form: (x − 3) means the center is at x = <b>+3</b>.")}
{eq("(x − h)² + (y − k)² = r² &nbsp;&nbsp; center (h, k), radius r")}
{lab(title="Circle equation", sub="Change the center and radius and watch the equation.", h=540, x=[-8, 8], y=[-6, 6], gx=1, gy=1, params={"r": [0.5, 5, 0.5, 3, "r"], "h": [-4, 4, 0.5, 1, "h"], "k": [-3, 3, 0.5, -1, "k"]}, fns=[fn("k+sqrt(r^2-(x-h)^2)", "(x − h)² + (y − k)² = r²"), dict(e="k-sqrt(r^2-(x-h)^2)", c="#2563EB", hide=True)], dots=[["h", "k", "center ({h}, {k})", "#EA580C"]], read=[["r² =", "r^2"]])}
{howto("graph a circle with no calculator", ["Read the center (h, k). Flip the signs you see inside the parentheses.", "r = √(right side). If the right side is 20, r = √20 = 2√5 ≈ 4.5.", "From the center, count r right, left, up and down. Plot those 4 points.", "Sketch a round circle through them."])}
<h4>Writing the equation</h4>
{howto("write the equation from a center and a point", ["Plug the center into (x − h)² + (y − k)²", "Find r² = (x₁ − h)² + (y₁ − k)² using the point. (You don't need r itself, just r².)", "Write it: (x − h)² + (y − k)² = r²."])}
{worked("Center (2, 5), passes through (−10, 21).", "r² = (−10 − 2)² + (21 − 5)² = 144 + 256 = 400. Equation: <b>(x − 2)² + (y − 5)² = 400</b>.")}
{worked("Center (0, 8), passes through (√40, 11).", "r² = (√40)² + (11 − 8)² = 40 + 9 = 49. Equation: <b>x² + (y − 8)² = 49</b>.")}
{worked("Radius √27, center (2, 4).", "r² = 27: <b>(x − 2)² + (y − 4)² = 27</b>.")}
<h4>Completing the square (standard form)</h4>
{plain("When the equation is all multiplied out, like x² + y² − 6x + 4y − 12 = 0, you can't see the center. Completing the square packs it back into (x − h)² form. The trick: half of the x-coefficient, squared, is the number that makes a perfect square.")}
{steps("x² + y² − 6x + 4y − 12 = 0", [
 ("a|x² − 6x + ___|s  b|+ y² + 4y + ___|v  c|= 12|e", "Group the x's, group the y's, move the plain number to the right."),
 ("a|x² − 6x + 9|s  b|+ y² + 4y + 4|v  c|= 12 + 9 + 4|e", "Half of −6 is −3, squared is 9. Half of 4 is 2, squared is 4. Add both to BOTH sides."),
 ("a|(x − 3)²|s  b|+ (y + 2)²|v  c|= 25|e", "Factor each group into a perfect square."),
 ("d|center (3, −2), r = 5|g", "Flip the signs for the center; r = √25."),
])}
{worked("x² + y² + 12x + 20y + 36 = 0", "(x² + 12x + 36) + (y² + 20y + 100) = −36 + 36 + 100 → (x + 6)² + (y + 10)² = 100. <b>Center (−6, −10), radius 10.</b>")}
{worked("x² + y² − 10x + 14y + 25 = 0", "(x − 5)² + (y + 7)² = −25 + 25 + 49 = 49. <b>Center (5, −7), radius 7.</b>")}
{trap("Forgetting to add the 'completing' numbers to the right side too. Whatever you add on the left, add on the right.")}
''', pill=("e", "Equations"), sub="Center-radius form, from a point, and completing the square.")

TLINE = topic("tline-m2", "Equation of a tangent line", f'''
{plain("The tangent line is perpendicular to the radius at the point where it touches. Perpendicular lines have negative reciprocal slopes. So: find the radius slope, flip it and change the sign, then write the line through the point.")}
{lab(title="Tangent line lab", sub="Move the point around the circle. The tangent slope is always the negative reciprocal of the radius slope.", h=540, x=[-7, 9], y=[-4, 8], gx=1, gy=1, params={"t": [15, 345, 10, 55, "angle°"], "r": [2, 5, 0.5, 5, "r"]}, fns=[fn("2+sqrt(r^2-(x-1)^2)", "circle, center (1, 2)"), dict(e="2-sqrt(r^2-(x-1)^2)", c="#2563EB", hide=True), fn("2+r*sin(t*pi/180)-(cos(t*pi/180)/sin(t*pi/180))*(x-1-r*cos(t*pi/180))", "tangent line", c="#059669"), fn("2+tan(t*pi/180)*(x-1)", "radius", c="#EA580C", dash=True, dom=["1+r*cos(t*pi/180)*(1-sign(cos(t*pi/180)))/2", "1+r*cos(t*pi/180)*(1+sign(cos(t*pi/180)))/2"])], dots=[["1", "2", "center", "#0F2A5F"], ["1+r*cos(t*pi/180)", "2+r*sin(t*pi/180)", "", "#059669"]], read=[["radius slope =", "tan(t*pi/180)"], ["tangent slope =", "-1/tan(t*pi/180)"]])}
{steps("Tangent to (x − 1)² + (y − 2)² = 25 at (4, 6)", [
 ("a|center (1, 2)|s", "Read the center."),
 ("b|radius slope = (6 − 2)/(4 − 1) = 4/3|v", "Slope from the center to the point."),
 ("c|tangent slope = −3/4|e", "Negative reciprocal: flip it, change the sign."),
 ("d|y − 6 = −3/4 (x − 4)|e", "Point-slope form through (4, 6)."),
 ("e|y = −3/4 x + 9|g", "Simplify: −3/4 · −4 = +3, and 3 + 6 = 9."),
])}
{howto("write a tangent line", ["Find the center.", "Slope of the radius = (y − k)/(x − h), from the center to the point.", "Tangent slope = −1 ÷ (radius slope).", "Use y − y₁ = m(x − x₁) with the point of tangency. Simplify if they want y = mx + b."])}
{box("tip", "Special cases", "If the radius is horizontal, the tangent is vertical (x = number). If the radius is vertical, the tangent is horizontal (y = number).")}
''', pill=("l", "Tangent lines"), sub="Radius slope → negative reciprocal → point-slope.")

EXACT = topic("exact-m2", "Exact and approximate answers", f'''
{table(["Exact", "Approximate", "When"], [["25π", "78.54", "areas and circumferences"], ["2√5", "4.47", "radii from r² = 20"], ["14π/3", "14.66", "arc lengths"]])}
{howto("get both", ["Do all the work with π and radicals kept as symbols.", "Simplify the exact answer (5√2, not √50).", "Only at the end, type it into the calculator and round as asked (usually hundredths)."])}
{trap("Rounding in the middle of a problem. If you round r to 4.5 and then square it, your area will be off.")}
''', sub="Keep π and radicals until the very end.")

REVIEW = topic("review-m2", "Review sheet", f'''
{table(["Topic", "Remember"], [["Area / circumference", "A = πr², C = 2πr; use the radius"], ["Central angle", "= its arc"], ["Inscribed angle", "= ½ its arc; in a semicircle = 90°"], ["Inscribed quadrilateral", "opposite angles add to 180°"], ["Tangent", "⟂ radius; two tangents from one point are equal"], ["Circle equation", "(x − h)² + (y − k)² = r²; flip the signs for the center"], ["Completing the square", "(half the coefficient)², added to both sides"], ["Tangent line", "slope = negative reciprocal of the radius slope"], ["Exact vs approximate", "keep π and √ until the end"]])}
''', sub="The whole unit on one screen.")

PQ = check([
 q("Find the area of a circle with diameter 12.", ["36π", "144π", "12π", "24π"], 0, "r = 6, so A = 36π.", "p"),
 q("Find the circumference of a circle with radius 7, to the nearest hundredth.", ["43.98", "153.94", "21.99", "49.00"], 0, "2π(7) = 14π ≈ 43.98.", "p"),
 q("A circle has circumference 18π. What is its area?", ["81π", "324π", "18π", "36π"], 0, "r = 9, A = 81π.", "p"),
 q("A circle has area 50π. What is its exact radius?", ["5√2", "25", "√25", "10√5"], 0, "r² = 50 → r = 5√2.", "p"),
 q("A line that touches a circle at exactly one point is a…", ["tangent", "secant", "chord", "diameter"], 0, "A secant hits it twice; a chord is a segment inside.", "p"),
 q("A central angle measures 110°. What is its arc?", ["110°", "55°", "220°", "70°"], 0, "Central angle = its arc.", "a"),
 q("An inscribed angle intercepts a 110° arc. What is the angle?", ["55°", "110°", "220°", "70°"], 0, "Half the arc.", "a"),
 q("An inscribed angle measures 38°. What is its intercepted arc?", ["76°", "19°", "38°", "142°"], 0, "Double it.", "a"),
 q("A triangle is inscribed in a circle with one side a diameter. The angle opposite the diameter is…", ["90°", "180°", "60°", "45°"], 0, "It intercepts a semicircle (180°), and half of 180° is 90°.", "a"),
 q("Quadrilateral ABCD is inscribed in a circle. ∠A = 70°. Find ∠C.", ["110°", "70°", "140°", "20°"], 0, "Opposite angles add to 180°.", "a"),
 q("Two inscribed angles intercept the same arc. One is 40°. The other is…", ["40°", "80°", "20°", "140°"], 0, "Same arc, same inscribed angle.", "a"),
 q("A radius is 6 and an outside point is 10 from the center. How long is the tangent segment?", ["8", "4", "√136", "16"], 0, "6² + t² = 10².", "t"),
 q("PA and PB are tangents from P. PA = 3x + 2 and PB = 5x − 6. Find PA.", ["14", "4", "26", "8"], 0, "Set equal: x = 4.", "t"),
 q("Radius 5, segment 12, distance from center to the outside point 13. Is the segment tangent?", ["Yes, because 5² + 12² = 13²", "No, because 5 + 12 ≠ 13", "Yes, because 13 > 12", "Can't tell"], 0, "A right angle at the radius means tangent.", "t"),
 q("What are the center and radius of (x − 3)² + (y + 2)² = 25?", ["(3, −2), 5", "(−3, 2), 5", "(3, −2), 25", "(3, 2), 5"], 0, "Flip the signs; r = √25.", "e"),
 q("What are the center and radius of (x + 1)² + y² = 20?", ["(−1, 0), 2√5", "(1, 0), 2√5", "(−1, 0), 20", "(−1, 0), 10"], 0, "r = √20 = 2√5.", "e"),
 q("Write the circle with center (2, 5) through (−10, 21).", ["(x − 2)² + (y − 5)² = 400", "(x − 2)² + (y − 5)² = 20", "(x + 2)² + (y + 5)² = 400", "(x − 2)² + (y − 5)² = 28"], 0, "r² = 12² + 16² = 400.", "e"),
 q("Write the circle with center (0, 8) through (√40, 11).", ["x² + (y − 8)² = 49", "x² + (y − 8)² = 7", "x² + (y + 8)² = 49", "x² + (y − 8)² = 43"], 0, "r² = 40 + 9 = 49.", "e"),
 q("Find the center and radius of x² + y² + 12x + 20y + 36 = 0.", ["(−6, −10), 10", "(6, 10), 10", "(−6, −10), 100", "(−12, −20), 6"], 0, "(x + 6)² + (y + 10)² = 100.", "e"),
 q("Find the center and radius of x² + y² − 10x + 14y + 25 = 0.", ["(5, −7), 7", "(−5, 7), 7", "(5, −7), 49", "(10, −14), 5"], 0, "(x − 5)² + (y + 7)² = 49.", "e"),
 q("Write the circle with radius √27 and center (2, 4).", ["(x − 2)² + (y − 4)² = 27", "(x − 2)² + (y − 4)² = √27", "(x + 2)² + (y + 4)² = 27", "(x − 2)² + (y − 4)² = 729"], 0, "r² = 27.", "e"),
 q("Find the tangent line to (x − 1)² + (y − 2)² = 25 at (4, 6).", ["y = −3/4x + 9", "y = 4/3x + 2/3", "y = −4/3x + 34/3", "y = 3/4x + 3"], 0, "Radius slope 4/3, tangent slope −3/4, through (4, 6).", "l"),
 q("The radius to a point of tangency has slope 2/5. What is the slope of the tangent line?", ["−5/2", "5/2", "−2/5", "2/5"], 0, "Negative reciprocal.", "l"),
 q("What is the exact circumference of a circle with radius 4?", ["8π", "16π", "25.13", "4π"], 0, "2π(4) = 8π. 25.13 is the approximate answer.", "p"),
])

CHAL = check([
 q("Find the center and radius of x² + y² + 8x − 6y = 0.", ["(−4, 3), 5", "(4, −3), 5", "(−4, 3), 25", "(−8, 6), 0"], 0, "(x + 4)² + (y − 3)² = 16 + 9 = 25.", "e"),
 q("Find the tangent line to x² + y² = 25 at (3, −4).", ["y = 3/4x − 25/4", "y = −4/3x", "y = −3/4x − 7/4", "y = 4/3x − 8"], 0, "Radius slope −4/3, tangent 3/4: y + 4 = 3/4(x − 3).", "l"),
 q("A circle is inscribed in a triangle. The tangent lengths from the three corners are 5, 7 and 4. What is the triangle's perimeter?", ["32", "16", "28", "36"], 0, "Each tangent length shows up twice: 2(5 + 7 + 4).", "t"),
 q("An inscribed angle is (3x − 5)° and its arc is (4x + 20)°. Find the angle.", ["40°", "80°", "15°", "35°"], 0, "4x + 20 = 2(3x − 5) → x = 15.", "a"),
 q("Is (5, 1) inside, on or outside (x − 2)² + (y + 3)² = 25?", ["on", "inside", "outside", "can't tell"], 0, "9 + 16 = 25, exactly r².", "e"),
 q("A diameter has endpoints (−3, 4) and (5, −2). Write the circle.", ["(x − 1)² + (y − 1)² = 25", "(x − 1)² + (y − 1)² = 100", "(x + 1)² + (y + 1)² = 25", "(x − 4)² + (y − 3)² = 25"], 0, "Center = midpoint (1, 1); diameter = √(64 + 36) = 10, so r = 5.", "e"),
])

EXQ = check([
 q("A circle has diameter 20. Its area is…", ["100π", "400π", "20π", "40π"], 0, "r = 10.", "p", "calc"),
 q("Which describes a chord?", ["A segment with both endpoints on the circle", "A line touching the circle once", "A segment from the center to the circle", "A line through the circle twice"], 0, "That's the definition.", "p", "concept"),
 q("An inscribed angle intercepts a 150° arc. Find the angle.", ["75°", "150°", "300°", "30°"], 0, "Half.", "a", "calc"),
 q("Quadrilateral PQRS is inscribed in a circle; ∠Q = 95°. Find ∠S.", ["85°", "95°", "190°", "5°"], 0, "180 − 95.", "a", "calc"),
 q("Radius 9, tangent segment 12. How far is the outside point from the center?", ["15", "21", "√63", "3"], 0, "81 + 144 = 225.", "t", "calc"),
 q("The center and radius of (x + 4)² + (y − 1)² = 49 are…", ["(−4, 1), 7", "(4, −1), 7", "(−4, 1), 49", "(4, 1), 7"], 0, "Flip signs; √49.", "e", "concept"),
 q("Write the circle with center (6, 3) through (15, −1).", ["(x − 6)² + (y − 3)² = 97", "(x − 6)² + (y − 3)² = 13", "(x + 6)² + (y + 3)² = 97", "(x − 6)² + (y − 3)² = 65"], 0, "81 + 16 = 97.", "e", "calc"),
 q("Write the circle with center (0, 3) through (√60, −6).", ["x² + (y − 3)² = 141", "x² + (y − 3)² = 69", "x² + (y + 3)² = 141", "x² + (y − 3)² = 51"], 0, "60 + 81 = 141.", "e", "calc"),
 q("Find the center and radius of x² + y² − 4x + 10y + 13 = 0.", ["(2, −5), 4", "(−2, 5), 4", "(2, −5), 16", "(2, −5), √13"], 0, "(x − 2)² + (y + 5)² = −13 + 4 + 25 = 16.", "e", "calc"),
 q("The radius to a point has slope −3. The tangent slope is…", ["1/3", "3", "−1/3", "−3"], 0, "Negative reciprocal of −3.", "l", "concept"),
 q("Tangent to (x − 2)² + (y − 1)² = 10 at (5, 2):", ["y = −3x + 17", "y = 1/3x + 1/3", "y = 3x − 13", "y = −1/3x + 11/3"], 0, "Radius slope 1/3 → tangent −3; y − 2 = −3(x − 5).", "l", "calc"),
 q("Which is the exact area of a circle with r² = 20?", ["20π", "62.83", "2√5π", "400π"], 0, "A = πr² = 20π; 62.83 is approximate.", "p", "concept"),
])
assert (5 - 2)**2 + (2 - 1)**2 == 10 and 2**2 + 5**2 - 13 == 16

FRQS = [
 {"q": "A circle has equation x² + y² − 4x + 6y − 12 = 0.", "parts": [
  {"p": "(a) Complete the square to find the center and radius.", "rubric": [["(x − 2)² + (y + 3)² = 25", 1], ["Center (2, −3), radius 5", 1]], "answer": "(x² − 4x + 4) + (y² + 6y + 9) = 12 + 4 + 9 → (x − 2)² + (y + 3)² = 25. Center (2, −3), r = 5."},
  {"p": "(b) Show that (5, 1) is on the circle.", "rubric": [["(5 − 2)² + (1 + 3)² = 9 + 16 = 25", 1]], "answer": "9 + 16 = 25, which equals r², so it's on the circle."},
  {"p": "(c) Write the equation of the tangent line at (5, 1).", "rubric": [["Radius slope 4/3", 1], ["Tangent slope −3/4", 1], ["y − 1 = −3/4(x − 5), or y = −3/4x + 19/4", 1]], "answer": "Radius slope (1 + 3)/(5 − 2) = 4/3. Tangent slope −3/4. y − 1 = −3/4(x − 5) → y = −3/4x + 19/4."},
  {"p": "(d) Give the exact and approximate area and circumference.", "rubric": [["A = 25π ≈ 78.54", 1], ["C = 10π ≈ 31.42", 1]], "answer": "A = 25π ≈ 78.54; C = 10π ≈ 31.42."},
 ]},
]

CONCEPT = check([
 q("Why is an inscribed angle half its arc while a central angle equals its arc?", ["The inscribed vertex is out on the circle, so it 'sees' the arc at half the angle", "Inscribed angles are always smaller than 90°", "Because the arc is measured from the edge", "They're actually equal"], 0, "That's the inscribed angle theorem.", "a"),
 q("What does (x − h)² + (y − k)² = r² really say?", ["Every point (x, y) is distance r from the center (h, k)", "The area is r²", "The circle passes through the origin", "The slope is r"], 0, "It's the distance formula, squared.", "e"),
 q("Why is a tangent line perpendicular to the radius?", ["The radius is the shortest path to the line, and the shortest path to a line is perpendicular", "All lines through a circle are perpendicular", "Because tangents are horizontal", "Only sometimes"], 0, "The touching point is the closest point of the line to the center.", "t"),
 q("When you complete the square, why do you add the same numbers to both sides?", ["To keep the equation balanced", "To make r bigger", "Because the center moves", "You only add to the left"], 0, "Anything added to one side has to be added to the other.", "e"),
 q("Why must an angle inscribed in a semicircle be 90°?", ["Its arc is 180°, and half of 180° is 90°", "Semicircles are always right angles", "Because the diameter is 2r", "It's only true for small circles"], 0, "Inscribed angle = ½ arc.", "a"),
 q("Why do we say 25π is 'exact' but 78.54 is 'approximate'?", ["π goes on forever, so any decimal is rounded", "78.54 is wrong", "25π is easier", "They're both exact"], 0, "Rounding loses a tiny bit.", "p"),
 q("Two tangents from the same point P touch a circle at A and B. Why is PA = PB?", ["The two right triangles share the hypotenuse OP and have equal radii, so they're congruent", "All tangents are the same length", "Because A and B are on a diameter", "Only if P is far away"], 0, "HL congruence.", "t"),
])

CH = [
 chapter("overview-m2", "Overview", "Overview", [topic("core-m2", "Core ideas", CORE)]),
 chapter("parts-ch-m2", "Parts, Area & Circumference", "Parts", [PARTS]),
 chapter("angles-ch-m2", "Angles & Arcs", "Angles", [ANGLES]),
 chapter("tan-ch-m2", "Tangents", "Tangents", [TAN]),
 chapter("eqn-ch-m2", "Circle Equations", "Equations", [EQN]),
 chapter("tline-ch-m2", "Tangent Lines", "Tangent lines", [TLINE]),
 chapter("exact-ch-m2", "Exact vs Approximate", "Exact", [EXACT]),
 chapter("review-ch-m2", "Review", "Review", [REVIEW]),
]
build_m3c("m3c-2", 2, "Circles", 'Circles,<br><span class="hl">Arcs &amp; Tangents</span>',
  f"Parts of a circle, area and circumference, central and inscribed angles, tangents, the equation of a circle (with completing the square) and tangent lines. Labs, step-by-step examples, {len(PQ) + len(CHAL)} practice questions and a practice test.",
  "Math 3C Unit 2: parts of a circle, inscribed and central angles, tangents, circle equations, completing the square and tangent lines.",
  CH, PQ, CHAL, EXQ, FRQS, TAGS, minutes=(24, 15), concept=CONCEPT)
