"""Math 3C Unit 3A: Polygons and area of composite figures."""
from m3c_common import *
from math import sqrt, pi, sin, cos, tan, atan, radians, degrees
TAGS = {"t": "Right-triangle trig", "s": "Special right triangles", "p": "Regular polygons", "c": "Arcs & sectors", "a": "Composite & shaded"}
close(20 * sin(radians(35)), 11.47); close(degrees(atan(0.7)), 34.99); close(5 / tan(radians(36)), 6.88)
close(0.5 * (5 / tan(radians(36))) * 50, 172.05); close(96 * sqrt(3), 166.28); close(100 * pi / 6 - 25 * sqrt(3), 9.06)
close(100 - 25 * pi, 21.46); close(33 * pi, 103.67); close(96 + 8 * pi, 121.13); close(82 / 360 * 34 * pi, 24.33)
close(60 / 360 * 225 * pi, 117.81); close(4 * pi, 12.57); close(18 * pi, 56.55); close(5 * sqrt(2), 7.07)
close(250 / 360 * pi * 4, 25 * pi / 9); close(8 * pi / 5 / (4 * pi) * 360, 144); close(7 * pi / (18 * pi) * 360, 140)
close(36 * sqrt(3), 62.35); close(12 / tan(radians(28)), 22.57); close(degrees(atan(5 / 12)), 22.62)

SPECIAL_SVG = '''<div class="kgraphs" style="display:flex;flex-wrap:wrap;gap:18px;justify-content:center;margin:10px 0">
<svg viewBox="0 0 220 190" class="kgraph" role="img" aria-label="45-45-90 triangle with legs x and hypotenuse x root 2" style="width:240px">
<polygon points="30,160 170,160 30,20" fill="rgba(37,99,235,.08)" stroke="#0F2A5F" stroke-width="2.5"/>
<path d="M30 145 L45 145 L45 160" fill="none" stroke="#0F2A5F" stroke-width="1.5"/>
<text x="92" y="180" font-size="15" font-weight="700" fill="#2563EB">x</text><text x="10" y="95" font-size="15" font-weight="700" fill="#2563EB">x</text>
<text x="108" y="84" font-size="15" font-weight="700" fill="#EA580C">x√2</text>
<text x="138" y="154" font-size="13" fill="#0F2A5F">45°</text><text x="36" y="48" font-size="13" fill="#0F2A5F">45°</text></svg>
<svg viewBox="0 0 260 190" class="kgraph" role="img" aria-label="30-60-90 triangle with short leg x, long leg x root 3 and hypotenuse 2x" style="width:280px">
<polygon points="30,160 222,160 30,49" fill="rgba(234,88,12,.08)" stroke="#0F2A5F" stroke-width="2.5"/>
<path d="M30 145 L45 145 L45 160" fill="none" stroke="#0F2A5F" stroke-width="1.5"/>
<text x="110" y="180" font-size="15" font-weight="700" fill="#2563EB">x√3</text><text x="10" y="110" font-size="15" font-weight="700" fill="#2563EB">x</text>
<text x="128" y="92" font-size="15" font-weight="700" fill="#EA580C">2x</text>
<text x="184" y="154" font-size="13" fill="#0F2A5F">30°</text><text x="36" y="76" font-size="13" fill="#0F2A5F">60°</text></svg></div>'''

CORE = f'''<p>This unit is about finding areas of shapes that aren't just rectangles: regular polygons, slices of circles and odd combined shapes. The two tools you need are right-triangle trig and the two special right triangles, because almost every polygon problem turns into a right triangle.</p>
{eq("A = ½ · apothem · perimeter &nbsp;&nbsp; arc = θ/360 · 2πr &nbsp;&nbsp; sector = θ/360 · πr²")}
{plain("Two big ideas run this whole unit. One: chop hard shapes into easy ones (triangles, rectangles, circle slices). Two: shaded area = big shape − the part cut out.")}
{mini(("Learning targets", "<ul><li>Use SOH CAH TOA to find sides and angles.</li><li>Use 45-45-90 and 30-60-90 triangles.</li><li>Find area and perimeter of regular polygons.</li><li>Find arc length and sector area.</li><li>Find areas of irregular polygons and shaded regions.</li></ul>"), ("Remember", "<ul><li>sin = opp/hyp, cos = adj/hyp, tan = opp/adj</li><li>45-45-90: x, x, x√2</li><li>30-60-90: x, x√3, 2x</li><li>Central angle of a regular n-gon: 360°/n</li></ul>"))}'''

