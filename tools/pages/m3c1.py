"""Math 3C Unit 1: Quadratics (plus radicals, absolute value, piecewise functions, domain and range)."""
from m3c_common import *
from math import sqrt
TAGS = {"f": "Factoring", "s": "Solving & complex", "g": "Graphs", "r": "Radicals", "a": "Absolute value", "p": "Piecewise & functions"}
close((3 + sqrt(37)) / 2, 4.54); close((3 - sqrt(37)) / 2, -1.54); close(1 + sqrt(6), 3.45); close(1 - sqrt(6), -1.45)

CORE = f'''<p>A quadratic is any function with an x² term as its highest power: y = ax² + bx + c. Its graph is a parabola, and solving ax² + bx + c = 0 means finding where that parabola crosses the x-axis. This unit is about getting those answers four different ways, plus three tools you'll keep using all year: radicals, absolute value and piecewise functions.</p>
{eq("y = a(x − h)² + k &nbsp;&nbsp;&nbsp; x = (−b ± √(b² − 4ac)) / 2a")}
{lab(title="Vertex form lab", sub="y = a(x − h)² + k. Negative a flips it; bigger |a| makes it narrower.", x=[-8, 8], y=[-8, 10], gx=1, gy=1, params={"a": [-3, 3, 0.1, 1, "a"], "h": [-5, 5, 0.5, 1, "h"], "k": [-6, 6, 0.5, -3, "k"]}, fns=[fn("a*(x-h)^2+k", "y = a(x − h)² + k")], dots=[["h", "k", "vertex ({h}, {k})", "#EA580C"]])}
{mini(("Learning targets", "<ul><li>Factor a quadratic.</li><li>Solve quadratics by graphing, square roots, factoring and the quadratic formula, including complex solutions.</li><li>Graph a quadratic from vertex form.</li><li>Solve and graph absolute value equations and functions.</li><li>Graph, write and interpret piecewise functions; write absolute value as piecewise.</li><li>Find function values, domain and range.</li></ul>"), ("Also in this unit", "Using the graphing calculator (calc zero and calc intersect) and operations with radicals."))}'''

FACT = topic("fact-m1", "Factoring", f'''
{plain("Factoring is multiplication run backwards. (x + 7)(x − 2) multiplies out to x² + 5x − 14, so factoring x² + 5x − 14 just means finding the two pieces that were multiplied. Why bother? Because if two things multiply to 0, one of them has to be 0. That's how factoring solves equations.")}
<p>Work down this list every time:</p>
<ol class="steps"><li><b>GCF first.</b> 4x² − 12x = 4x(x − 3).</li><li><b>Two terms?</b> Difference of squares: a² − b² = (a + b)(a − b). x² − 49 = (x + 7)(x − 7). (A <i>sum</i> of squares doesn't factor over the reals.)</li><li><b>Three terms with a = 1?</b> Find two numbers that multiply to c and add to b. x² + 5x − 14 = (x + 7)(x − 2).</li><li><b>Three terms with a ≠ 1?</b> AC method (below).</li><li><b>Check</b> by multiplying back out.</li></ol>
{steps("AC method: 6x² + 7x − 3", [
 ("a|a · c = 6 · (−3) = −18|s", "Multiply a and c."),
 ("b|9 · (−2) = −18, 9 + (−2) = 7|v", "Two numbers that multiply to −18 and add to 7."),
 ("c|6x² + 9x − 2x − 3|e", "Split the middle term."),
 ("d|3x(2x + 3) − 1(2x + 3)|e", "Factor each pair."),
 ("e|(3x − 1)(2x + 3)|g", "Pull out the common binomial."),
])}
{box("tip", "Perfect squares", "x² + 10x + 25 = (x + 5)². Spot them: first and last terms are squares and the middle is 2 × (√first)(√last).")}
''', pill=("p", "1.1"), sub="GCF, difference of squares, trinomials, AC method.")

