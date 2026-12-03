"""Math 3C Unit 4: Modeling with Geometry, Triangles (area with sine, Law of Sines, ambiguous case, Law of Cosines, applications)."""
from m3c_common import *
from math import sin, cos, tan, asin, acos, atan, sqrt, radians as R, degrees as D
S = lambda x: sin(R(x)); C = lambda x: cos(R(x))
TAGS = {"r": "Right-triangle trig", "a": "Area", "s": "Law of Sines", "m": "Ambiguous case", "k": "Law of Cosines", "w": "Applications"}

# ---------- every number below is checked here ----------
close(10 * S(60) / S(40), 13.47); close(10 * S(80) / S(40), 15.32); close(20 * S(35) / S(70), 12.21); close(20 * S(75) / S(70), 20.56)
close(D(asin(10 * S(30) / 6)), 56.44); close(6 * S(93.56) / S(30), 11.98); close(6 * S(26.44) / S(30), 5.34); close(10 * S(40), 6.43)
close(D(asin(9 * S(50) / 12)), 35.07); close(12 * S(94.93) / S(50), 15.61)
close(sqrt(64 + 121 - 176 * C(37)), 6.67); close(D(asin(8 * S(37) / 6.666)), 46.24)
close(D(acos(-14 / 126)), 96.38); close(D(acos(176 / 216)), 35.43)
close(10 * S(71) / S(61), 10.81); close(sqrt(900 + 576 - 1440 * C(115)), 45.66); close(0.5 * 120 * 150 * S(70), 8457); close(300 * S(25) / S(13) * S(38), 347.0)
close(0.5 * 8 * 11 * S(40), 28.28); close(0.5 * 12 * 15 * S(120), 77.94)

CORE = f'''<p>Right-triangle trig (SOH-CAH-TOA) only works when there's a 90° angle. This unit gives you tools for <b>any</b> triangle: a sine formula for area, the Law of Sines and the Law of Cosines. With them, three pieces of a triangle (as long as at least one is a side) let you find everything else, which is what "solving a triangle" means.</p>
{eq("Area = ½ab sin C &nbsp;&nbsp;&nbsp; a/sin A = b/sin B = c/sin C &nbsp;&nbsp;&nbsp; c² = a² + b² − 2ab cos C")}
{lab(type="tri", show="all", title="Any triangle", sub="Drag a corner. The Law of Sines ratios stay equal and the Law of Cosines always balances.")}
{mini(("Learning targets", "<ul><li>Find the area of a triangle using the sine function.</li><li>Use the Law of Sines and Law of Cosines to solve triangles.</li><li>Use them to solve application problems.</li><li>Review: right-triangle trig to find sides or angles.</li></ul>"), ("Naming", f"Capital letters are angles, lowercase letters are the sides across from them: side {m('a')} is opposite angle {m('A')}. Keep that pairing straight and every formula works."))}
{box("warn", "Degree mode", "Check that your calculator is in DEGREE mode before every quiz. In radian mode, sin 30 = −0.988 and every answer comes out wrong.")}'''

RT = topic("rt-m4", "Review: right-triangle trig", f'''
{table(["Ratio", "Definition"], [["sin θ", "opposite / hypotenuse (SOH)"], ["cos θ", "adjacent / hypotenuse (CAH)"], ["tan θ", "opposite / adjacent (TOA)"]])}
<p>To find a <b>side</b>, set up the ratio and solve. To find an <b>angle</b>, use the inverse: θ = sin⁻¹(opp/hyp), cos⁻¹(adj/hyp) or tan⁻¹(opp/adj).</p>
{steps("Find x: angle 35°, hypotenuse 20, x is opposite", [
 ("a|sin 35°|s  b|=  c|x / 20|v", "Opposite and hypotenuse: sine."),
 ("d|20 · sin 35°|e  b|=  e|x|v", "Multiply both sides by 20."),
 ("f|x ≈ 11.47|g", "20 × 0.5736 = 11.47."),
])}
{worked("You stand 50 m from a building and look up 40° to the top. How tall is it?", "tan 40° = h/50 → h = 50 tan 40° = <b>42.0 m</b>.")}
{worked("A right triangle has legs 7 and 10. Find the angle across from the 7.", "tan θ = 7/10 → θ = tan⁻¹(0.7) = <b>35.0°</b>.")}
{box("tip", "Angle of elevation vs. depression", "Elevation: looking up from the horizontal. Depression: looking down from the horizontal. They're equal (alternate interior angles), so a depression angle at the top equals the elevation angle at the bottom.")}
''', pill=("c", "Review"), sub="SOH-CAH-TOA, for right triangles only.")