RT = topic("rt-m3a", "Right-triangle trig", f'''
{plain("In a right triangle, the angles decide the shape and the ratios of the sides. sin, cos and tan are just those ratios. Pick the one that uses the side you know and the side you want.")}
{howto("find a missing side", ["Label the sides from the angle you're using: <b>opposite</b>, <b>adjacent</b>, <b>hypotenuse</b> (across from the right angle).", "Pick the ratio with the side you have and the side you want: SOH (sin = O/H), CAH (cos = A/H), TOA (tan = O/A).", "Set it up: sin 35° = x/20.", "Solve. If x is on top, multiply. If x is on the bottom, divide: x = 12/tan 28°."])}
{worked("Angle 35°, hypotenuse 20. Find the opposite side.", "sin 35° = x/20 → x = 20 sin 35° ≈ <b>11.47</b>.")}
{worked("Angle 28°, opposite side 12. Find the adjacent side.", "tan 28° = 12/x → x = 12/tan 28° ≈ <b>22.57</b>.")}
{howto("find a missing angle", ["Pick the ratio with the two sides you know.", "Use the inverse button: θ = tan⁻¹(opp/adj)."])}
{worked("Opposite 5, adjacent 12. Find the angle.", "θ = tan⁻¹(5/12) ≈ <b>22.62°</b>.")}
{trap("Calculator in radian mode. Check: sin 30 should give 0.5.")}
''', pill=("t", "Trig"), sub="SOH CAH TOA and inverse trig.")

SPEC = topic("spec-m3a", "Special right triangles", f'''
{plain("A 45-45-90 triangle is half of a square (cut along the diagonal). A 30-60-90 triangle is half of an equilateral triangle. That's why their sides always come in the same pattern, and you can get exact answers with no trig.")}
{SPECIAL_SVG}
{table(["Triangle", "Short side(s)", "Long leg", "Hypotenuse"], [["45-45-90", "x and x", "", "x√2"], ["30-60-90", "x (across from 30°)", "x√3 (across from 60°)", "2x"]])}
{howto("use them", ["Find which side you were given (leg? hypotenuse? short or long leg?).", "Get back to x first. Hypotenuse 10 in a 45-45-90: x√2 = 10 → x = 10/√2 = 5√2.", "Build the other sides from x."])}
{worked("45-45-90 with hypotenuse 10. Find a leg.", "x√2 = 10 → x = 10/√2 = <b>5√2 ≈ 7.07</b>.")}
{worked("30-60-90 with long leg 9. Find the short leg and hypotenuse.", "x√3 = 9 → x = 9/√3 = <b>3√3</b>. Hypotenuse 2x = <b>6√3</b>.")}
{worked("Equilateral triangle with side 12. Find its height and area.", "Cut it in half: a 30-60-90 with hypotenuse 12, short leg 6, height 6√3. Area = ½ · 12 · 6√3 = <b>36√3 ≈ 62.35</b>.")}
{trap("Mixing up which leg is which in a 30-60-90. The short leg is across from 30°, the smallest angle. The hypotenuse is always the longest side.")}
''', pill=("s", "Special"), sub="45-45-90 and 30-60-90: exact answers without trig.")

POLY = topic("poly-m3a", "Regular polygons: area and perimeter", f'''
{plain("A regular polygon is made of identical triangles meeting in the middle, like pizza slices. Each triangle has base s and height a (the apothem). Add them all up and you get ½ · a · perimeter.")}
{lab(type="poly", n=6, s=8)}
{table(["Word", "Meaning"], [["Apothem a", "center to the middle of a side (it's perpendicular to the side)"], ["Radius", "center to a corner"], ["Central angle", "360° ÷ n"], ["Each interior angle", "(n − 2) · 180° ÷ n"]])}
{steps("Area of a regular hexagon with side 8", [
 ("a|central angle = 360°/6 = 60°|s", "Six identical triangles meet in the middle."),
 ("b|half of it: 30°, half the side: 4|v", "The apothem cuts one triangle into two right triangles."),
 ("c|apothem = 4√3|e", "30-60-90: the short leg 4 is across from 30°, so the long leg (apothem) is 4√3."),
 ("d|P = 6 · 8 = 48|e", "Perimeter."),
 ("e|A = ½ · 4√3 · 48 = 96√3 ≈ 166.28|g", "A = ½aP."),
])}
{howto("find the area of any regular polygon", ["Central angle = 360°/n. Cut it in half.", "Make a right triangle: half the side across from the half-angle, apothem next to it.", "Apothem = (s/2) ÷ tan(half-angle). (Or a special triangle if the angle is 30°, 45° or 60°.)", "Perimeter P = n · s.", "A = ½ · a · P."])}
{worked("Regular pentagon with side 10.", "Central angle 72°, half 36°. a = 5/tan 36° ≈ 6.882. P = 50. A = ½(6.882)(50) ≈ <b>172.05</b>.")}
{worked("Each interior angle of a regular octagon.", "(8 − 2)(180°)/8 = <b>135°</b>.")}
''', pill=("p", "Polygons"), sub="A = ½aP, and the apothem comes from a right triangle.")