GRAPH = topic("graph-m1", "Graphing quadratics", f'''
{plain("Every parabola is just y = x² that's been slid around and stretched. Vertex form tells you exactly how: h slides it left/right, k slides it up/down, and a stretches or flips it. So the vertex (h, k) is where the bottom (or top) of the U moved to.")}
{howto("graph y = a(x − h)² + k by hand", ["Plot the vertex (h, k).", "From the vertex, go right 1 and up a. Go left 1 and up a. (That's because (±1)² = 1.)", "From the vertex, go right 2 and up 4a. Go left 2 and up 4a. (Because (±2)² = 4.)", "Connect the dots with a smooth U."])}
<p>In <b>vertex form</b> y = a(x − h)² + k you can read the graph right off the equation:</p>
{table(["Piece", "Tells you"], [["(h, k)", "the vertex (careful: x − h means h is positive when you see a minus)"], ["x = h", "the axis of symmetry"], ["a > 0 / a < 0", "opens up (minimum) / opens down (maximum)"], ["|a| > 1 / |a| < 1", "narrower / wider than y = x²"]])}
{worked("Graph y = −2(x − 1)² + 8. Give the vertex, axis, max or min, zeros and y-intercept.", "Vertex (1, 8), axis x = 1, opens down so the maximum is 8. Zeros: −2(x − 1)² + 8 = 0 → (x − 1)² = 4 → x = −1 or 3. y-intercept: −2(1) + 8 = 6.")}
<p>From <b>standard form</b> y = ax² + bx + c, the vertex is at x = −b/(2a); plug that x back in for y.</p>
{worked("Find the vertex of y = x² − 6x + 5.", "x = −(−6)/(2·1) = 3. y = 9 − 18 + 5 = −4. Vertex (3, −4).")}
''', pill=("g", "Graphs"), sub="Vertex form: read the vertex, the direction and the width.")

SOLVE = topic("solve-m1", "Solving quadratics (real and complex solutions)", f'''
{table(["Method", "Best when", "Example"], [["Square roots", "no x term: ax² + c = 0 or (x − h)² = k", "(x − 3)² = 16 → x = 3 ± 4 → 7, −1"], ["Factoring", "it factors nicely", "x² + 5x − 14 = 0 → x = −7, 2"], ["Quadratic formula", "always works", "x² − 2x − 5 = 0 → x = 1 ± √6"], ["Graphing", "you need decimals fast", "the x-intercepts are the solutions"]])}
{steps("Quadratic formula: x² − 4x + 13 = 0", [
 ("a|a = 1, b = −4, c = 13|s", "Read off a, b, c."),
 ("b|x = (4 ± √(16 − 52)) / 2|v", "Plug in: −b = 4, b² − 4ac = 16 − 52."),
 ("c|x = (4 ± √(−36)) / 2|e", "Negative under the root: complex solutions."),
 ("d|x = (4 ± 6i) / 2|e", "√(−36) = 6i."),
 ("e|x = 2 ± 3i|g", "Two complex solutions."),
])}
{howto("pick a method", ["No x term (like 2x² − 50 = 0)? <b>Square roots</b>: get x² alone, then ± √.", "Looks like it factors? <b>Factor</b>, set each piece = 0.", "Ugly numbers or doesn't factor? <b>Quadratic formula</b>. Always works.", "Need decimals or a check? <b>Graph</b> it (calc zero)."])}
{trap("Before you do anything, get everything on one side so it equals 0. 3x² − 18x + 11 = −5x + 7 becomes 3x² − 13x + 4 = 0 first. Factoring only works when one side is 0.")}
<h4>Imaginary and complex numbers</h4>
{plain("No real number squared gives a negative, so mathematicians made up one: i, where i² = −1. Complex answers mean the parabola never touches the x-axis. The equation has answers, they just aren't points on the graph.")}
<p>i = √(−1), so i² = −1. √(−25) = 5i. A complex number looks like a + bi. When b² − 4ac &lt; 0 the parabola never touches the x-axis and the solutions come in a pair a ± bi.</p>
{table(["Discriminant b² − 4ac", "Solutions", "Graph"], [["positive", "2 real", "crosses the x-axis twice"], ["zero", "1 real (double root)", "touches the axis at the vertex"], ["negative", "2 complex (a ± bi)", "never touches the axis"]])}
{lab(title="Slide c and watch the solutions", sub="y = x² + bx + c. When the discriminant goes negative, the real zeros disappear.", x=[-8, 8], y=[-8, 10], gx=1, gy=1, params={"c": [-6, 8, 0.25, 2, "c"], "b": [-6, 6, 0.5, -3, "b"]}, fns=[fn("x^2+b*x+c", "y = x² + bx + c")], read=[["b² − 4ac =", "b^2-4*c"]], dots=[["(-b+sqrt(b^2-4*c))/2", "0", "", "#059669"], ["(-b-sqrt(b^2-4*c))/2", "0", "", "#059669"]])}
{worked("Solve 2x² + 18 = 0.", "2x² = −18 → x² = −9 → x = ±3i.")}
''', pill=("p", "1.2"), sub="Four methods, and what to do when b² − 4ac is negative.")

