"""My class, Unit 1: 1-D Kinematics (g = 9.8 m/s²)."""
import math
from gen_unit import *
from class_extra import extras, U1
from class_common import S, class_page, ext_link, CLASS_G_NOTE, APChapters, svg_graph
g = 9.8
close(30 / 3.6, 8.33); close(60 / 3.6, 16.67); close(80 / 3.6, 22.22); close(100 / 3.6, 27.78); close(25 * 3.6, 90); close(60 * 0.447, 26.8)
close(math.sqrt(2 * 45 / g), 3.03); close(g * math.sqrt(2 * 45 / g), 29.7)
close(15 / g, 1.53); close(15 ** 2 / (2 * g), 11.48); close(2 * 15 / g, 3.06)
close((-5 + math.sqrt(25 + 4 * 4.9 * 20)) / 9.8, 1.574); close(5 + g * 1.574, 20.4)
close(20 * 3 - 4.9 * 9, 15.9); close(20 - g * 3, -9.4)
close(math.sqrt(2 * 0.18 / g), 0.192); close(g * 0.31, 3.04); close(g * 0.62 ** 2 / 8, 0.471)
close(3 / 0.65, 4.62)

AP = APChapters()
CORE = f'''<p>Kinematics describes motion in a straight line without asking what causes it: where something is (position), how fast and which way it's going (velocity), and how quickly that velocity changes (acceleration). Every problem in this unit uses the same few ideas: the definitions, the four kinematics equations, and the three motion graphs.</p>
{eq("v = Δx/Δt &nbsp;&nbsp;&nbsp; a = Δv/Δt")}
{sim(S({"type": "motion", "v0": 2, "a": 1.5, "T": 4}), "Position, velocity and acceleration graphs drawn together as the cart moves")}
<div class="grid2"><div class="mini"><h4>What's in this unit</h4><p>Distance vs. displacement and speed vs. velocity, the four kinematics equations, x–t, v–t and a–t graphs (slopes and areas), drawing one graph from another, free fall with g = −9.8 m/s², and unit conversions like km/h to m/s.</p></div>
<div class="mini"><h4>Your labs</h4><p>Buggy Lab, the motion graph scavenger hunt, Reaction Time, Hang Time (Jump Around), and the Motion Detector Lab are all explained in the Labs chapter, with sample data worked out.</p></div></div>
{box("plain", "g in this unit", CLASS_G_NOTE)}'''

UNITS = topic("units-c1", "Unit conversions", f'''
<p>Physics answers need SI units: meters, seconds, kilograms. Speeds given in km/h have to become m/s before you use them in an equation.</p>
{eq("km/h ÷ 3.6 = m/s &nbsp;&nbsp;&nbsp; m/s × 3.6 = km/h")}
<p>Why 3.6? 1 km/h = 1000 m per 3600 s = 1/3.6 m/s.</p>
<table class="tbl"><tr><th>km/h</th><th>m/s</th></tr><tr><td>30</td><td>8.3</td></tr><tr><td>60</td><td>16.7</td></tr><tr><td>80</td><td>22.2</td></tr><tr><td>100</td><td>27.8</td></tr><tr><td>90</td><td>25</td></tr></table>
{worked("Convert 60 km/h to m/s, showing the units cancel.", "60 km/h × (1000 m / 1 km) × (1 h / 3600 s) = 60,000/3600 = <b>16.7 m/s</b>.")}
<h4>Other conversions you'll see</h4>
<ul><li>cm → m: divide by 100 (150 cm = 1.5 m)</li><li>min → s: multiply by 60 (2.5 min = 150 s)</li><li>mph → m/s: multiply by 0.447 (60 mph ≈ 26.8 m/s)</li></ul>
{box("tip", "Sanity check", "m/s numbers are always smaller than the same speed in km/h (about a quarter). If your m/s number got bigger, you multiplied when you should have divided.")}
''', pill=("e", "UNIT 1"), sub="km/h to m/s and back.")