SECT = topic("sect-m3a", "Arc length and sector area", f'''
{plain("A sector is a slice of the circle. If the slice is 80° out of 360°, it's 80/360 of the whole. So the arc is that fraction of the circumference, and the sector is that fraction of the area.")}
{lab(type="sector", t=80, r=9)}
{eq("arc length = (θ/360) · 2πr &nbsp;&nbsp;&nbsp; sector area = (θ/360) · πr²")}
{worked("r = 9, θ = 80°. Find the arc length and sector area.", "L = 80/360 · 18π = <b>4π ≈ 12.57</b>. A = 80/360 · 81π = <b>18π ≈ 56.55</b>.")}
{worked("Circle P: ∠NPQ = 82°, NP = 17. Find arc NQ to the nearest hundredth.", "82/360 · 2π(17) ≈ <b>24.33</b>.")}
{worked("Circle P: ∠NPQ = 60°, NP = 15. Find the sector area.", "60/360 · π(15)² = 37.5π ≈ <b>117.81</b>.")}
<h4>Working backwards</h4>
{howto("find the angle or the radius", ["Write the formula with what you know.", "The π's usually cancel.", "Solve for the missing piece."])}
{worked("AB = 9 (radius) and arc BC = 7π. Find ∠BAC.", "θ/360 · 2π(9) = 7π → θ/360 · 18 = 7 → θ = <b>140°</b>.")}
{worked("Radius 2 and the shaded sector is 8π/5. Find the angle.", "θ/360 · 4π = 8π/5 → θ/360 = 2/5 → θ = <b>144°</b>.")}
{worked("Arc MN = 11π/9 and ∠MLN = 110°. Find the area of the <i>other</i> (bigger) sector.", "First the radius: 110/360 · 2πr = 11π/9 → r = 2. The big sector is 360 − 110 = 250°: 250/360 · π(4) = <b>25π/9</b>.")}
<h4>Segment of a circle</h4>
{worked("r = 10, central angle 60°. Find the area between the chord and the arc.", "Sector: 60/360 · 100π ≈ 52.36. Triangle: it's equilateral (two radii and 60°), area = (√3/4)(10)² ≈ 43.30. Segment = 52.36 − 43.30 ≈ <b>9.06</b>.")}
{trap("Using the wrong slice. If the shaded part is the big one, use 360° − θ.")}
''', pill=("c", "Sectors"), sub="It's all θ/360 of the whole circle.")

COMP = topic("comp-m3a", "Irregular polygons and shaded areas", f'''
{plain("You already know the area of rectangles, triangles and circles. Any weird shape is either those added together, or a big shape with a piece cut out.")}
{howto("find a shaded area", ["Name the whole outer shape and the piece that's cut out.", "Find both areas. Keep π until the end.", "Shaded = whole − cut out.", "Round at the very end."])}
{worked("A square with side 10 has a circle inscribed in it. Find the shaded area outside the circle.", "Square 100. Circle r = 5: 25π. Shaded = <b>100 − 25π ≈ 21.46</b>.")}
{worked("A ring (washer) with outer radius 7 and inner radius 4.", "π(7²) − π(4²) = <b>33π ≈ 103.67</b>.")}
{worked("A 12 × 8 rectangle with a semicircle on one 8-unit side.", "Rectangle 96. Semicircle r = 4: ½π(16) = 8π. Total <b>96 + 8π ≈ 121.13</b>.")}
<h4>Irregular polygon on a grid (box method)</h4>
{howto("find the area of a slanted polygon on a grid", ["Draw a rectangle (box) around it touching its corners.", "The extra space is right triangles (and sometimes rectangles).", "Area = box − the extra pieces."])}
{worked("Triangle with vertices (0, 0), (6, 2) and (2, 5).", "Box 6 × 5 = 30. Corner triangles: ½(6)(2) = 6, ½(4)(3) = 6, ½(2)(5) = 5. Area = 30 − 17 = <b>13</b>.")}
{box("tip", "Perimeter of composite shapes", "Only count the outside edges. A semicircle on a rectangle adds half a circumference (πr) and removes the side it sits on.")}
''', pill=("a", "Composite"), sub="Add the pieces, or subtract the hole.")