CALC = topic("calc-m1", "1.3 Solving with the graphing calculator", f'''
{plain("The calculator can't do algebra, but it can find exactly where a graph crosses something. The solutions of an equation are the x-values where the graph hits zero (calc zero), or where two graphs meet (calc intersect).")}
<h4>Calc zero (TI-84)</h4>
<ol class="steps"><li>Get the equation equal to 0 and type the left side into <b>Y=</b>.</li><li><b>GRAPH</b> (use <b>ZOOM 6</b> or adjust the window until you see the crossings).</li><li><b>2nd TRACE → 2: zero</b>.</li><li>Left bound: move left of one crossing, ENTER. Right bound: move right of it, ENTER. Guess: ENTER.</li><li>Repeat for the other crossing.</li></ol>
{worked("Solve x² − 3x − 7 = 0 on the calculator.", "Y1 = x² − 3x − 7. Calc zero gives x ≈ <b>−1.54</b> and x ≈ <b>4.54</b>. (Exact: (3 ± √37)/2.)")}
<h4>Calc intersect</h4>
<ol class="steps"><li>Put each side in its own line: Y1 = left side, Y2 = right side.</li><li><b>2nd TRACE → 5: intersect</b>, ENTER, ENTER, then move near the crossing and ENTER.</li><li>The x-value is the solution.</li></ol>
{worked("Solve x² = 2x + 5.", "Y1 = x², Y2 = 2x + 5. Intersect: x ≈ <b>−1.45</b> and x ≈ <b>3.45</b> (exact 1 ± √6).")}
{box("tip", "Checking answers", "Type your factored or formula answers into Y1 with the table (2nd GRAPH) or plug them in to check they give 0.")}
''', pill=("p", "1.3"), sub="Calc zero and calc intersect, step by step.")

RAD = topic("rad-m1", "1.4 Operations with radicals", f'''
{plain("A radical is in simplest form when nothing inside is a perfect square factor. Think of √72 as √36 · √2: the √36 comes out as a 6, and the √2 has to stay inside. Like radicals add like like terms: 3√2 + 10√2 = 13√2, the same way 3x + 10x = 13x.")}
{table(["Skill", "Example"], [["Simplify: pull out perfect squares", "√72 = √(36 · 2) = 6√2"], ["Add/subtract like radicals only", "3√2 + 5√8 = 3√2 + 10√2 = 13√2"], ["Multiply: multiply the insides", "√6 · √15 = √90 = 3√10"], ["Conjugates", "(2 + √3)(2 − √3) = 4 − 3 = 1"], ["Rationalize the denominator", "6/√3 = 6√3/3 = 2√3"], ["Negative inside", "√(−48) = i√48 = 4i√3"]])}
{steps("Simplify √75 + √12", [
 ("a|√75 = √(25 · 3) = 5√3|s", "Biggest perfect-square factor of 75 is 25."),
 ("b|√12 = √(4 · 3) = 2√3|v", "Biggest perfect-square factor of 12 is 4."),
 ("c|5√3 + 2√3 = 7√3|g", "Now they're like radicals: add the outsides."),
])}
{box("tip", "Exact vs. approximate", "Exact answers keep the radical (7√3); approximate answers are decimals (12.12). Your tests often want both.")}
''', pill=("p", "1.4"), sub="Simplify, combine, multiply, rationalize.")