AREA = topic("area-m4", "Area of a triangle with sine", f'''
<p>You know Area = ½ × base × height. If you don't know the height but you do know two sides and the angle <b>between</b> them, the height is b·sin C, so:</p>
{eq("Area = ½ab sin C")}
{plain("It's still ½ · base · height. You just don't have the height, so sine builds it for you: tip side b up at angle C, and its height is b · sin C.")}
<p>Any pair works, as long as the angle is the one between the two sides: ½ab sin C = ½bc sin A = ½ac sin B.</p>
{lab(type="tri", show="area", title="Where ½ab sin C comes from", sub="The green dashed height is b·sin A. Drag C and watch both area formulas agree.")}
{steps("Area with sides 8 and 11 and a 40° angle between them", [
 ("a|Area|s  b|=  c|½ · 8 · 11 · sin 40°|v", "Two sides and the included angle."),
 ("d|= 44 · 0.6428|e", "½ × 8 × 11 = 44."),
 ("e|≈ 28.28 square units|g", "Done."),
])}
{worked("Find the area of a triangle with sides 12 and 15 and a 120° angle between them.", "½(12)(15) sin 120° = 90(0.866) = <b>77.9 square units</b>. Obtuse angles work the same way (sin 120° = sin 60°).")}
{box("trap", "Included angle only", "If the angle isn't between the two sides you know, you can't plug it in. Solve for the right angle first (Law of Sines), or for a side.")}
''', pill=("p", "Area"), sub="Two sides and the angle between them.")

LOS = topic("los-m4", "4.1 Law of Sines (AAS and ASA)", f'''
{plain("Big angles sit across from big sides. The Law of Sines makes that exact: the ratio side ÷ sin(opposite angle) is the same number for all three pairs. So if you know one full pair, any other side or angle is one proportion away.")}
{eq("a / sin A = b / sin B = c / sin C")}
<p>Each side divided by the sine of its opposite angle gives the same number. Use it when you know a <b>side and the angle across from it</b>, plus one more piece. That happens when you're given two angles and any side (AAS or ASA): the third angle is 180° minus the other two, so you always have a matching pair.</p>
{lab(type="tri", show="sines", title="Law of Sines lab", sub="Reshape the triangle: the three ratios change, but they always stay equal to each other.")}
{steps("AAS: A = 40°, B = 60°, a = 10. Solve the triangle.", [
 ("a|C = 180° − 40° − 60° = 80°|s", "Angles add to 180°."),
 ("b|b / sin 60°|v  c|=  d|10 / sin 40°|s", "Pair b with B and the known a with A."),
 ("e|b = 10 · sin 60° / sin 40°|e", "Cross-multiply."),
 ("f|b ≈ 13.47|g", "Calculator in degrees."),
 ("g|c = 10 · sin 80° / sin 40° ≈ 15.32|g", "Same move for c."),
])}
{worked("ASA: A = 35°, C = 75°, and the side between them is b = 20. Solve the triangle.", "B = 180° − 35° − 75° = 70°. Now b and B are a pair: a = 20 sin 35°/sin 70° = <b>12.21</b>, c = 20 sin 75°/sin 70° = <b>20.56</b>.")}
{box("tip", "Fraction setup", "Put the unknown on top: x/sin X = known side/sin(its angle). Then x = known side × sin X / sin(its angle). Use the original given numbers when you can, not rounded ones.")}
''', pill=("p", "4.1"), sub="Side over the sine of its opposite angle is always the same.")