REVIEW = topic("review-m3a", "Review sheet", f'''
{table(["Topic", "Remember"], [["SOH CAH TOA", "sin = O/H, cos = A/H, tan = O/A; inverse for angles"], ["45-45-90", "x, x, x√2"], ["30-60-90", "x, x√3, 2x (short leg across from 30°)"], ["Regular polygon", "central angle 360/n; apothem from a right triangle; A = ½aP"], ["Interior angle", "(n − 2)180/n"], ["Arc length", "θ/360 · 2πr"], ["Sector area", "θ/360 · πr²"], ["Segment", "sector − triangle"], ["Shaded area", "whole − cut out"]])}
''', sub="The whole unit on one screen.")

PQ = check([
 q("Angle 35°, hypotenuse 20. The opposite side is about…", ["11.47", "16.38", "14.00", "28.56"], 0, "20 sin 35°.", "t"),
 q("Angle 28°, opposite 12. The adjacent side is about…", ["22.57", "6.38", "25.56", "10.60"], 0, "12/tan 28°.", "t"),
 q("Opposite 5, adjacent 12. The angle is about…", ["22.62°", "67.38°", "24.62°", "65.38°"], 0, "tan⁻¹(5/12).", "t"),
 q("Which ratio do you use with the adjacent side and the hypotenuse?", ["cosine", "sine", "tangent", "Pythagorean theorem only"], 0, "CAH.", "t"),
 q("A 45-45-90 triangle has hypotenuse 10. Each leg is…", ["5√2", "10√2", "5", "√50/2"], 0, "x√2 = 10.", "s"),
 q("A 45-45-90 triangle has legs 6. The hypotenuse is…", ["6√2", "12", "6√3", "3√2"], 0, "x√2.", "s"),
 q("A 30-60-90 triangle has short leg 5. The hypotenuse and long leg are…", ["10 and 5√3", "5√3 and 10", "10 and 5√2", "5√2 and 10"], 0, "2x and x√3.", "s"),
 q("A 30-60-90 triangle has long leg 9. The short leg is…", ["3√3", "9√3", "4.5", "18"], 0, "x√3 = 9 → x = 9/√3 = 3√3.", "s"),
 q("An equilateral triangle has side 12. Its area is…", ["36√3", "72√3", "36", "144"], 0, "Height 6√3; ½ · 12 · 6√3.", "s"),
 q("What is the central angle of a regular pentagon?", ["72°", "108°", "36°", "60°"], 0, "360/5.", "p"),
 q("Each interior angle of a regular octagon is…", ["135°", "45°", "1080°", "120°"], 0, "(6)(180)/8.", "p"),
 q("A regular hexagon has side 8. Its apothem is…", ["4√3", "8√3", "4", "8"], 0, "30-60-90 with short leg 4.", "p"),
 q("A regular hexagon has side 8. Its area is…", ["96√3", "48√3", "192√3", "384"], 0, "½ · 4√3 · 48.", "p"),
 q("A regular polygon has apothem 6 and perimeter 40. Its area is…", ["120", "240", "46", "60"], 0, "½ · 6 · 40.", "p"),
 q("r = 9, θ = 80°. The arc length is…", ["4π", "18π", "8π", "2π"], 0, "80/360 · 18π.", "c"),
 q("r = 9, θ = 80°. The sector area is…", ["18π", "4π", "36π", "9π"], 0, "80/360 · 81π.", "c"),
 q("∠NPQ = 82°, NP = 17. Arc NQ ≈", ["24.33", "206.82", "12.17", "48.66"], 0, "82/360 · 34π.", "c"),
 q("∠NPQ = 60°, NP = 15. Sector NPQ ≈", ["117.81", "15.71", "235.62", "706.86"], 0, "60/360 · 225π.", "c"),
 q("AB = 9 is a radius and arc BC = 7π. Find ∠BAC.", ["140°", "70°", "280°", "126°"], 0, "θ/360 · 18π = 7π.", "c"),
 q("Radius 2, shaded sector 8π/5. Find the angle.", ["144°", "72°", "288°", "216°"], 0, "θ/360 · 4π = 8π/5.", "c"),
 q("A square of side 10 has an inscribed circle. The area outside the circle is…", ["100 − 25π", "100 − 100π", "100 − 10π", "25π − 100"], 0, "Circle radius 5.", "a"),
 q("A ring has outer radius 7 and inner radius 4. Its area is…", ["33π", "9π", "3π", "65π"], 0, "49π − 16π.", "a"),
 q("A 12 × 8 rectangle has a semicircle on an 8-unit side. Total area ≈", ["121.13", "146.27", "108.57", "96"], 0, "96 + 8π.", "a"),
 q("Triangle with vertices (0, 0), (6, 2), (2, 5). Area?", ["13", "30", "17", "15"], 0, "Box 30 minus 17.", "a"),
])