FREE = topic("freefall-c1", "Free fall, the way your class does it", f'''
<p>Once something is thrown or dropped, gravity is the only force (ignoring air), so its acceleration is always the same: <b>a = g = −9.8 m/s²</b>, with up as positive.</p>
<ul><li>Thrown <b>up</b>, thrown <b>down</b> or <b>dropped</b>: a = −9.8 m/s² every time.</li>
<li>At the very top, <b>v = 0</b>, but a is still −9.8 m/s². It never stops accelerating.</li>
<li>"Dropped" or "from rest" means v₀ = 0.</li>
<li><b>Solve for time first, then height.</b> Time is the one thing both directions (up/down) share, and once you have it every other equation is easy.</li></ul>
{sim(S({"type": "projectile", "v0": 15, "ang": 90}), "Thrown straight up at 15 m/s with g = 9.8 m/s²")}
{worked("A ball is dropped from a 45 m tall building. How long does it fall, and how fast is it going when it lands?", "Δy = −45 m, v₀ = 0, a = −9.8. Time first: Δy = v₀t + ½at² → −45 = −4.9t² → t = <b>3.03 s</b>. Then v = v₀ + at = −9.8(3.03) = <b>−29.7 m/s</b> (29.7 m/s downward).")}
{worked("A ball is thrown straight up at 15 m/s. How long until it reaches the top, and how high does it go?", "At the top v = 0. Time first: 0 = 15 − 9.8t → t = <b>1.53 s</b>. Height: Δy = v₀t + ½at² = 15(1.53) − 4.9(1.53²) = <b>11.5 m</b>. It takes another 1.53 s to come back down, landing at 15 m/s downward.")}
{worked("A ball is thrown straight down at 5.0 m/s from a 20 m bridge. When does it hit the water?", "Δy = −20, v₀ = −5.0, a = −9.8: −20 = −5t − 4.9t² → 4.9t² + 5t − 20 = 0. The quadratic formula gives t = <b>1.57 s</b> (ignore the negative root). Speed then: v = −5 − 9.8(1.57) = −20.4 m/s.")}
{worked("A ball is thrown up at 20 m/s. Where is it 3.0 s later, and which way is it moving?", "Δy = 20(3) − 4.9(3²) = 60 − 44.1 = <b>15.9 m above the start</b>. v = 20 − 9.8(3) = −9.4 m/s, so it's on the way down.")}
{box("warn", "Signs", "Pick up as positive and stick with it. Displacement below the start is negative, downward velocities are negative, and a is −9.8 m/s² the whole time.")}
''', pill=("e", "UNIT 1"), sub="a = −9.8 m/s² no matter which way it's thrown.")

VT = [(0, 0), (2, 4), (5, 4), (7, 0)]
XT = [(t / 10, (t / 10) ** 2) for t in range(0, 21)] + [(2 + t / 10, 4 + 4 * t / 10) for t in range(1, 31)] + [(5 + t / 10, 16 + 4 * (t / 10) - (t / 10) ** 2) for t in range(1, 21)]
AT = [(0, 2), (2, 2), (2, 0), (5, 0), (5, -2), (7, -2)]
GRAPHS = (f'<div class="kgraphs"><figure>{svg_graph(VT, "v (m/s)", 7, 0, 5, "#7CC4FF", label="velocity-time graph")}<figcaption>Given: velocity vs. time</figcaption></figure>'
          f'<figure>{svg_graph(None, "x (m)", 7, 0, 20, "#FFC857", curve=XT, label="position-time graph")}<figcaption>Position: curves up, straight, then curves over</figcaption></figure>'
          f'<figure>{svg_graph(AT, "a (m/s²)", 7, -3, 3, "#FF6B6B", label="acceleration-time graph")}<figcaption>Acceleration: the slopes of the v–t graph</figcaption></figure></div>')