SSA = topic("ssa-m4", "4.2 The ambiguous case (SSA, the \"donkey\" case)", f'''
<p>When you're given two sides and an angle that is <b>not</b> between them (SSA), the information might fit <b>no</b> triangle, <b>one</b> triangle or <b>two</b> different triangles. Picture side {m('a')} swinging from C like a gate: it might miss the base, touch it once, or hit it in two places.</p>
{lab(type="ssa", A=30, b=10, a=6)}
<h4>The check (angle A acute)</h4>
{table(["Compare a with h = b sin A", "Number of triangles"], [["a &lt; h", "0 (too short to reach)"], ["a = h", "1 (a right triangle)"], ["h &lt; a &lt; b", "<b>2</b> (the ambiguous case)"], ["a ≥ b", "1"]])}
<p>If A is obtuse (or right): a &gt; b gives one triangle; a ≤ b gives none.</p>
<h4>Solving it</h4>
<ol class="steps"><li>Find sin B = b sin A / a. If it's more than 1, there's no triangle.</li><li>B = sin⁻¹(…) gives the acute answer. The second possibility is B′ = 180° − B.</li><li>Check B′: if A + B′ &lt; 180°, the second triangle exists. Solve both.</li></ol>
{steps("A = 30°, a = 6, b = 10", [
 ("a|h = 10 · sin 30° = 5|s", "Height from C to the base."),
 ("b|5 < 6 < 10|v", "h < a < b: two triangles."),
 ("c|sin B = 10 · sin 30° / 6 = 0.833|e", "Law of Sines, solved for sin B."),
 ("d|B ≈ 56.44°|g  e|or  f|B′ ≈ 123.56°|g", "B′ = 180° − 56.44°."),
 ("g|C ≈ 93.56°, c ≈ 11.98|g  h|C′ ≈ 26.44°, c′ ≈ 5.34|g", "Finish each triangle with the Law of Sines."),
])}
{worked("A = 40°, a = 5, b = 10. How many triangles?", "h = 10 sin 40° = 6.43. a = 5 &lt; 6.43, so <b>none</b>. (sin B = 10 sin 40°/5 = 1.29, which is impossible.)")}
{worked("A = 50°, a = 12, b = 9. Solve.", "a ≥ b, so one triangle. sin B = 9 sin 50°/12 = 0.5745 → B = 35.07°. (B′ = 144.93° would make A + B′ &gt; 180°.) C = 94.93°, c = 12 sin 94.93°/sin 50° = <b>15.61</b>.")}
{box("trap", "The most-missed question", "If a test says \"find all possible triangles,\" it's an SSA problem. Always check for the second triangle; that's where most points get lost.")}
''', pill=("p", "4.2"), sub="Zero, one or two triangles.")

LOC = topic("loc-m4", "4.3 Law of Cosines (SAS and SSS)", f'''
{plain("The Law of Cosines is the Pythagorean theorem with a fix-it term. If the angle C is bigger than 90°, the side across from it is longer than a right triangle would give, so −2ab cos C adds a bit. If C is smaller than 90°, it takes a bit away.")}
{eq("c² = a² + b² − 2ab cos C")}
{howto("use it", ["SAS: plug the two sides and the angle between them into c² = a² + b² − 2ab cos C. Take √.", "SSS: solve for the angle across from the longest side first: cos C = (a² + b² − c²) / (2ab), then C = cos⁻¹(…).", "Finish the other angles with the Law of Sines or 180° − the rest."])}
<p>Use it when there's no matching side-and-angle pair: two sides and the angle between them (SAS), or all three sides (SSS). It's the Pythagorean theorem with a correction term: when C = 90°, cos C = 0 and you get c² = a² + b².</p>
{lab(type="tri", show="cosines", title="Law of Cosines lab", sub="Drag C toward 90° and the correction term disappears.")}
<p>To find an angle from three sides, rearrange:</p>
{eq("cos C = (a² + b² − c²) / (2ab)")}
{steps("SAS: a = 8, b = 11, C = 37°. Find c.", [
 ("a|c²|s  b|=  c|8² + 11² − 2(8)(11) cos 37°|v", "The angle between the two sides."),
 ("d|= 185 − 176 · 0.7986|e", "64 + 121 = 185."),
 ("e|= 44.44|e", "Multiply first, then subtract."),
 ("f|c ≈ 6.67|g", "Square root."),
])}
<p>Then use the Law of Sines for the next angle, and pick the <b>smaller</b> unknown angle (across from the shorter side), because sin⁻¹ never gives an obtuse answer. Here: sin A = 8 sin 37°/6.67 → A = 46.24°, and B = 180° − 37° − 46.24° = 96.76°.</p>
{worked("SSS: a = 7, b = 9, c = 12. Find all three angles.", "Largest angle first (across from 12): cos C = (49 + 81 − 144)/(2·7·9) = −0.111 → C = <b>96.38°</b>. Then cos A = (81 + 144 − 49)/(2·9·12) = 0.815 → A = <b>35.43°</b>. B = 180° − 96.38° − 35.43° = <b>48.19°</b>.")}
{box("trap", "Order of operations", "Do 2ab cos C as one product and subtract it last. A classic mistake is (a² + b² − 2ab) × cos C.")}
''', pill=("p", "4.3"), sub="When there's no side-angle pair to use.",
 det=("Where the Law of Cosines comes from (the proof video)", '''<p>Put C at the origin with side a along the x-axis, so B = (a, 0) and A = (b cos C, b sin C). The distance from A to B is c:</p>
<p>c² = (b cos C − a)² + (b sin C)² = b² cos² C − 2ab cos C + a² + b² sin² C = a² + b²(cos² C + sin² C) − 2ab cos C = a² + b² − 2ab cos C.</p>'''))