ABS = topic("abs-m1", "Absolute value equations and graphs", f'''
{plain("|x| = 5 asks: which numbers are 5 steps from zero? Two of them: 5 and −5. That's why absolute value equations usually give two answers. And no number is −2 steps from zero, so |x| = −2 has none.")}
<p>|x| is the distance from 0, so it's never negative. To solve, <b>isolate the absolute value first</b>, then split into two equations.</p>
{steps("Solve |2x + 1| − 4 = 3", [
 ([["a", "|2x + 1| = 7", "s"]], "Add 4: isolate the absolute value first."),
 ([["b", "2x + 1 = 7", "v"], ["c", "or", ""], ["d", "2x + 1 = −7", "v"]], "Split into two cases: the inside is 7 or −7."),
 ([["e", "x = 3", "g"], ["c", "or", ""], ["f", "x = −4", "g"]], "Solve each one."),
])}
<ul><li>|x − 3| = 5 → x = 8 or −2.</li><li>|x| = −2 → <b>no solution</b> (distance can't be negative).</li><li>If there's an x on the other side, <b>check both answers</b>: |x + 2| = 2x − 1 gives x = 3 (works) and x = −1/3, which makes the right side negative, so it's extraneous.</li></ul>
<h4>Graphing y = a|x − h| + k</h4>
<p>A V shape with its corner (vertex) at (h, k). The slopes of the two sides are a and −a. Negative a flips it upside down.</p>
{lab(title="Absolute value lab", sub="y = a|x − h| + k", x=[-8, 8], y=[-8, 8], gx=1, gy=1, params={"a": [-3, 3, 0.25, 1, "a"], "h": [-5, 5, 0.5, 2, "h"], "k": [-5, 5, 0.5, -3, "k"]}, fns=[fn("a*abs(x-h)+k", "y = a|x − h| + k")], dots=[["h", "k", "vertex ({h}, {k})", "#EA580C"]])}
''', pill=("a", "Abs"), sub="Isolate, split, check.")

PIECE = topic("piece-m1", "Piecewise functions, domain and range", f'''
{plain("A piecewise function is like a phone plan: one price rule for the first few gigabytes, another rule after that. The x-value tells you which rule you're in. Only use one rule at a time.")}
<p>A piecewise function uses different rules on different parts of the x-axis. To evaluate, find which piece the x-value belongs to, then use only that rule.</p>
{eq("f(x) = { x + 2 if x &lt; 1; −x + 5 if x ≥ 1 }")}
{lab(title="Piecewise graph", sub="Open dot: that endpoint is not included (<). Closed dot: it is (≤ or ≥).", x=[-6, 7], y=[-4, 7], gx=1, gy=1, fns=[fn("x+2", "x + 2, x < 1", dom=["-6", "1"]), fn("-x+5", "−x + 5, x ≥ 1", dom=["1", "7"], c="#EA580C")], dots=[["1", "3", "open at (1, 3)", "open"], ["1", "4", "closed at (1, 4)", "#EA580C"]])}
{worked("For the function above, find f(−2), f(1) and f(4).", "f(−2): −2 &lt; 1, so use x + 2 → 0. f(1): 1 ≥ 1, so use −x + 5 → 4. f(4) = −4 + 5 = 1.")}
<h4>Writing a piecewise function from a graph</h4>
<ol class="steps"><li>Find where the graph changes (the break points).</li><li>Write the equation of each piece (slope-intercept for lines).</li><li>Use &lt; or ≤ to match open and closed dots.</li></ol>
<h4>Absolute value as piecewise</h4>
<p>|x − 2| = x − 2 when x ≥ 2, and −(x − 2) = −x + 2 when x &lt; 2. The break is at the vertex.</p>
<h4>Domain and range</h4>
<p><b>Domain</b>: all the x-values the graph uses (read left to right). <b>Range</b>: all the y-values (read bottom to top). Write them as inequalities or in interval notation, using ( ) for open ends and [ ] for closed ones.</p>
{worked("Give the domain and range of y = −2(x − 1)² + 8.", "Domain: all real numbers, (−∞, ∞). Range: y ≤ 8, (−∞, 8], since the maximum is the vertex height.")}
{box("tip", "Interpreting a piecewise graph", "In word problems (a phone plan, a parking garage, a car speeding up then cruising), each piece is a different stage. Read what the slope and the break points mean in the story.")}
''', pill=("p", "Functions"), sub="Pick the piece, then evaluate; read domain and range off the graph.")