MATCH = topic("match-c1", "Drawing x–t and a–t graphs from a v–t graph", f'''
<p>The three graphs describe the same motion. To go from one to another, use slopes and areas.</p>
<table class="tbl"><tr><th>Graph</th><th>Slope means</th><th>Area under it means</th></tr><tr><td>x vs. t</td><td>velocity</td><td>(nothing useful)</td></tr><tr><td>v vs. t</td><td>acceleration</td><td>displacement</td></tr><tr><td>a vs. t</td><td>(nothing useful)</td><td>change in velocity</td></tr></table>
<h4>v–t → x–t</h4>
<ul><li>v positive: x goes up. v negative: x goes down. v = 0: x is flat.</li><li>v constant: x is a straight line (steeper for bigger v).</li><li>|v| growing: x curves and gets steeper. |v| shrinking: x curves and flattens out.</li><li>The change in x over any stretch equals the area under the v–t graph there.</li></ul>
<h4>v–t → a–t</h4>
<ul><li>Each straight piece of the v–t graph becomes a flat line on the a–t graph at the value of its slope.</li><li>Flat v–t pieces become a = 0.</li></ul>
{GRAPHS}
{worked("For the graphs above, find the acceleration in each part and the total displacement.", "0–2 s: a = (4 − 0)/2 = <b>2 m/s²</b>. 2–5 s: v is constant, a = <b>0</b>. 5–7 s: a = (0 − 4)/2 = <b>−2 m/s²</b>. Displacement = area = ½(2)(4) + 3(4) + ½(2)(4) = 4 + 12 + 4 = <b>20 m</b>.")}
{box("tip", "Matching tasks", "A v–t graph below the axis means moving backward (toward negative x), not slowing down. Slowing down means the graph is heading toward the axis, from either side.")}
''', pill=("e", "UNIT 1"), sub="Slopes and areas turn one graph into another.")

LABS = topic("labs-c1", "Your Unit 1 labs, explained", f'''
<h4>Buggy Lab (constant velocity)</h4>
<p>A battery buggy moves at constant velocity. You marked its position every second and graphed x vs. t. The graph is a straight line, and its <b>slope is the buggy's speed</b>. The equation of the line, x = vt + x₀, predicts where it will be at any time.</p>
<table class="tbl"><tr><th>t (s)</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>x (m)</td><td>0</td><td>0.42</td><td>0.85</td><td>1.27</td><td>1.69</td></tr></table>
{worked("Two buggies start 3.0 m apart and drive toward each other, one at 0.40 m/s and one at 0.25 m/s. When do they meet?", "Together they close the gap at 0.40 + 0.25 = 0.65 m/s, so t = 3.0/0.65 = <b>4.6 s</b>. (Or set their position equations equal.)")}
<h4>Motion graph scavenger hunt</h4>
<p>Each card described a motion in words, as an x–t graph or as a v–t graph, and you matched them. Use the rules in the graph-matching section: on x–t, slope = velocity; on v–t, the height is the velocity and the slope is the acceleration.</p>
<h4>Reaction Time Lab</h4>
<p>A partner drops a ruler and you catch it. The ruler falls from rest, so d = ½gt², and your reaction time is t = √(2d/g).</p>
{worked("The ruler falls 18 cm before you catch it. What is your reaction time?", "d = 0.18 m. t = √(2 × 0.18/9.8) = <b>0.19 s</b>.")}
<h4>Hang Time / Jump Around Lab</h4>
<p>You timed how long a jumper was in the air. The trip up and the trip down take the same time, so the time to the top is half the hang time. At the top v = 0.</p>
{worked("A jumper's hang time is 0.62 s. How fast did they leave the ground, and how high did they jump?", "Time up = 0.31 s. Takeoff speed v₀ = gt = 9.8(0.31) = <b>3.0 m/s</b>. Height = v₀²/(2g) = 3.04²/19.6 = <b>0.47 m</b>. (Shortcut: h = g·t<sub>hang</sub>²/8.)")}
<h4>Motion Detector Lab</h4>
<p>You walked in front of a motion detector to match graphs on the screen.</p>
<ul><li>x–t going up: walk away. Going down: walk toward it. Flat: stand still.</li><li>Steeper x–t: walk faster. A curve getting steeper: speed up.</li><li>v–t flat above zero: walk away at a steady pace. v–t at zero: stand still.</li></ul>
{box("tip", "Lab questions on tests", "They usually ask: what does the slope represent, what are its units, and how would the graph change if the buggy (or walker) went faster or started somewhere else? Faster = steeper; a different start = the line shifts up or down.")}
''', sub="What each lab measured and how to analyze it.")