CHOOSE = topic("choose-m4", "Which tool do I use?", f'''
{table(["You're given", "Use", "First step"], [["Right triangle", "SOH-CAH-TOA", "Label opposite, adjacent, hypotenuse"], ["AAS or ASA (two angles, one side)", "Law of Sines", "Third angle = 180° − the other two"], ["SSA (two sides, angle not between)", "Law of Sines + ambiguous check", "Compare a with h = b sin A"], ["SAS (two sides, angle between)", "Law of Cosines", "Find the third side"], ["SSS (three sides)", "Law of Cosines", "Find the largest angle first"], ["Area with SAS", "½ab sin C", "Check the angle is between the sides"], ["Area with SSS", "Law of Cosines, then ½ab sin C", "Find any angle first"]])}
{box("tip", "Quick test", "Look for a side and its opposite angle that you both know. If there's a pair, the Law of Sines works. If not, use the Law of Cosines.")}
''', sub="A one-table decision chart.")

APPS = topic("apps-m4", "Application problems", f'''
<ol class="steps"><li>Draw it. Label every given side and angle.</li><li>Find the triangle you can solve (sometimes you need 180° − an angle, or a bearing turned into an interior angle).</li><li>Pick the law with the chart above.</li><li>Answer with units and the precision asked for.</li></ol>
{worked("Two ranger towers A and B are 10 km apart. From A, a fire is 48° off the line AB; from B it's 71° off the line BA. How far is the fire from tower A?", "Angle at the fire: 180° − 48° − 71° = 61°. The side from A to the fire is across from B: AF = 10 sin 71°/sin 61° = <b>10.8 km</b>. (From B: 10 sin 48°/sin 61° = 8.5 km.)")}
{worked("Two hikers leave camp on straight paths with 115° between them. One walks 30 mi, the other 24 mi. How far apart are they?", "SAS: d² = 30² + 24² − 2(30)(24) cos 115° = 1476 + 608.6 = 2084.6 → d = <b>45.7 mi</b>.")}
{worked("A triangular garden has sides 120 ft and 150 ft with a 70° corner between them. Find its area.", "½(120)(150) sin 70° = <b>8457 ft²</b>.")}
{worked("From point A, the angle of elevation to a hilltop is 25°. You walk 300 m straight toward the hill to point B, where the angle is 38°. How tall is the hill?", "In triangle ABT (T = top): angle at B is 180° − 38° = 142°, so the angle at T is 180° − 25° − 142° = 13°. BT = 300 sin 25°/sin 13° = 563.6 m. Then right-triangle trig: height = 563.6 sin 38° = <b>347 m</b>.")}
''', sub="Draw, label, choose, solve.")

REVIEW = topic("review-m4", "Review sheet", f'''
{table(["Formula", "When"], [["sin, cos, tan; sin⁻¹, cos⁻¹, tan⁻¹", "Right triangles"], ["Area = ½ab sin C", "Two sides and the included angle"], ["a/sin A = b/sin B = c/sin C", "AAS, ASA, SSA"], ["h = b sin A", "SSA check: 0, 1 or 2 triangles"], ["c² = a² + b² − 2ab cos C", "SAS, SSS"], ["cos C = (a² + b² − c²)/(2ab)", "Angle from three sides"]])}
<h4>Common mistakes</h4>
<ul><li>Calculator in radian mode.</li><li>Forgetting the second triangle in an SSA problem.</li><li>Using sin⁻¹ to find an angle that's actually obtuse (find the largest angle with the Law of Cosines instead).</li><li>Rounding in the middle of a problem; keep full calculator values until the end.</li><li>Pairing a side with the wrong angle in the Law of Sines.</li><li>Using ½ab sin C with an angle that isn't between a and b.</li></ul>
''', sub="Everything for the summative on one screen.")