REVIEW = topic("review-m1", "Review sheet", f'''
{table(["Topic", "Remember"], [["Factoring", "GCF → difference of squares → trinomial / AC method → check"], ["Vertex form", "y = a(x − h)² + k: vertex (h, k), a sets direction and width"], ["Quadratic formula", "x = (−b ± √(b² − 4ac))/2a"], ["Discriminant", "+ two real, 0 one real, − two complex"], ["i", "i = √−1, i² = −1"], ["Radicals", "Simplify before adding; rationalize denominators"], ["Absolute value", "Isolate, split into two, check for extraneous answers"], ["Piecewise", "Pick the piece from the x-value; open vs. closed dots"], ["Domain / range", "x-values left to right / y-values bottom to top"]])}
<h4>Common mistakes</h4>
<ul><li>Reading the vertex of y = (x + 3)² − 1 as (3, −1). It's (−3, −1).</li><li>Forgetting the ± when you take a square root.</li><li>Writing √(−9) = −3 instead of 3i.</li><li>Splitting an absolute value before isolating it.</li><li>Adding unlike radicals: √2 + √3 ≠ √5.</li></ul>
''', sub="The whole unit on one screen.")

PQ = check([
 q("Factor x² + 5x − 14.", ["(x + 7)(x − 2)", "(x − 7)(x + 2)", "(x + 14)(x − 1)", "(x + 5)(x − 14)"], 0, "7 × (−2) = −14 and 7 + (−2) = 5.", "f"),
 q("Factor 6x² + 7x − 3.", ["(3x − 1)(2x + 3)", "(3x + 1)(2x − 3)", "(6x − 1)(x + 3)", "(2x − 1)(3x + 3)"], 0, "AC = −18: 9 and −2. 6x² + 9x − 2x − 3 = 3x(2x + 3) − 1(2x + 3).", "f"),
 q("Factor completely: 2x² − 50.", ["2(x + 5)(x − 5)", "(2x + 10)(x − 5)", "2(x − 5)²", "(x + 5)(2x − 10)"], 0, "GCF 2, then difference of squares.", "f"),
 q("Which does NOT factor over the real numbers?", ["x² + 16", "x² − 16", "x² + 8x + 16", "x² − 8x + 16"], 0, "A sum of squares doesn't factor (its zeros are ±4i).", "f"),
 q("What is the vertex of y = −2(x − 1)² + 8?", ["(1, 8)", "(−1, 8)", "(8, 1)", "(1, −8)"], 0, "y = a(x − h)² + k with h = 1, k = 8.", "g"),
 q("What is the vertex of y = (x + 3)² − 1?", ["(−3, −1)", "(3, −1)", "(3, 1)", "(−1, −3)"], 0, "x + 3 = x − (−3), so h = −3.", "g"),
 q("Find the vertex of y = x² − 6x + 5.", ["(3, −4)", "(−3, 32)", "(6, 5)", "(3, 4)"], 0, "x = −b/2a = 3; y = 9 − 18 + 5 = −4.", "g"),
 q("Solve (x − 3)² = 16.", ["x = 7 or −1", "x = 7 only", "x = 19 or −13", "x = 4 or −4"], 0, "x − 3 = ±4.", "s"),
 q("Solve x² + 5x − 14 = 0.", ["x = −7 or 2", "x = 7 or −2", "x = −14 or 1", "x = 5 or −14"], 0, "(x + 7)(x − 2) = 0.", "s"),
 q("Solve x² − 4x + 13 = 0.", ["x = 2 ± 3i", "x = −2 ± 3i", "x = 2 ± 3", "x = 4 ± 6i"], 0, "(4 ± √(16 − 52))/2 = (4 ± 6i)/2.", "s"),
 q("Solve 2x² + 18 = 0.", ["x = ±3i", "x = ±3", "x = ±9i", "no solution"], 0, "x² = −9 → x = ±3i.", "s"),
 q("The discriminant of a quadratic is −20. How many times does its graph cross the x-axis?", ["0", "1", "2", "It depends on a"], 0, "Negative discriminant: two complex solutions, no x-intercepts.", "s"),
 q("Simplify √72.", ["6√2", "2√18", "36√2", "8√9"], 0, "72 = 36 × 2.", "r"),
 q("Simplify 3√2 + 5√8.", ["13√2", "8√10", "8√2", "3√2 + 10√8"], 0, "5√8 = 10√2, then 3 + 10 = 13.", "r"),
 q("Rationalize 6/√3.", ["2√3", "6√3", "√2", "3√6"], 0, "6√3/3 = 2√3.", "r"),
 q("Simplify √(−48).", ["4i√3", "−4√3", "16i√3", "4√3"], 0, "√(−1)·√(16·3) = 4i√3.", "r"),
 q("Solve |x − 3| = 5.", ["x = 8 or −2", "x = 8 only", "x = 2 or −8", "no solution"], 0, "x − 3 = 5 or x − 3 = −5.", "a"),
 q("Solve |2x + 1| − 4 = 3.", ["x = 3 or −4", "x = 3 or −3", "x = 1 or −1", "x = 3.5 or −4.5"], 0, "|2x + 1| = 7 → x = 3 or −4.", "a"),
 q("Solve |x + 4| = −6.", ["No solution", "x = 2 or −10", "x = −10", "x = 2"], 0, "An absolute value can't be negative.", "a"),
 q("Where is the vertex of y = −|x − 2| + 5, and which way does it open?", ["(2, 5), opens down", "(−2, 5), opens down", "(2, 5), opens up", "(5, 2), opens down"], 0, "a = −1 flips the V.", "a"),
 q("f(x) = x + 2 for x < 1 and −x + 5 for x ≥ 1. Find f(1).", ["4", "3", "5", "6"], 0, "1 ≥ 1 uses the second rule: −1 + 5.", "p"),
 q("Write |x − 2| as a piecewise function.", ["x − 2 for x ≥ 2; −x + 2 for x < 2", "x − 2 for x < 2; x + 2 for x ≥ 2", "−x − 2 for x ≥ 2; x − 2 for x < 2", "x + 2 for all x"], 0, "The break is at the vertex, x = 2.", "p"),
 q("What is the range of y = −2(x − 1)² + 8?", ["y ≤ 8", "y ≥ 8", "all real numbers", "x ≤ 1"], 0, "Opens down from a maximum of 8.", "p"),
 q("On the calculator, which menu finds where a graph crosses the x-axis?", ["2nd TRACE → zero", "2nd TRACE → maximum", "ZOOM → square", "2nd GRAPH → table"], 0, "Calc zero finds x-intercepts; intersect finds where two graphs meet.", "s"),
])