REVIEW = topic("review-c1", "Review sheet", f'''
<table class="tbl"><tr><th>Equation</th><th>Missing variable</th></tr>
<tr><td>v = v₀ + at</td><td>Δx</td></tr><tr><td>Δx = v₀t + ½at²</td><td>v</td></tr><tr><td>v² = v₀² + 2aΔx</td><td>t</td></tr><tr><td>Δx = ½(v₀ + v)t</td><td>a</td></tr></table>
<p>Pick the equation that's missing the variable you don't know and don't need.</p>
<ul><li><b>Distance</b> is the total path length; <b>displacement</b> is the change in position (with direction).</li>
<li><b>Speed</b> = distance/time; <b>velocity</b> = displacement/time.</li>
<li>Free fall: a = −9.8 m/s², v = 0 at the peak, solve for t first.</li>
<li>x–t slope = v. v–t slope = a. v–t area = Δx.</li>
<li>km/h ÷ 3.6 = m/s.</li></ul>
<h4>Common mistakes</h4>
<ul><li>Using a = 0 at the top of a throw (only v is 0).</li><li>Forgetting the negative sign on g or on a downward displacement.</li><li>Plugging km/h into an equation with m/s².</li><li>Reading a v–t graph as if it were an x–t graph.</li></ul>
<p>Extra practice from your teacher's list: {ext_link("https://www.physicsclassroom.com/review-session/1d-kinematics", "The Physics Classroom review session: 1-D kinematics")}.</p>
''', sub="Everything for the test on one screen.")