PQ = check([
 q("A right triangle has a 35° angle and hypotenuse 20. How long is the side opposite the 35° angle?", ["11.47", "16.38", "14.00", "28.56"], 0, "sin 35° = x/20 → x = 20 sin 35° = 11.47.", "r"),
 q("A right triangle has legs 7 and 10. What is the angle across from the side of length 7?", ["35.0°", "44.4°", "55.0°", "45.6°"], 0, "tan θ = 7/10 → θ = tan⁻¹(0.7) = 35.0°.", "r"),
 q("From 50 m away, the angle of elevation to the top of a building is 40°. How tall is the building?", ["42.0 m", "32.1 m", "38.3 m", "59.6 m"], 0, "h = 50 tan 40° = 42.0 m.", "r"),
 q("Find the area of a triangle with sides 8 and 11 and a 40° angle between them.", ["28.28", "44.00", "33.70", "56.56"], 0, "½(8)(11) sin 40° = 28.28.", "a"),
 q("Find the area of a triangle with sides 12 and 15 and a 120° angle between them.", ["77.94", "45.00", "155.88", "90.00"], 0, "½(12)(15) sin 120° = 77.94.", "a"),
 q("To use Area = ½ab sin C, what do you need?", ["Two sides and the angle between them", "Any two sides and any angle", "All three angles", "Three sides"], 0, "The angle has to be the included angle.", "a"),
 q("In triangle ABC, A = 45°, B = 70° and a = 12. Find b.", ["15.95", "9.03", "12.76", "8.48"], 0, "b = 12 sin 70°/sin 45° = 15.95.", "s"),
 q("In triangle ABC, A = 50°, C = 60° and c = 20. Find a.", ["17.69", "22.61", "15.32", "26.05"], 0, "a = 20 sin 50°/sin 60° = 17.69.", "s"),
 q("When can you use the Law of Sines right away?", ["When you know a side and its opposite angle", "Only for right triangles", "When you know all three sides", "When you know two sides and the angle between them"], 0, "You need a side–angle pair to set up the ratio.", "s"),
 q("Which of these is the Law of Sines?", ["a/sin A = c/sin C", "a/sin B = b/sin A", "a sin A = b sin B", "a/cos A = b/cos B"], 0, "Each side goes with the sine of its own opposite angle.", "s"),
 q("SSA: A = 30°, a = 4, b = 10. How many triangles are possible?", ["0", "1", "2", "infinitely many"], 0, "h = 10 sin 30° = 5 and a = 4 < 5: side a can't reach.", "m"),
 q("SSA: A = 30°, a = 7, b = 10. How many triangles are possible?", ["2", "0", "1", "3"], 0, "h = 5 < 7 < 10: two triangles.", "m"),
 q("SSA: A = 30°, a = 12, b = 10. How many triangles are possible?", ["1", "0", "2", "3"], 0, "a ≥ b: one triangle.", "m"),
 q("SSA: A = 30°, a = 5, b = 10. How many triangles are possible?", ["1, a right triangle", "0", "2", "1, an obtuse triangle"], 0, "a = h = 5 exactly, so side a meets the base at a right angle.", "m"),
 q("In an SSA problem with two triangles, sin B = 0.6. What are the two possible values of B?", ["36.87° and 143.13°", "36.87° and 53.13°", "36.87° and 216.87°", "53.13° and 126.87°"], 0, "sin⁻¹(0.6) = 36.87°, and 180° − 36.87° = 143.13° has the same sine.", "m"),
 q("SSA: A = 110°, a = 8, b = 10. How many triangles?", ["0", "1", "2", "It can't be determined"], 0, "A is obtuse, so side a must be the longest; a ≤ b means no triangle.", "m"),
 q("SAS: a = 5, b = 7, C = 60°. Find c.", ["6.24", "8.60", "39.00", "4.36"], 0, "c² = 25 + 49 − 70 cos 60° = 39 → c = 6.24.", "k"),
 q("A triangle has sides 5, 6 and 7. What is its largest angle?", ["78.46°", "57.12°", "44.42°", "101.54°"], 0, "Across from 7: cos C = (25 + 36 − 49)/60 = 0.2 → C = 78.46°.", "k"),
 q("When should you use the Law of Cosines?", ["SAS or SSS", "AAS or ASA", "Only for right triangles", "SSA"], 0, "No side–angle pair is known in those cases.", "k"),
 q("What does the Law of Cosines become when C = 90°?", ["The Pythagorean theorem", "The Law of Sines", "Area = ½ab", "Nothing: it doesn't work for right triangles"], 0, "cos 90° = 0, leaving c² = a² + b².", "k"),
 q("After finding the third side with the Law of Cosines, which angle should you find next with the Law of Sines?", ["The smaller unknown angle", "The largest angle", "Any angle; it doesn't matter", "None; you must use the Law of Cosines again"], 0, "sin⁻¹ only returns acute angles, so it could give the wrong value for an obtuse angle. The smaller angle is always acute.", "k"),
 q("Two towers are 10 km apart. From one, a fire is 48° off the line between them; from the other, 71°. How far is the fire from the first tower?", ["10.81 km", "8.50 km", "11.84 km", "9.12 km"], 0, "Angle at the fire = 61°. Distance = 10 sin 71°/sin 61° = 10.81 km.", "w"),
 q("Two hikers walk 30 mi and 24 mi on paths that make a 115° angle. How far apart are they?", ["45.7 mi", "38.4 mi", "54.0 mi", "29.6 mi"], 0, "d² = 900 + 576 − 1440 cos 115° = 2084.6 → 45.7 mi.", "w"),
 q("A triangular lot has sides 120 ft and 150 ft with a 70° angle between them. What is its area?", ["8457 ft²", "9000 ft²", "16,914 ft²", "3078 ft²"], 0, "½(120)(150) sin 70° = 8457 ft².", "w"),
 q("Your calculator says sin 30 = −0.988. What's wrong?", ["It's in radian mode", "Nothing; that's correct", "It's in degree mode", "You need to use sin⁻¹"], 0, "In degree mode sin 30° = 0.5.", "r"),
])
close(20 * S(35), 11.47); close(D(atan(0.7)), 35.0); close(50 * tan(R(40)), 41.95); close(12 * S(70) / S(45), 15.95); close(20 * S(50) / S(60), 17.69)
close(D(asin(0.6)), 36.87); close(sqrt(39), 6.24); close(D(acos(0.2)), 78.46)