CHAL = check([
 q("For what value of k does x² + kx + 9 = 0 have exactly one real solution (k > 0)?", ["6", "3", "9", "18"], 0, "b² − 4ac = k² − 36 = 0 → k = 6.", "s"),
 q("Solve |x + 2| = 2x − 1.", ["x = 3 only", "x = 3 or −1/3", "x = −1/3 only", "no solution"], 0, "x = 3 checks; x = −1/3 makes the right side negative, so it's extraneous.", "a"),
 q("Write the quadratic in vertex form with vertex (2, −3) that passes through (4, 5).", ["y = 2(x − 2)² − 3", "y = (x − 2)² − 3", "y = 2(x + 2)² − 3", "y = 4(x − 2)² − 3"], 0, "5 = a(2)² − 3 → a = 2.", "g"),
 q("Simplify (3 + √5)(3 − √5) + √20.", ["4 + 2√5", "4", "14 + 2√5", "9 − √5"], 0, "9 − 5 = 4, and √20 = 2√5.", "r"),
 q("A parking garage charges $3 for up to 2 hours and $2 for each additional hour (or part). What is the cost for 4.5 hours?", ["$9", "$7", "$12", "$9.50"], 0, "First 2 hours: $3. Then 2.5 hours rounds up to 3 extra hours: $6. Total $9.", "p"),
 q("Which quadratic has solutions 1 ± 2i?", ["x² − 2x + 5 = 0", "x² + 2x + 5 = 0", "x² − 2x − 3 = 0", "x² + 5 = 0"], 0, "(x − 1)² = −4 → x² − 2x + 1 + 4 = 0.", "s"),
])