PQ = [
 {"t": "d", "q": "You walk 4 m east, then 3 m west. What are your distance and displacement?", "o": ["7 m; 1 m east", "1 m; 7 m east", "7 m; 7 m east", "1 m; 1 m east"], "a": 0, "x": "Distance adds the path: 4 + 3 = 7 m. Displacement is the net change: 4 − 3 = 1 m east."},
 {"t": "d", "q": "A runner does one full lap of a 400 m track in 80 s. What is the average velocity?", "o": ["0 m/s", "5 m/s", "400 m/s", "80 m/s"], "a": 0, "x": "She ends where she started, so displacement = 0 and average velocity = 0. (Average speed is 5 m/s.)"},
 {"t": "d", "q": "What is 30 km/h in m/s?", "o": ["8.3 m/s", "108 m/s", "0.5 m/s", "30 m/s"], "a": 0, "x": "30 ÷ 3.6 = 8.3 m/s."},
 {"t": "d", "q": "What is 22.2 m/s in km/h?", "o": ["80 km/h", "6.2 km/h", "22.2 km/h", "222 km/h"], "a": 0, "x": "22.2 × 3.6 = 80 km/h."},
 {"t": "k", "q": "A car speeds up from rest to 24 m/s in 6.0 s. What is its acceleration?", "o": ["4.0 m/s²", "144 m/s²", "0.25 m/s²", "18 m/s²"], "a": 0, "x": "a = Δv/Δt = 24/6.0 = 4.0 m/s².", "sim": S({"type": "motion", "v0": 0, "a": 4, "T": 6, "obj": "car", "ask": ["v"]})},
 {"t": "k", "q": "A car starts from rest and accelerates at 3.0 m/s² for 5.0 s. How far does it go?", "o": ["37.5 m", "15 m", "75 m", "7.5 m"], "a": 0, "x": "Δx = ½at² = ½(3)(25) = 37.5 m.", "sim": S({"type": "motion", "v0": 0, "a": 3, "T": 5, "ask": ["x"]})},
 {"t": "k", "q": "A car at 20 m/s brakes at −5.0 m/s². How far does it travel before stopping?", "o": ["40 m", "4 m", "100 m", "20 m"], "a": 0, "x": "No time given or needed: v² = v₀² + 2aΔx → 0 = 400 − 10Δx → Δx = 40 m."},
 {"t": "k", "q": "A rock is dropped from a 20 m cliff. How long does it take to land?", "o": ["2.0 s", "4.1 s", "1.4 s", "0.49 s"], "a": 0, "x": "−20 = −4.9t² → t = √(20/4.9) = 2.0 s."},
 {"t": "k", "q": "A ball is thrown straight up at 19.6 m/s. How long does it take to reach the top?", "o": ["2.0 s", "4.0 s", "1.0 s", "19.6 s"], "a": 0, "x": "0 = 19.6 − 9.8t → t = 2.0 s.", "sim": S({"type": "projectile", "v0": 19.6, "ang": 90})},
 {"t": "k", "q": "How high does that ball (thrown up at 19.6 m/s) go?", "o": ["19.6 m", "39.2 m", "9.8 m", "4.0 m"], "a": 0, "x": "v² = v₀² + 2aΔy → 0 = 384 − 19.6Δy → Δy = 19.6 m."},
 {"t": "k", "q": "At the highest point of a ball thrown straight up, its velocity and acceleration are…", "o": ["v = 0, a = −9.8 m/s²", "v = 0, a = 0", "v = −9.8 m/s, a = 0", "both at their largest"], "a": 0, "x": "It stops for an instant, but gravity is still pulling, so a is still −9.8 m/s²."},
 {"t": "k", "q": "One ball is thrown up, another thrown down and a third dropped. Which has the largest acceleration while in the air?", "o": ["They're all the same: −9.8 m/s²", "The one thrown down", "The one thrown up", "The dropped one"], "a": 0, "x": "In free fall the acceleration is g no matter how it started."},
 {"t": "g", "q": "An x–t graph is a straight line sloping upward. The object is…", "o": ["moving at constant positive velocity", "speeding up", "at rest", "slowing down"], "a": 0, "x": "Constant slope = constant velocity."},
 {"t": "g", "q": "An x–t graph curves upward, getting steeper. The object is…", "o": ["speeding up", "moving at constant velocity", "slowing down", "at rest"], "a": 0, "x": "The slope (velocity) is increasing."},
 {"t": "g", "q": "On a v–t graph, the velocity drops from 10 m/s to 2 m/s in 4.0 s. What is the acceleration?", "o": ["−2.0 m/s²", "2.0 m/s²", "−8.0 m/s²", "3.0 m/s²"], "a": 0, "x": "Slope = (2 − 10)/4 = −2.0 m/s²."},
 {"t": "g", "q": "A v–t graph is flat at 6 m/s from 0 to 5 s. What is the displacement?", "o": ["30 m", "6 m", "1.2 m", "0 m"], "a": 0, "x": "Area = 6 × 5 = 30 m."},
 {"t": "g", "q": "A v–t graph rises in a straight line from 0 to 8 m/s over 4 s. What is the displacement?", "o": ["16 m", "32 m", "8 m", "2 m"], "a": 0, "x": "Triangle area = ½(4)(8) = 16 m."},
 {"t": "g", "q": "A v–t graph is a horizontal line at +5 m/s. What does the matching a–t graph look like?", "o": ["A flat line at 0", "A flat line at 5 m/s²", "A line sloping up", "A line sloping down"], "a": 0, "x": "Constant velocity means zero acceleration."},
 {"t": "g", "q": "A v–t graph is below the axis and moving toward it. The object is…", "o": ["moving backward and slowing down", "moving backward and speeding up", "moving forward and slowing down", "at rest"], "a": 0, "x": "Negative v = backward; |v| shrinking = slowing down."},
 {"t": "k", "q": "In the Reaction Time Lab, the ruler falls 20 cm before it's caught. What is the reaction time?", "o": ["0.20 s", "0.04 s", "2.0 s", "0.45 s"], "a": 0, "x": "t = √(2d/g) = √(0.40/9.8) = 0.20 s."},
 {"t": "k", "q": "In the Hang Time Lab, a jumper is in the air for 0.80 s. How high did the jumper rise?", "o": ["0.78 m", "3.1 m", "0.39 m", "1.6 m"], "a": 0, "x": "Time up = 0.40 s. h = ½gt² = 4.9(0.16) = 0.78 m."},
]
close(math.sqrt(20 / 4.9), 2.02); close(19.6 ** 2 / 19.6, 19.6); close(math.sqrt(0.4 / g), 0.202); close(4.9 * 0.16, 0.784)