CHAL = check([
 q("A triangle has sides 8 and 10 and an area of 30. What could the angle between those sides be?", ["48.6° or 131.4°", "48.6° only", "41.4° only", "36.9° or 143.1°"], 0, "½(8)(10) sin C = 30 → sin C = 0.75. Both 48.6° and 180° − 48.6° = 131.4° have that sine.", "a"),
 q("SSA: A = 40°, a = 9, b = 12. Find every possible length of side c.", ["13.83 or 4.56", "13.83 only", "4.56 only", "10.97 or 6.20"], 0, "sin B = 12 sin 40°/9 = 0.857 → B = 58.99° or 121.01°. C = 81.01° or 18.99°, so c = 9 sin C/sin 40° = 13.83 or 4.56.", "m"),
 q("A parallelogram has sides 10 and 14 with a 65° angle between them. How long is its longer diagonal?", ["20.36", "13.33", "17.20", "24.00"], 0, "The longer diagonal is across the 115° angle: d² = 100 + 196 − 280 cos 115° = 414.3 → 20.36.", "k"),
 q("From A, the angle of elevation to a hilltop is 25°. After walking 300 m toward it, the angle is 38°. How tall is the hill?", ["347 m", "564 m", "140 m", "234 m"], 0, "Angle at the top = 13°. BT = 300 sin 25°/sin 13° = 563.6 m; height = 563.6 sin 38° = 347 m.", "w"),
 q("Ship A sails on a bearing of 040° at 20 km/h and ship B on a bearing of 160° at 15 km/h, both from the same port. How far apart are they after 3 hours?", ["91.2 km", "75.0 km", "52.7 km", "105.0 km"], 0, "The angle between the bearings is 120°. Sides 60 and 45: d² = 3600 + 2025 − 5400 cos 120° = 8325 → 91.2 km.", "w"),
 q("Find the area of a triangle with sides 7, 9 and 12.", ["31.3", "37.8", "26.0", "63.0"], 0, "Law of Cosines: C = 96.38°. Area = ½(7)(9) sin 96.38° = 31.3. (Heron's formula agrees: √(14·7·5·2) = 31.3.)", "a"),
 q("In an SSA setup with A = 30° and b = 10, which value of a (besides a ≥ 10) gives exactly one triangle?", ["5", "7", "4", "9"], 0, "a = h = 10 sin 30° = 5 gives a single right triangle.", "m"),
 q("A regular pentagon has sides of 6 and interior angles of 108°. How long is a diagonal?", ["9.71", "8.66", "11.41", "7.05"], 0, "Two sides and the 108° angle between them: d² = 36 + 36 − 72 cos 108° = 94.2 → 9.71.", "k"),
])
close(D(asin(0.75)), 48.59); close(9 * S(81.01) / S(40), 13.83); close(9 * S(18.99) / S(40), 4.56); close(sqrt(296 - 280 * C(115)), 20.36)
close(sqrt(8325), 91.24); close(0.5 * 63 * S(96.38), 31.3); close(sqrt(72 - 72 * C(108)), 9.71)