CHAL = check([
 q("Arc MN = 11π/9 and ∠MLN = 110°. Find the area of the larger sector.", ["25π/9", "11π/9", "4π", "11π/18"], 0, "r = 2; 250/360 · 4π.", "c"),
 q("r = 10, central angle 60°. Area of the segment (between chord and arc) ≈", ["9.06", "52.36", "43.30", "95.66"], 0, "Sector − equilateral triangle.", "c"),
 q("A regular pentagon has side 10. Its area is about…", ["172.05", "250", "86.02", "68.82"], 0, "a = 5/tan 36° ≈ 6.882; ½ · a · 50.", "p"),
 q("A square is inscribed in a circle of radius 6. The area inside the circle but outside the square is…", ["36π − 72", "36π − 36", "36π − 144", "12π − 72"], 0, "The square's diagonal is 12, so its side is 6√2 and its area 72.", "a"),
 q("A regular hexagon is inscribed in a circle of radius 4. The area between them is…", ["16π − 24√3", "16π − 12√3", "16π − 48√3", "8π − 24√3"], 0, "Hexagon side = radius = 4; apothem 2√3; A = ½ · 2√3 · 24 = 24√3.", "a"),
 q("A 30-60-90 triangle has hypotenuse 14. Its area is…", ["24.5√3", "49√3", "98", "14√3"], 0, "Short leg 7, long leg 7√3; ½ · 7 · 7√3.", "s"),
])
close(16 * pi - 24 * sqrt(3), 8.69); close(36 * pi - 72, 41.10)

EXQ = check([
 q("Angle 40°, adjacent 15. Opposite side ≈", ["12.59", "17.88", "9.64", "11.49"], 0, "15 tan 40°.", "t", "calc"),
 q("Hypotenuse 13, opposite 5. The angle ≈", ["22.62°", "67.38°", "21.04°", "68.96°"], 0, "sin⁻¹(5/13).", "t", "calc"),
 q("45-45-90 with leg 7. Hypotenuse =", ["7√2", "14", "7√3", "49"], 0, "x√2.", "s", "concept"),
 q("30-60-90 with hypotenuse 20. The long leg is…", ["10√3", "10", "20√3", "10√2"], 0, "x = 10, long leg x√3.", "s", "calc"),
 q("Interior angle of a regular hexagon:", ["120°", "60°", "720°", "135°"], 0, "4 · 180/6.", "p", "calc"),
 q("A regular hexagon has side 6. Its area is…", ["54√3", "36√3", "108√3", "27√3"], 0, "Apothem 3√3, P = 36; ½ · 3√3 · 36.", "p", "calc"),
 q("Why is the area of a regular polygon ½aP?", ["It's n triangles, each with base s and height a", "It's a rectangle a by P", "It's half a circle", "It's the apothem squared"], 0, "n · ½ · s · a = ½ · a · (ns).", "p", "concept"),
 q("r = 6, θ = 120°. Arc length =", ["4π", "12π", "2π", "6π"], 0, "1/3 of 12π.", "c", "calc"),
 q("r = 6, θ = 120°. Sector area =", ["12π", "4π", "36π", "24π"], 0, "1/3 of 36π.", "c", "calc"),
 q("A sector has area 6π and radius 6. Its angle is…", ["60°", "30°", "120°", "6°"], 0, "θ/360 · 36π = 6π → 1/6 of 360.", "c", "calc"),
 q("Shaded = circle of radius 5 minus a square of side 4 inside it:", ["25π − 16", "25π − 4", "10π − 16", "25π + 16"], 0, "Whole − cut out.", "a", "concept"),
 q("Triangle with vertices (1, 1), (7, 1), (4, 6). Area?", ["15", "30", "18", "12"], 0, "Base 6, height 5: ½ · 6 · 5.", "a", "calc"),
])
close(15 * tan(radians(40)), 12.59); close(degrees(atan(5 / 12)), 22.62)