EX = {"title": "Unit 1 Practice Test: 1-D Kinematics", "mcqMinutes": 24, "frqMinutes": 15, "tags": {"d": "Describing motion", "k": "Equations & free fall", "g": "Graphs"},
 "mcq": [
  {"t": "d", "k": "concept", "q": "Which of these is a vector?", "o": ["Displacement", "Distance", "Speed", "Time"], "a": 0, "x": "Displacement has a direction."},
  {"t": "d", "k": "calc", "q": "60 km/h is about…", "o": ["16.7 m/s", "216 m/s", "1.0 m/s", "60 m/s"], "a": 0, "x": "60 ÷ 3.6."},
  {"t": "k", "k": "calc", "q": "A car at 12 m/s accelerates at 2.0 m/s² for 4.0 s. What is its final speed?", "o": ["20 m/s", "8 m/s", "14 m/s", "24 m/s"], "a": 0, "x": "v = 12 + 2(4) = 20 m/s."},
  {"t": "k", "k": "calc", "q": "How far does that car travel during those 4.0 s?", "o": ["64 m", "48 m", "80 m", "32 m"], "a": 0, "x": "Δx = 12(4) + ½(2)(16) = 48 + 16 = 64 m."},
  {"t": "k", "k": "calc", "q": "A ball is dropped from rest. How fast is it falling after 2.5 s?", "o": ["24.5 m/s", "30.6 m/s", "12.3 m/s", "9.8 m/s"], "a": 0, "x": "v = gt = 9.8(2.5) = 24.5 m/s."},
  {"t": "k", "k": "calc", "q": "A ball is thrown up at 12 m/s. What maximum height does it reach?", "o": ["7.3 m", "14.7 m", "1.2 m", "3.7 m"], "a": 0, "x": "h = v₀²/(2g) = 144/19.6 = 7.3 m."},
  {"t": "k", "k": "calc", "q": "A stone dropped into a well hits the water 2.2 s later. How deep is the water surface?", "o": ["23.7 m", "21.6 m", "10.8 m", "47.4 m"], "a": 0, "x": "d = ½gt² = 4.9(2.2²) = 23.7 m."},
  {"t": "g", "k": "concept", "q": "An x–t graph is a flat horizontal line. The object is…", "o": ["at rest", "moving at constant speed", "accelerating", "in free fall"], "a": 0, "x": "Zero slope = zero velocity."},
  {"t": "g", "k": "concept", "q": "A v–t graph is a flat line at +4 m/s. Which is true?", "o": ["Constant velocity, zero acceleration", "At rest", "Constant acceleration of 4 m/s²", "Slowing down"], "a": 0, "x": "Height = velocity, slope = acceleration = 0."},
  {"t": "g", "k": "calc", "q": "A v–t graph rises from 0 to 10 m/s in 5 s, then stays at 10 m/s for 5 s. Total displacement?", "o": ["75 m", "100 m", "50 m", "25 m"], "a": 0, "x": "Triangle 25 m + rectangle 50 m = 75 m."},
  {"t": "k", "k": "concept", "q": "A ball thrown straight up comes back down to the height it was thrown from. Its speed then is…", "o": ["equal to its launch speed", "larger than its launch speed", "smaller than its launch speed", "zero"], "a": 0, "x": "Without air resistance, free fall is symmetric."},
  {"t": "g", "k": "concept", "q": "A ball's v–t graph crosses from positive to negative. At that instant the ball…", "o": ["turns around", "hits the ground", "has zero acceleration", "is moving fastest"], "a": 0, "x": "v = 0 at the crossing: it stops for an instant and reverses."},
 ],
 "frq": [
  {"q": "A ball is thrown straight up at 14.7 m/s from the edge of a roof 20.0 m above the ground. It misses the roof on the way down and lands on the ground. Use up as positive and g = 9.8 m/s².",
   "parts": [
    {"p": "(a) Calculate the time for the ball to reach its highest point.", "rubric": [["v = 0 at the top", 1], ["t = 1.5 s", 1]], "answer": "0 = 14.7 − 9.8t → t = 1.5 s."},
    {"p": "(b) Calculate the maximum height above the ground.", "rubric": [["Rise = v₀²/(2g) = 11.0 m", 1], ["20.0 + 11.0 = 31.0 m", 1]], "answer": "Rise = 14.7²/19.6 = 11.0 m, so 31.0 m above the ground."},
    {"p": "(c) Calculate the total time in the air.", "rubric": [["Fall from 31.0 m: t = √(2(31.0)/9.8) = 2.5 s", 1], ["Total ≈ 4.0 s", 1]], "answer": "Falling 31.0 m from rest takes √(62.0/9.8) = 2.5 s, so the total is 1.5 + 2.5 = 4.0 s."},
    {"p": "(d) Describe the v–t graph for the whole flight.", "rubric": [["Straight line with slope −9.8 m/s²", 1], ["Starts at +14.7, crosses 0 at 1.5 s, ends near −24.7 m/s", 1]], "answer": "A single straight line sloping down at −9.8 m/s², from +14.7 m/s at t = 0 through 0 at 1.5 s to about −24.7 m/s at 4.0 s."},
   ]},
 ]}