EXQ = check([
 q("A = 32°, B = 78°, a = 15. Find b.", ["27.69", "8.13", "22.43", "17.80"], 0, "b = 15 sin 78°/sin 32°.", "s", "calc"),
 q("a = 10, b = 13, C = 48°. Find c.", ["9.75", "16.40", "95.03", "11.21"], 0, "c² = 269 − 260 cos 48° = 95.03 → 9.75.", "k", "calc"),
 q("What is the largest angle of a triangle with sides 8, 10 and 15?", ["112.4°", "67.6°", "41.2°", "98.2°"], 0, "cos C = (64 + 100 − 225)/160 = −0.381 → 112.4°.", "k", "calc"),
 q("Find the area: sides 9 and 14 with a 35° angle between them.", ["36.14", "63.00", "51.61", "72.27"], 0, "½(9)(14) sin 35° = 36.14.", "a", "calc"),
 q("SSA: A = 42°, a = 6, b = 11. How many triangles?", ["0", "1", "2", "3"], 0, "h = 11 sin 42° = 7.36 > 6.", "m", "concept"),
 q("SSA: A = 42°, a = 9, b = 11. How many triangles?", ["2", "1", "0", "3"], 0, "7.36 < 9 < 11.", "m", "concept"),
 q("From the top of an 80 m cliff, the angle of depression to a boat is 28°. How far is the boat from the base of the cliff?", ["150.5 m", "42.5 m", "90.6 m", "170.4 m"], 0, "tan 28° = 80/x → x = 80/tan 28° = 150.5 m.", "r", "calc"),
 q("You know a, b and C (the angle between them). What do you use first?", ["Law of Cosines", "Law of Sines", "SOH-CAH-TOA", "The ambiguous case check"], 0, "SAS.", "k", "concept"),
 q("You know A, B and c. What's your first step?", ["Find C = 180° − A − B, then use the Law of Sines", "Law of Cosines", "Check for two triangles", "Find the area"], 0, "ASA: get the third angle so c has its pair.", "s", "concept"),
 q("Solving for angle B with the Law of Sines, which equation is right?", ["sin B = b sin A / a", "sin B = a sin A / b", "sin B = a b / sin A", "sin B = b / (a sin A)"], 0, "From a/sin A = b/sin B.", "s", "concept"),
 q("Two lighthouses are 12 mi apart. A ship is 40° off the line at the first and 55° off at the second. How far is the ship from the first lighthouse?", ["9.87 mi", "7.74 mi", "11.12 mi", "8.43 mi"], 0, "Angle at the ship = 85°. Distance = 12 sin 55°/sin 85° = 9.87 mi.", "w", "calc"),
 q("An isosceles triangle has two sides of 10 and a 40° angle between them. How long is the base?", ["6.84", "13.68", "9.40", "4.62"], 0, "b² = 100 + 100 − 200 cos 40° → 6.84.", "k", "calc"),
 q("Why can the SSA case give two triangles?", ["Because sin θ = sin(180° − θ)", "Because the Law of Sines is wrong for SSA", "Because angles can add to more than 180°", "Because cos is negative for obtuse angles"], 0, "Two angles, one acute and one obtuse, share the same sine.", "m", "concept"),
 q("Find the area of an equilateral triangle with side 6 using the sine formula.", ["15.59", "18.00", "31.18", "10.39"], 0, "½(6)(6) sin 60° = 15.59.", "a", "calc"),
 q("A triangle has sides 6 and 8 with a 90° angle between them. What does the Law of Cosines give for the third side?", ["10", "14", "2", "√28"], 0, "cos 90° = 0, so c² = 36 + 64 = 100.", "k", "concept"),
])
close(15 * S(78) / S(32), 27.69); close(sqrt(269 - 260 * C(48)), 9.75); close(D(acos(-61 / 160)), 112.41); close(0.5 * 126 * S(35), 36.14)
close(80 / tan(R(28)), 150.46); close(12 * S(55) / S(85), 9.87); close(sqrt(200 - 200 * C(40)), 6.84); close(0.5 * 36 * S(60), 15.59)