FRQS = [
 {"q": "A regular hexagon with side 10 is inscribed in a circle.", "parts": [
  {"p": "(a) Find the radius of the circle and the apothem of the hexagon (exact).", "rubric": [["Radius 10 (hexagon side = radius)", 1], ["Apothem 5√3 (30-60-90)", 1]], "answer": "The six triangles are equilateral, so r = 10. The apothem is the long leg of a 30-60-90 with short leg 5: 5√3."},
  {"p": "(b) Find the area of the hexagon, exact and to the nearest hundredth.", "rubric": [["P = 60", 1], ["A = ½(5√3)(60) = 150√3 ≈ 259.81", 1]], "answer": "150√3 ≈ 259.81."},
  {"p": "(c) Find the area inside the circle but outside the hexagon.", "rubric": [["Circle 100π", 1], ["100π − 150√3 ≈ 54.35", 1]], "answer": "100π − 150√3 ≈ 314.16 − 259.81 = 54.35."},
  {"p": "(d) One of the six arcs between two corners: find its arc length and the area of its sector.", "rubric": [["Arc = 60/360 · 20π = 10π/3 ≈ 10.47", 1], ["Sector = 60/360 · 100π = 50π/3 ≈ 52.36", 1]], "answer": "Arc 10π/3 ≈ 10.47; sector 50π/3 ≈ 52.36."},
 ]},
]
close(150 * sqrt(3), 259.81); close(100 * pi - 150 * sqrt(3), 54.35)

CONCEPT = check([
 q("Why is a 45-45-90 triangle's hypotenuse x√2?", ["It's half a square, and a square's diagonal is side × √2 (Pythagorean theorem)", "Because 45 + 45 = 90", "It's a rule with no reason", "Because sin 45 = 1"], 0, "x² + x² = 2x², and √(2x²) = x√2.", "s"),
 q("Why is the area of a regular polygon ½ · apothem · perimeter?", ["It's made of n triangles, each ½ · side · apothem", "It's a rectangle", "The apothem is half the perimeter", "It's an approximation of a circle"], 0, "Add up the triangles.", "p"),
 q("A sector is 90° of a circle. What fraction of the circle's area is it?", ["1/4", "1/2", "1/90", "1/3"], 0, "90/360.", "c"),
 q("What's the difference between arc length and arc measure?", ["Arc length is a distance; arc measure is in degrees", "They're the same", "Arc length is in degrees", "Arc measure depends on the radius"], 0, "Two circles can have the same arc measure but different lengths.", "c"),
 q("How do you find a shaded area between a square and the circle inside it?", ["Square area − circle area", "Circle area − square area", "Add them", "Multiply them"], 0, "Whole − cut out.", "a"),
 q("Why does the short leg of a 30-60-90 equal half the hypotenuse?", ["It's half of an equilateral triangle, so it's half of a side", "Because 30 is half of 60", "Coincidence", "It doesn't"], 0, "Cut an equilateral triangle down the middle.", "s"),
])

CH = [
 chapter("overview-m3a", "Overview", "Overview", [topic("core-m3a", "Core ideas", CORE)]),
 chapter("rt-ch-m3a", "Right-Triangle Trig", "Trig", [RT]),
 chapter("spec-ch-m3a", "Special Right Triangles", "Special", [SPEC]),
 chapter("poly-ch-m3a", "Regular Polygons", "Polygons", [POLY]),
 chapter("sect-ch-m3a", "Arc Length & Sectors", "Sectors", [SECT]),
 chapter("comp-ch-m3a", "Composite & Shaded Areas", "Shaded", [COMP]),
 chapter("review-ch-m3a", "Review", "Review", [REVIEW]),
]
build_m3c("m3c-3a", "3A", "Polygons & Area", 'Polygons<br><span class="hl">&amp; Area</span>',
  f"Right-triangle trig, special right triangles, regular polygons, arc length, sector area and shaded regions. Labs, step-by-step examples, {len(PQ) + len(CHAL)} practice questions and a practice test.",
  "Math 3C Unit 3A: right-triangle trig, special right triangles, regular polygon area, arc length, sector area and shaded areas.",
  CH, PQ, CHAL, EXQ, FRQS, TAGS, minutes=(24, 15), calc_note="Calculator in degree mode. ", concept=CONCEPT)