EXQ = check([
 q("Factor x² − 49.", ["(x + 7)(x − 7)", "(x − 7)²", "(x + 7)²", "(x − 49)(x + 1)"], 0, "Difference of squares.", "f", "concept"),
 q("Factor 3x² − 10x − 8.", ["(3x + 2)(x − 4)", "(3x − 2)(x + 4)", "(3x − 4)(x + 2)", "(x − 8)(3x + 1)"], 0, "AC = −24: −12 and 2.", "f", "calc"),
 q("Solve x² − 2x − 5 = 0.", ["1 ± √6", "−1 ± √6", "1 ± 2√6", "2 ± √6"], 0, "(2 ± √24)/2 = 1 ± √6.", "s", "calc"),
 q("Solve x² + 6x + 13 = 0.", ["−3 ± 2i", "3 ± 2i", "−3 ± 4i", "−6 ± 2i"], 0, "(−6 ± √(36 − 52))/2 = (−6 ± 4i)/2.", "s", "calc"),
 q("What is the axis of symmetry of y = 3(x + 4)² − 2?", ["x = −4", "x = 4", "x = −2", "y = −2"], 0, "h = −4.", "g", "concept"),
 q("A parabola opens down with vertex (−1, 6). What is its range?", ["y ≤ 6", "y ≥ 6", "x ≤ −1", "all real numbers"], 0, "The vertex is the highest point.", "p", "concept"),
 q("Simplify √50 − √18.", ["2√2", "√32", "4√2", "8√2"], 0, "5√2 − 3√2.", "r", "calc"),
 q("Simplify 10/√5.", ["2√5", "√50", "5√2", "10√5"], 0, "10√5/5.", "r", "calc"),
 q("Solve |3x − 6| = 9.", ["x = 5 or −1", "x = 5 only", "x = 1 or −5", "x = 3 or −3"], 0, "3x − 6 = ±9.", "a", "calc"),
 q("Which describes y = 2|x + 1| − 3?", ["V with vertex (−1, −3), opening up, slopes ±2", "V with vertex (1, −3), opening up", "V with vertex (−1, −3), opening down", "V with vertex (−3, −1), slopes ±2"], 0, "h = −1, k = −3, a = 2.", "a", "concept"),
 q("f(x) = x² for x ≤ 0 and 2x + 1 for x > 0. Find f(−3) + f(3).", ["16", "2", "14", "4"], 0, "9 + 7.", "p", "calc"),
 q("How many real solutions does 4x² − 4x + 1 = 0 have?", ["1", "0", "2", "infinitely many"], 0, "Discriminant 16 − 16 = 0.", "s", "concept"),
])

FRQS = [
 {"q": "Consider f(x) = −(x − 2)² + 9.", "parts": [
  {"p": "(a) Give the vertex, axis of symmetry and whether it has a maximum or minimum.", "rubric": [["Vertex (2, 9), axis x = 2", 1], ["Maximum of 9 (opens down)", 1]], "answer": "Vertex (2, 9), axis x = 2, maximum 9."},
  {"p": "(b) Find the zeros by the square root method.", "rubric": [["(x − 2)² = 9", 1], ["x = 5 or x = −1", 1]], "answer": "(x − 2)² = 9 → x − 2 = ±3 → x = 5 or −1."},
  {"p": "(c) State the domain and range.", "rubric": [["Domain: all real numbers", 1], ["Range: y ≤ 9", 1]], "answer": "Domain (−∞, ∞); range (−∞, 9]."},
  {"p": "(d) Solve f(x) = 13 and explain what the answer means for the graph.", "rubric": [["(x − 2)² = −4 → x = 2 ± 2i", 1], ["The graph never reaches y = 13 (above the maximum)", 1]], "answer": "−(x − 2)² = 4 → x = 2 ± 2i. Complex answers: the parabola never reaches 13 because its maximum is 9."},
 ]},
]