FRQS = [
 {"q": "In triangle ABC, A = 35°, a = 8 and b = 12.", "parts": [
  {"p": "(a) Find h = b sin A and use it to decide how many triangles are possible.", "rubric": [["h = 12 sin 35° ≈ 6.88", 1], ["6.88 < 8 < 12, so two triangles", 1]], "answer": "h ≈ 6.88. Since h < a < b, there are two triangles."},
  {"p": "(b) Find both possible values of B.", "rubric": [["sin B = 12 sin 35°/8 ≈ 0.860", 1], ["B ≈ 59.4° and B′ ≈ 120.6°", 1]], "answer": "sin B = 0.860 → B ≈ 59.4° or B′ = 180° − 59.4° ≈ 120.6°."},
  {"p": "(c) Solve both triangles (find C and c for each).", "rubric": [["C ≈ 85.6°, c ≈ 13.9", 1], ["C′ ≈ 24.4°, c′ ≈ 5.75", 1]], "answer": "Triangle 1: C = 85.6°, c = 8 sin 85.6°/sin 35° ≈ 13.9. Triangle 2: C′ = 24.4°, c′ = 8 sin 24.4°/sin 35° ≈ 5.75."},
  {"p": "(d) Find the area of the larger triangle.", "rubric": [["½ab sin C with C ≈ 85.6°", 1], ["≈ 47.9", 1]], "answer": "½(8)(12) sin 85.6° ≈ 47.9 square units."},
 ]},
 {"q": "A surveyor measures a triangular lot with sides 85 m, 110 m and 150 m.", "parts": [
  {"p": "(a) Find the largest angle of the lot.", "rubric": [["cos θ = (85² + 110² − 150²)/(2·85·110)", 1], ["θ ≈ 99.8°", 1]], "answer": "cos θ = −3175/18,700 = −0.170 → θ ≈ 99.8°."},
  {"p": "(b) Find the area of the lot.", "rubric": [["½(85)(110) sin 99.8°", 1], ["≈ 4607 m²", 1]], "answer": "½(85)(110) sin 99.8° ≈ 4607 m²."},
  {"p": "(c) Fencing costs $12 per meter. How much does it cost to fence the whole lot?", "rubric": [["Perimeter = 345 m", 1], ["$4140", 1]], "answer": "345 × 12 = $4140."},
  {"p": "(d) Find the angle across from the 85 m side.", "rubric": [["Law of Sines (or Cosines) set up correctly", 1], ["≈ 33.9°", 1]], "answer": "sin θ = 85 sin 99.8°/150 = 0.558 → θ ≈ 33.9°."},
 ]},
]

CONCEPT = check([
 q("When do you need the Law of Cosines instead of the Law of Sines?", ["When you don't know any angle-side pair (SAS or SSS)", "Always", "When the triangle is right", "When you know two angles"], 0, "The Law of Sines needs a matching angle and opposite side.", "k"),
 q("Why does ½ab sin C give the area?", ["b sin C is the height when a is the base", "sin C is always ½", "It's the Law of Sines", "Only for right triangles"], 0, "Area = ½ · base · height.", "a"),
 q("Why can SSA give two different triangles?", ["The side opposite the angle can swing to two positions and still reach", "Because sine is positive in two quadrants only for right angles", "It can't", "Because of rounding"], 0, "Sine of B and 180° − B are equal.", "m"),
 q("If C = 90°, what happens to the Law of Cosines?", ["It becomes a² + b² = c² because cos 90° = 0", "It stops working", "It becomes the Law of Sines", "c = a + b"], 0, "The correction term is 0.", "k"),
 q("In any triangle, the biggest angle is across from…", ["the longest side", "the shortest side", "the base", "the height"], 0, "Bigger opening, longer side.", "s"),
 q("Why must you check for a second triangle in SSA but not AAS?", ["In AAS the third angle is fixed, so the triangle is fixed", "AAS has two triangles", "SSA never has two", "Because of the Law of Cosines"], 0, "Two angles lock the shape.", "m"),
])

CH = [
 chapter("overview-m4", "Overview", "Overview", [topic("core-m4", "Core ideas", CORE)]),
 chapter("rt-ch-m4", "Right-Triangle Review", "Review: SOH-CAH-TOA", [RT]),
 chapter("area-ch-m4", "Area with Sine", "Area", [AREA]),
 chapter("los-ch-m4", "4.1 Law of Sines", "4.1 Sines", [LOS]),
 chapter("ssa-ch-m4", "4.2 The Ambiguous Case", "4.2 SSA", [SSA]),
 chapter("loc-ch-m4", "4.3 Law of Cosines", "4.3 Cosines", [LOC]),
 chapter("choose-ch-m4", "Choosing & Applications", "Applications", [CHOOSE, APPS]),
 chapter("review-ch-m4", "Review", "Review", [REVIEW]),
]
from ti_guide import unit4_chapter
CH.append(unit4_chapter())
build_m3c("m3c-4", 4, "Modeling with Geometry: Triangles", 'Solving<br><span class="hl">Any Triangle</span>',
  f"Area with sine, the Law of Sines (AAS and ASA), the ambiguous SSA case, the Law of Cosines (SAS and SSS) and application problems, plus a right-triangle trig review. Drag-the-corner triangle labs, step-by-step examples, {len(PQ) + len(CHAL)} practice questions and a timed practice test.",
  "Math 3C Unit 4: area of a triangle with sine, Law of Sines, the ambiguous case and Law of Cosines, with interactive triangles and practice.",
  CH, PQ, CHAL, EXQ, FRQS, TAGS, minutes=(30, 25), calc_note="Calculator in degree mode. ", concept=CONCEPT)