close(4.9 * 2.2 ** 2, 23.7); close(144 / 19.6, 7.35); close(20 + 14.7 ** 2 / 19.6, 31.0); close(1.5 + math.sqrt(2 * 31.025 / g), 4.02); close(14.7 - g * 4.016, -24.66)

TAGS = {"d": "Describing motion", "k": "Equations & free fall", "g": "Graphs"}
CH = [
 chapter("overview-c1", "Overview", "Overview", [topic("core-c1", "Core ideas", CORE)]),
 AP.take("unit-1", "describing", "Describing Motion", "Describing"),
 chapter("units-ch-c1", "Unit Conversions", "Units", [UNITS]),
 AP.take("unit-1", "const-accel", "The Four Equations", "Equations"),
 chapter("freefall-ch-c1", "Free Fall (g = 9.8)", "Free fall", [FREE]),
 AP.take("unit-1", "graphs-u1", "Motion Graphs", "Graphs"),
 chapter("match-ch-c1", "Matching Graphs", "Matching", [MATCH]),
 chapter("labs-ch-c1", "Labs", "Labs", [LABS]),
 chapter("review-ch-c1", "Review", "Review", [REVIEW]),
 chapter("practice-c1", "Practice Questions", "Practice", [quiz_section("practice-quiz-c1", "Practice questions", f"{len(PQ)} questions on everything in your Unit 1. Click an answer to check it. g = 9.8 m/s².", "quiz-c1", TAGS)]),
 chapter("exam-ch-c1", "Practice Test", "Practice Test", ['<section class="topic" id="exam-box-c1"><h2>Practice test</h2><p class="sub">12 multiple-choice questions (24 minutes) and 1 free-response question (15 minutes). No feedback until you submit.</p><div class="exam" data-src="exam-c1"></div></section>']),
]
_B, _P, _R, _C, _XD = extras(1, "c1", U1, TAGS)
CH.insert(1, _B)
_i = next(i for i, c in enumerate(CH) if 'id="practice-c1"' in c)
CH[_i:_i] = [_P, _R, _C]
shuffle(PQ, 101); shuffle(EX["mcq"], 103)
DATA = {"quiz-c1": PQ, "exam-c1": EX, **AP.data}
DATA.update(_XD)
from ti_guide import unit12_calc_chapter
_j = next(i for i, c in enumerate(CH) if 'id="practice-c1"' in c)
CH.insert(_j, unit12_calc_chapter(1))
HTML = class_page(1, "1-D Kinematics", '1-D<br><span class="hl">Kinematics</span>',
  f"Distance and displacement, speed and velocity, the four kinematics equations, motion graphs, free fall with g = −9.8 m/s², unit conversions, and your labs (Buggy, Reaction Time, Hang Time, Motion Detector) worked out. {len(PQ)} practice questions and a practice test.",
  "1-D kinematics for AP Physics 1, in your class's order: equations, motion graphs, free fall with g = 9.8 m/s², unit conversions and labs.", CH, DATA, sources=AP.sources)
if __name__ == "__main__":
    open("/home/claude/ap-physics-study/courses/ap-physics-1/class-1.html", "w").write(HTML)
    print("class 1 written:", len(PQ), len(EX["mcq"]))