CONCEPT = check([
 q("Why does factoring help solve x² + 5x − 14 = 0?", ["If (x + 7)(x − 2) = 0, one of the factors must be 0", "Factoring makes the numbers smaller", "It turns it into a linear equation automatically", "It finds the vertex"], 0, "Zero product property: the only way a product is 0 is if a factor is 0.", "f"),
 q("The solutions of ax² + bx + c = 0 are the same as…", ["the x-intercepts of y = ax² + bx + c", "the y-intercept", "the vertex", "the axis of symmetry"], 0, "Solving = 0 means finding where y is 0.", "s"),
 q("A quadratic has complex solutions 3 ± 2i. What does its graph do?", ["It never crosses the x-axis", "It crosses at x = 3", "It crosses at x = 3 and x = 2", "It touches the axis once"], 0, "Complex solutions = no x-intercepts.", "s"),
 q("Why does |x| = −4 have no solution?", ["Distance from zero can't be negative", "You can't take the absolute value of a negative", "−4 is not an integer", "It has one solution, x = −4"], 0, "|x| is a distance.", "a"),
 q("In y = (x − 4)² + 1, why is the vertex at x = +4 and not −4?", ["x = 4 is what makes (x − 4)² equal 0, its smallest value", "The sign is always positive", "Because k = 1", "It's at −4"], 0, "The square is smallest (0) when x − 4 = 0.", "g"),
 q("Why can you add 3√2 + 5√2 but not 3√2 + 5√3?", ["Only like radicals combine, the same way 3x + 5x works but 3x + 5y doesn't", "You can add both", "Because 2 is prime", "Because 3 is odd"], 0, "√2 acts like a variable.", "r"),
 q("In a piecewise function, what does an open dot at x = 1 mean?", ["That piece does not include x = 1", "The function is undefined everywhere", "x = 1 is a zero", "The graph is vertical there"], 0, "Open = not included (< or >).", "p"),
 q("A parabola opens down from a vertex at (2, 7). Why is the range y ≤ 7?", ["7 is the highest point; every other y is below it", "The domain is x ≤ 2", "Parabolas always have range y ≤ k", "Because a > 0"], 0, "The vertex is the maximum.", "p"),
])

CH = [
 chapter("overview-m1", "Overview", "Overview", [topic("core-m1", "Core ideas", CORE)]),
 chapter("fact-ch-m1", "Factoring", "Factoring", [FACT]),
 chapter("graph-ch-m1", "Graphing Quadratics", "Graphing", [GRAPH]),
 chapter("solve-ch-m1", "Solving (Real & Complex)", "Solving", [SOLVE]),
 chapter("calc-ch-m1", "Graphing Calculator", "Calculator", [CALC]),
 chapter("rad-ch-m1", "Radicals", "Radicals", [RAD]),
 chapter("abs-ch-m1", "Absolute Value", "Abs value", [ABS]),
 chapter("piece-ch-m1", "Piecewise, Domain & Range", "Piecewise", [PIECE]),
 chapter("review-ch-m1", "Review", "Review", [REVIEW]),
]
build_m3c("m3c-1", 1, "Quadratics", 'Quadratics<br><span class="hl">&amp; Functions</span>',
  f"Factoring, vertex form, solving with real and complex answers, the graphing calculator, radicals, absolute value and piecewise functions. Live graphs, step-by-step examples, {len(PQ) + len(CHAL)} practice questions and a practice test.",
  "Math 3C Unit 1: factoring, graphing and solving quadratics (including complex solutions), radicals, absolute value and piecewise functions.",
  CH, PQ, CHAL, EXQ, FRQS, TAGS, minutes=(24, 15), concept=CONCEPT)
