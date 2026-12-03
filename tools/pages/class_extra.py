"""Extra chapters for the physics "My class" pages: plain-language big ideas, packet-style problems solved
step by step, ranking/comparison tasks and concept checks. g = 9.8 m/s² everywhere."""
from math import sqrt, sin, cos, radians, pi
from gen_unit import topic, chapter, worked, box, eq, quiz_section, close, shuffle

g = 9.8
def plain(text, label="In plain words"): return box("plain", label, text)
def trap(text, label="Common mistake"): return box("trap", label, text)
def howto(title, items, label="How to do it"):
    return f'<div class="box fix howto"><b class="lbl">{label}</b><div class="howto-t">To {title}:</div><ol class="steps">' + "".join(f"<li>{s}</li>" for s in items) + "</ol></div>"
def q(text, opts, x, t, a=0):
    return {"t": t, "q": text, "o": list(opts), "a": a, "x": x}

RANK_HOW = f'''<p>Ranking tasks and "greater / less / same" comparisons are on your tests because they check whether you understand the idea, not just the formula. Most of them can be done with no calculator.</p>
{howto("do a ranking task", ["Find the equation that connects the thing being ranked to what changes between the cases (for example N = mg + F<sub>down</sub>, or F<sub>c</sub> = mv²/r).", "Work out each case, either as a quick number or as 'bigger/smaller than the reference'.", "Ties are allowed. Write them with =.", "\"All the same\" is a real answer and shows up a lot. Don't force a ranking that isn't there.", "Explain your reasoning in one sentence that names the equation or the law."])}
{trap("Ranking by what looks bigger in the picture (a bigger box, a longer arrow) instead of by what the equation says.")}'''

# ---------- SVG helpers (dark page) ----------
INK, SKY, YEL, RED, GRN = "#EEF3FF", "#6EE7F9", "#FFC857", "#F87171", "#34D399"
def push_boxes(cases, mag="40 N", weight="80 N"):
    """cases: list of (label, direction of the applied force in degrees: 0 = right, -90 = down, 90 = up)."""
    W = 118 * len(cases)
    out = [f'<svg viewBox="0 0 {W} 160" class="kgraph" role="img" aria-label="Boxes with an applied force in different directions" style="width:100%;max-width:{W + 40}px;display:block;margin:8px auto">']
    for i, (lab, ang) in enumerate(cases):
        cx, by = 59 + 118 * i, 120
        out.append(f'<line x1="{cx - 50}" y1="{by}" x2="{cx + 50}" y2="{by}" stroke="{INK}" stroke-opacity=".5"/>')
        out.append(f'<rect x="{cx - 26}" y="{by - 40}" width="52" height="40" fill="rgba(110,231,249,.12)" stroke="{SKY}" stroke-width="2"/>')
        x0, y0 = cx, by - 20
        dx, dy = 46 * cos(radians(ang)), -46 * sin(radians(ang))
        if sin(radians(ang)) < -0.01:
            x1, y1, x2, y2 = x0 - dx, y0 - dy, x0, y0      # a push: arrow points into the box
        else:
            x1, y1, x2, y2 = x0, y0, x0 + dx, y0 + dy      # a pull: arrow points out of the box
        L = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        hx, hy = x2 - 9 * ux, y2 - 9 * uy
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{YEL}" stroke-width="3"/>')
        out.append(f'<polygon points="{x2:.1f},{y2:.1f} {hx - 5 * uy:.1f},{hy + 5 * ux:.1f} {hx + 5 * uy:.1f},{hy - 5 * ux:.1f}" fill="{YEL}"/>')
        out.append(f'<text x="{cx}" y="{by + 22}" fill="{INK}" font-size="15" font-weight="700" text-anchor="middle">{lab}</text>')
    out.append(f'<text x="{W / 2}" y="16" fill="{INK}" fill-opacity=".75" font-size="12" text-anchor="middle">Each box weighs {weight}. Each yellow arrow is a {mag} force.</text></svg>')
    return "".join(out)

def grav_rows(rows):
    """rows: list of (label, m1, m2, R in grid blocks)."""
    W, H = 460, 46 * len(rows) + 20
    out = [f'<svg viewBox="0 0 {W} {H}" class="kgraph" role="img" aria-label="Pairs of masses at different separations" style="width:100%;max-width:460px;display:block;margin:8px auto">']
    for b in range(0, 10):
        x = 60 + 40 * b
        out.append(f'<line x1="{x}" y1="10" x2="{x}" y2="{H - 6}" stroke="{INK}" stroke-opacity=".12"/>')
    for i, (lab, m1, m2, R) in enumerate(rows):
        y = 34 + 46 * i
        out.append(f'<text x="18" y="{y + 5}" fill="{INK}" font-size="15" font-weight="700">{lab}</text>')
        for x, m in ((60 + 40, m1), (60 + 40 + 40 * 2 * R, m2)):
            r = 10 + 3 * m
            out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="rgba(255,200,87,.18)" stroke="{YEL}" stroke-width="2"/><text x="{x}" y="{y + 5}" fill="{INK}" font-size="14" font-weight="700" text-anchor="middle">{m}</text>')
    out.append("</svg>")
    return "".join(out)

# =====================================================================================
# UNIT 1: KINEMATICS
# =====================================================================================
close(27 / 9, 3); close(0.5 * 27 * 9, 121.5); close(sqrt(90 / 9.8), 3.03); close(9.8 * sqrt(90 / 9.8), 29.7); close(19.6 ** 2 / 19.6, 19.6)
U1 = {}
U1["big"] = f'''
{plain("<b>Distance</b> is what your car's odometer reads: every meter you drove. <b>Displacement</b> is the arrow from where you started to where you ended. Drive around the block and park where you started: distance maybe 400 m, displacement 0.")}
{plain("<b>Velocity</b> is how fast <i>and</i> which way. <b>Acceleration</b> is how fast the velocity is changing. They're different things: a car at a red light that just turned green has v = 0 but it's accelerating. A ball at the top of its toss has v = 0 but a = −9.8 m/s².", "Velocity vs. acceleration")}
{plain("Negative acceleration does <b>not</b> automatically mean slowing down. You slow down when the acceleration points <i>opposite</i> the velocity. A ball falling (v negative) with a = −9.8 (negative) is speeding up.", "Speeding up or slowing down?")}
{plain("Graphs have two tricks. The <b>slope</b> tells you a rate: slope of x–t is velocity, slope of v–t is acceleration. The <b>area</b> under v–t tells you a total: displacement. 'Slope = how fast it changes; area = how much piled up.'", "Reading graphs")}
{plain("With no air resistance, everything falls with the same acceleration, 9.8 m/s² down. A bowling ball and a tennis ball dropped together land together. 9.8 m/s² means the falling speed grows by 9.8 m/s every second: 9.8, 19.6, 29.4…", "Free fall")}'''
U1["solve"] = f'''
{howto("pick the right kinematics equation", ["List the five: v₀, v, a, t, Δx. Write the three you know and the one you want.", "The one you don't know and don't want is the one to leave out. Pick the equation without it.", "No Δx → v = v₀ + at. No v → Δx = v₀t + ½at². No t → v² = v₀² + 2aΔx. No a → Δx = ½(v₀ + v)t.", "Up is positive. In free fall a = −9.8 m/s²."])}
{worked("A car goes from rest to 27 m/s in 9.0 s. Find its acceleration and how far it goes.", "a = (27 − 0)/9.0 = <b>3.0 m/s²</b>. Δx = ½(0 + 27)(9.0) = <b>121.5 m</b>.")}
{worked("A rock is dropped from a 45 m cliff. How long does it fall and how fast does it hit?", "−45 = ½(−9.8)t² → t = √(90/9.8) = <b>3.03 s</b>. v = 9.8 × 3.03 ≈ <b>29.7 m/s</b> (down).")}
{worked("A ball is thrown straight up at 19.6 m/s. Find the time to the top, the max height and the total time in the air.", "At the top v = 0: 0 = 19.6 − 9.8t → <b>2.0 s</b>. Height: 0 = 19.6² − 2(9.8)Δx → <b>19.6 m</b>. Up and down take the same time: <b>4.0 s</b> total.")}
{worked("A v–t graph rises from 0 to 10 m/s over 4 s, then stays at 10 m/s for 2 s. Find the displacement.", "Area: triangle ½(4)(10) = 20 m plus rectangle (2)(10) = 20 m. Total <b>40 m</b>.")}
{worked("Convert 72 km/h to m/s.", "72 km/h × 1000 m/km ÷ 3600 s/h = <b>20 m/s</b>. Shortcut: divide km/h by 3.6.")}'''
U1["rank"] = [
 q("Four cars start at the same time. A drives at a constant 5 m/s. B speeds up evenly from 0 to 10 m/s. C slows evenly from 10 m/s to 0. D drives at a constant 6 m/s. Rank their displacements after 4 s.", ["D > A = B = C", "B > D > A > C", "D > B > A > C", "All the same"], "Areas under v–t: A 20 m, B ½(4)(10) = 20 m, C 20 m, D 24 m.", "g"),
 q("Rank the magnitude of the acceleration: A a car going 0 → 20 m/s in 5 s; B a bike going 2 → 8 m/s in 2 s; C a ball in free fall; D a runner slowing 6 → 0 m/s in 3 s.", ["C > A > B > D", "A > C > B > D", "C > B > A > D", "A = B > C > D"], "A 4, B 3, C 9.8, D 2 m/s².", "k"),
 q("A ball is thrown straight up. Rank its acceleration at: A on the way up, B at the very top, C on the way down.", ["A = B = C", "A > C > B", "C > A > B", "A > B > C"], "Free fall: 9.8 m/s² down the whole time, even at the top where v = 0.", "k"),
 q("Rocks are dropped from rest from heights of A 5 m, B 20 m, C 45 m and D 80 m. Rank their fall times.", ["D > C > B > A", "A > B > C > D", "All the same", "D > B > C > A"], "t = √(2h/g): about 1, 2, 3 and 4 s. Height grows faster than time (×4 height → ×2 time).", "k"),
 q("A 1 kg ball and a 5 kg ball are dropped from the same height (no air resistance). Compare the time to hit the ground.", ["Same for both", "The 5 kg ball lands first", "The 1 kg ball lands first", "Can't tell"], "Every object in free fall has the same acceleration, so the same time.", "k"),
 q("Three x–t graphs are straight lines with slopes A +3 m/s, B −5 m/s and C +1 m/s. Rank the speeds.", ["B > A > C", "A > C > B", "A > B > C", "C > A > B"], "Speed is the size of the slope: 5, 3, 1.", "g"),
 q("Two cars brake to a stop with the same deceleration. Car A was going 10 m/s and car B 20 m/s. Compare the stopping distances.", ["B's is 4 times A's", "B's is 2 times A's", "Same", "A's is bigger"], "Δx = v²/2a: doubling v quadruples the distance.", "k"),
]
U1["concept"] = [
 q("You walk 3 m east and then 3 m west. What are your distance and displacement?", ["6 m and 0", "0 and 6 m", "6 m and 6 m", "3 m and 3 m"], "Distance adds every step; displacement is end minus start.", "d"),
 q("At the very top of a ball's toss, which is true?", ["v = 0 and a = −9.8 m/s²", "v = 0 and a = 0", "v = −9.8 m/s and a = 0", "Both are at a maximum"], "Gravity never turns off.", "k"),
 q("An object has negative velocity and negative acceleration. It is…", ["speeding up", "slowing down", "at rest", "moving at constant speed"], "Same direction = speeding up.", "d"),
 q("What does the area under a v–t graph tell you?", ["displacement", "acceleration", "speed", "time"], "Velocity × time = displacement.", "g"),
 q("A horizontal line on a v–t graph above the axis means…", ["constant velocity (a = 0)", "the object is at rest", "constant acceleration", "the object is speeding up"], "Flat v = not changing.", "g"),
 q("A horizontal line on an x–t graph means…", ["the object is at rest", "constant velocity", "constant acceleration", "free fall"], "Position isn't changing.", "g"),
 q("Why does a ball thrown up take the same time to go up as to come down?", ["It loses 9.8 m/s each second going up and gains it back at the same rate coming down", "Gravity is stronger going down", "Because the height is the same", "It doesn't"], "Symmetric motion under constant acceleration.", "k"),
]

# =====================================================================================
# UNIT 2: NEWTON'S LAWS
# =====================================================================================
N_ang = 490 - 180 * sin(radians(30)); close(N_ang, 400); close((180 * cos(radians(30)) - 0.2 * N_ang) / 50, 1.52)
close(150 * cos(radians(30)), 129.9); close(150 * cos(radians(30)) / (588 - 75), 0.253); close(65 * (9.8 + 3.7), 877.5); close(65 * (9.8 - 3.7), 396.5)
close(78.4 * sin(radians(25)), 33.13); close(78.4 * cos(radians(25)), 71.05); close(9.8 * sin(radians(25)), 4.14); close(3800 * 11.3, 42940); close(25 * 12.8, 320)
close(196 / (2 * sin(radians(40))), 152.46)
U2 = {}
U2["big"] = f'''
{plain("A force is a push or a pull that one object puts on another. The key idea of this whole unit: <b>forces change motion, they don't keep it going</b>. A hockey puck slides forever on perfect ice with no force pushing it. You only need a force to speed it up, slow it down or turn it.")}
{plain("<b>1st law:</b> no net force → velocity stays the same (still at rest, or same speed in a straight line). <b>2nd law:</b> a = F<sub>net</sub>/m. Same push on a heavier cart → less acceleration. <b>3rd law:</b> if you push on something, it pushes back on you just as hard, in the opposite direction.", "The three laws in one breath")}
{plain("Third-law pairs act on <b>different</b> objects, so they never cancel. A bug hits a truck: the force on the bug and on the truck are exactly equal. The bug splats because the same force on a tiny mass is a huge acceleration.", "Why third-law forces don't cancel")}
{plain("<b>Mass</b> (kg) is how much stuff, and it's the same everywhere. <b>Weight</b> (N) is how hard gravity pulls: W = mg. On the Moon your mass is the same but your weight is about 1/6.", "Mass vs. weight")}
{plain("The normal force is the floor pushing back up. It pushes exactly as hard as it needs to so you don't sink in. That's why it's <b>not always mg</b>: push down on a box and N gets bigger; pull up on it and N gets smaller; tilt the floor and N = mg cos θ; accelerate an elevator and N changes.", "Normal force")}
{plain("Friction is the floor grabbing back. <b>Static</b> friction (not sliding) only pushes as hard as it needs to, up to μ<sub>s</sub>N. <b>Kinetic</b> friction (sliding) is just μ<sub>k</sub>N. μ<sub>s</sub> is bigger, which is why it's harder to get a couch moving than to keep it moving.", "Friction")}
{plain("A bathroom scale reads the normal force, not your weight. You feel heavier when the elevator's acceleration points <b>up</b>: either going up and speeding up, or going down and slowing down. You feel lighter when it points down. At constant speed you read your true weight, no matter which way you're moving.", "Elevators")}
{plain("On a ramp, split gravity into two pieces: mg sin θ pulls <i>down the slope</i> (that's what makes things slide), and mg cos θ pushes <i>into the slope</i> (the normal force balances it). Steeper ramp → bigger sin θ → more sliding pull.", "Inclines")}'''
U2["solve"] = f'''
{howto("solve any Newton's law problem", ["Draw the FBD: a dot with every force as an arrow (gravity, normal, tension, friction, applied).", "Pick axes. Usually x along the motion. On a ramp, tilt x along the slope.", "Break angled forces into x and y parts (F cos θ, F sin θ).", "Sum the forces in the direction with <b>no</b> acceleration first: ΣF = 0. That usually gives N.", "Then use friction f = μN, and sum forces in the direction of motion: ΣF = ma."])}
{worked("A man pulls a 50.0 kg box with 180 N at 30.0° above horizontal. μ<sub>k</sub> = 0.20. Find the acceleration.", "y: N + 180 sin 30° = 490 → N = 490 − 90 = <b>400 N</b>. Friction = 0.20(400) = 80 N. x: 180 cos 30° − 80 = 155.9 − 80 = 75.9 N = 50a → <b>a = 1.52 m/s²</b>.")}
{worked("A 60.0 kg box is pulled at constant speed with 150 N at 30.0°. Find friction, the normal force and μ<sub>k</sub>.", "Constant speed → ΣF = 0. x: f = 150 cos 30° = <b>129.9 N</b>. y: N = 588 − 150 sin 30° = <b>513 N</b>. μ<sub>k</sub> = 129.9/513 = <b>0.253</b>.")}
{worked("A 65 kg person rides an elevator going up and speeding up at 3.7 m/s². What does the floor push with? What if it's going up and slowing at 3.7 m/s²?", "Speeding up going up: a is up. N − mg = ma → N = 65(9.8 + 3.7) = <b>877.5 N</b>. Slowing going up: a is down. N = 65(9.8 − 3.7) = <b>396.5 N</b>.")}
{worked("An 8.00 kg block sits still on a 25.0° ramp. Find the friction and normal forces.", "Along the slope: f = mg sin 25° = 78.4(0.423) = <b>33.1 N</b> up the slope. Into the slope: N = mg cos 25° = <b>71.1 N</b>. If the ramp were frictionless it would slide with a = g sin 25° = 4.14 m/s².")}
{worked("A 3800 kg helicopter accelerates upward at 1.5 m/s². Find the lift force.", "F<sub>L</sub> − mg = ma → F<sub>L</sub> = 3800(9.8 + 1.5) = <b>42,940 N</b>.")}
{worked("A bag can hold 300 N before ripping. It holds 25 kg of groceries and is lifted with a = 3.0 m/s². Does it rip?", "F = m(g + a) = 25(12.8) = 320 N &gt; 300 N. <b>Yes, it rips.</b>")}
{worked("A 20 kg sign hangs from two ropes, each at 40° above horizontal. Find the tension in each.", "Vertical: 2T sin 40° = 196 → T = <b>152 N</b>. Each rope pulls harder than half the weight because only the vertical part of the tension holds it up.")}'''
U2["rank_intro"] = push_boxes([("A", 0), ("B", -30), ("C", -90), ("D", 30), ("E", 90)])
U2["rank"] = [
 q("Use the five boxes above. Rank the <b>normal force</b> on each box.", ["C > B > A > D > E", "A > B > C > D > E", "E > D > A > B > C", "All the same"], "N = 80 N + (downward part of the push) − (upward part of the pull). A 80, B 80 + 40 sin 30° = 100, C 120, D 80 − 20 = 60, E 40.", "e"),
 q("Use the five boxes above. Rank the <b>force of gravity</b> on each box.", ["All the same", "C > B > A > D > E", "E > D > A > B > C", "A > B > C > D > E"], "Gravity is mg. Pushing or pulling doesn't change mass.", "n"),
 q("Use the five boxes above. All five were sliding at the same speed on the same floor before the force was applied. Rank the <b>kinetic friction</b> on each.", ["C > B > A > D > E", "All the same", "A > B > C > D > E", "E > D > A > B > C"], "f = μN, so friction follows the normal force.", "f"),
 q("A 600 N person stands on a scale in an elevator. Which cases make the scale read <b>more</b> than 600 N? (1) at rest (2) moving up at constant speed (3) moving up and speeding up (4) moving up and slowing down (5) moving down and speeding up (6) moving down and slowing down.", ["3 and 6", "3 and 5", "2 and 3", "4 and 6"], "The scale reads more when the acceleration points up: speeding up going up, or slowing down going down.", "e"),
 q("Same elevator. Which cases read <b>exactly</b> 600 N?", ["1 and 2", "1 only", "2 and 6", "1, 2 and 4"], "No acceleration → N = mg, whatever the velocity.", "e"),
 q("Blocks on a frictionless floor start at rest. A: 8 N right, 4 N left, 2 kg. B: 10 N right, 2 N left, 4 kg. C: 6 N right, 6 N left, 1 kg. D: 12 N right, 3 kg. Rank their speeds after 3 s.", ["D > A = B > C", "B > D > A > C", "A > B > D > C", "D > B > A > C"], "a = F<sub>net</sub>/m: A 2, B 2, C 0, D 4 m/s². Speed = at.", "n"),
 q("Grace pulls the same crate across the same floor at a constant 1 m/s, then at a constant 3 m/s. Compare the force she needs.", ["Same in both cases", "3 times as much at 3 m/s", "More at 3 m/s", "Less at 3 m/s"], "Constant velocity → net force 0 → her pull equals kinetic friction both times. Friction doesn't depend on speed.", "f"),
 q("A ball hangs from the ceiling by two strings: string 1 at 30° below the ceiling and string 2 at 60° below the ceiling. Compare the tensions.", ["T₂ > T₁", "T₁ > T₂", "Same", "Can't tell"], "Horizontal parts must cancel: T₁ cos 30° = T₂ cos 60°, so T₂ is bigger. The steeper string holds more of the weight.", "e"),
 q("Now the ceiling from the last question is in an elevator moving up at a constant 2 m/s. Compare the tension in string 1 to when it was at rest.", ["Same", "Greater", "Less", "Zero"], "Constant velocity is the same as rest as far as forces go.", "e"),
 q("A car hits a bug. Compare the force on the bug to the force on the car.", ["Same size", "Bigger on the bug", "Bigger on the car", "Only the bug feels a force"], "Third law. The bug's acceleration is huge because its mass is tiny.", "n"),
]
U2["concept"] = [
 q("If a net force acts on an object, the object is…", ["accelerating", "at rest", "moving at constant velocity", "losing mass"], "F<sub>net</sub> = ma, so a ≠ 0.", "n"),
 q("A block slides right and slows down. Which way is the net force?", ["left", "right", "up", "there's no net force"], "Slowing means a is opposite v, and F<sub>net</sub> points along a.", "n"),
 q("True or false: if an object isn't accelerating, no forces act on it.", ["False: the forces can be balanced", "True", "True only on Earth", "False: there's always a net force"], "Equilibrium means ΣF = 0, not no forces.", "n"),
 q("True or false: the normal force always equals the weight.", ["False", "True", "True on flat ground only", "True in elevators only"], "Pushes, pulls, ramps and elevators all change N.", "e"),
 q("A skydiver reaches terminal velocity. Which is true?", ["Air resistance equals weight, so a = 0", "Gravity stops acting", "Air resistance is bigger than weight", "The skydiver is speeding up"], "Balanced forces → constant velocity.", "n"),
 q("Which is bigger, μ<sub>s</sub> or μ<sub>k</sub>, usually?", ["μ<sub>s</sub>", "μ<sub>k</sub>", "They're always equal", "Depends on the speed"], "Harder to start than to keep going.", "f"),
 q("Which part of gravity makes a block slide down a ramp?", ["mg sin θ (along the ramp)", "mg cos θ (into the ramp)", "the normal force", "friction"], "The along-the-slope part.", "f"),
 q("Your scale reads less than your weight, but the elevator is moving up. How?", ["It's moving up but slowing down", "It's moving up and speeding up", "Impossible", "It's at constant speed"], "Acceleration points down even though velocity points up.", "e"),
]

# =====================================================================================
# UNIT 3: ENERGY & MOMENTUM
# =====================================================================================
close(4 * 9.8 * 60, 2352); close(sqrt(2 * 9.8 * 60), 34.29); close(sqrt(100 + 2 * 9.8 * 14), 19.35); close(500 * 12 * cos(radians(40)), 4596.3)
close(0.5 * 6 * (1 - 9), -24); close(24 / 0.8 / 58.8, 0.51); close(100 * 9.8 * 2 / 0.8, 2450); close(12 / 4, 3); close(0.5 * 3 * 16 - 0.5 * 4 * 9, 6)
close(0.15 * 50 / 0.005, 1500)
U3 = {}
U3["big"] = f'''
{plain("Think of energy as money. It can move between accounts (kinetic, gravitational potential, spring, thermal) but the total never changes unless something outside adds or takes some (work). Every energy problem is: <b>total at the start = total at the end</b>.")}
{plain("<b>Work</b> is energy transferred by a force <i>along the motion</i>: W = Fd cos θ. Push on a wall that doesn't move: tired arms, zero work. Carry a box across a room at a steady height: your upward force is sideways to the motion, so zero work. A centripetal force is always sideways to the motion, so it never does work.", "Work")}
{plain("K = ½mv². Speed is squared, so double the speed means <b>4 times</b> the kinetic energy (and 4 times the stopping distance). U = mgh depends only on height, not on the path you took to get there.", "Kinetic and potential energy")}
{plain("Friction doesn't destroy energy. It turns mechanical energy into thermal energy (heat). That's why brakes get hot, and why a ball never bounces higher than where you dropped it.", "Where 'lost' energy goes")}
{plain("Power is how <i>fast</i> you do work: P = W/t. Two students climb the same stairs: same work, but the one who runs uses more power.", "Power")}
{plain("Momentum p = mv is 'how hard it is to stop something'. A slow truck and a fast baseball can both be hard to stop. Impulse J = FΔt = Δp: the same change in momentum can come from a big force for a short time or a small force for a long time. Airbags and padding work by making Δt longer, so F gets smaller.", "Momentum and impulse")}
{plain("When objects only push on each other (collisions, explosions), total momentum before = total momentum after, always. Kinetic energy is only kept in <b>elastic</b> (perfectly bouncy) collisions. In sticky collisions some turns into heat and sound.", "Conservation of momentum")}
{plain("Energy is a number (no direction). Momentum is a vector (direction matters, so use + and −). Use momentum for the instant of a collision, and energy for the motion before or after it.", "Energy or momentum?")}'''
U3["solve"] = f'''
{howto("solve a conservation of energy problem", ["Pick a start point and an end point.", "List the energy at each: K = ½mv², U = mgh (pick h = 0 at the lowest point), spring ½kx².", "K₁ + U₁ = K₂ + U₂ (+ energy lost to friction, if any).", "Mass cancels if every term has m. Solve."])}
{worked("A 4.0 kg sphere is dropped from a 60 m building. Find U at the top, K at the bottom and its speed at the bottom.", "U = mgh = 4.0(9.8)(60) = <b>2352 J</b>. At the bottom all of it is kinetic: K = <b>2352 J</b>. ½(4.0)v² = 2352 → v = <b>34.3 m/s</b>. (Check: v = √(2gh).)")}
{worked("A coaster goes over a 32 m hill at 10 m/s. How fast is it at the top of the next hill, 18 m high? (No friction.)", "½v₁² + gh₁ = ½v₂² + gh₂ → v₂² = 100 + 2(9.8)(14) = 374.4 → <b>v₂ = 19.4 m/s</b>. Mass cancels.")}
{worked("A rope pulls a box 12 m with 500 N at 40° above horizontal. How much work does the rope do?", "W = Fd cos θ = 500(12) cos 40° = <b>4596 J</b>. Only the horizontal part of the pull does work.")}
{worked("A 6.0 kg block slides from 3.0 m/s to 1.0 m/s in 0.80 m. Find the energy lost, the friction force and μ<sub>k</sub>.", "ΔK = ½(6)(1² − 3²) = <b>−24 J</b>. Work by friction = −24 J = −f(0.80) → f = <b>30 N</b>. μ<sub>k</sub> = 30/(6.0 × 9.8) = <b>0.51</b>.")}
{worked("A weightlifter raises a 100 kg barbell 2.0 m in 0.80 s. Find the average power.", "W = mgh = 100(9.8)(2.0) = 1960 J. P = 1960/0.80 = <b>2450 W</b>.")}
{howto("solve a collision problem", ["Pick a positive direction. Velocities the other way are negative.", "Total momentum before: m₁v₁ + m₂v₂.", "Total after: separate velocities, or (m₁ + m₂)v if they stick.", "Set them equal and solve. If asked about energy, compare ½mv² before and after."])}
{worked("A 3.0 kg cart at 4.0 m/s hits a 1.0 kg cart at rest and they stick. Find the final speed and the kinetic energy lost.", "3(4) = 4v → <b>v = 3.0 m/s</b>. K before ½(3)(16) = 24 J; after ½(4)(9) = 18 J. Lost: <b>6 J</b> (to heat and sound).")}
{worked("A 0.15 kg ball comes in at 30 m/s and leaves the bat at 20 m/s the other way. The contact lasts 0.0050 s. Find the impulse and average force.", "Δp = 0.15(−20 − 30) = −7.5 kg·m/s, so <b>J = 7.5 N·s</b>. F = J/Δt = <b>1500 N</b>. Bouncing back gives a bigger Δp than just stopping.")}
{worked("Two skaters, 60 kg and 40 kg, push off each other from rest. The 40 kg skater moves at 3.0 m/s. What about the 60 kg skater?", "0 = 40(3.0) + 60v → <b>v = −2.0 m/s</b>: 2.0 m/s the other way.")}'''
U3["rank"] = [
 q("Four frictionless slides all start at the same height and end at the ground: A straight and steep, B straight and shallow, C curved, D a loop-the-loop. A rider starts each from rest. Rank the speeds at the bottom.", ["All the same", "A > C > B > D", "D > A > C > B", "B > C > A > D"], "mgh = ½mv². Only the height drop matters, not the shape.", "e"),
 q("Rank the kinetic energy: A 2 kg at 4 m/s; B 4 kg at 2 m/s; C 1 kg at 6 m/s; D 8 kg at 1 m/s.", ["C > A > B > D", "A = B = D > C", "D > B > A > C", "All the same"], "K = ½mv²: A 16 J, B 8 J, C 18 J, D 4 J.", "e"),
 q("Same four objects. Rank their momentum.", ["A = B = D > C", "C > A > B > D", "D > B > A > C", "All the same"], "p = mv: A 8, B 8, C 6, D 8 kg·m/s. Notice momentum and energy rank differently.", "m"),
 q("A 100 N force moves a box 5 m. Rank the work done if the force is at A 0°, B 60°, C 90°, D 180° to the motion.", ["A > B > C > D", "D > C > B > A", "A = D > B > C", "All the same"], "W = Fd cos θ: 500, 250, 0, −500 J.", "w"),
 q("Four students lift identical boxes onto the same shelf in A 2 s, B 4 s, C 1 s, D 8 s. Rank the power.", ["C > A > B > D", "D > B > A > C", "All the same", "A = B > C = D"], "Same work, P = W/t: less time, more power.", "w"),
 q("Rank the impulse: A 100 N for 0.2 s; B 50 N for 0.5 s; C 200 N for 0.1 s; D 400 N for 0.05 s.", ["B > A = C = D", "D > C > A > B", "All the same", "A = B > C > D"], "J = FΔt: 20, 25, 20, 20 N·s.", "m"),
 q("An elephant, an ant and a professor jump off the same table. Ignoring air, compare their speeds just before landing.", ["All the same", "Elephant is fastest", "Ant is fastest", "Depends on their energy"], "v = √(2gh) has no mass in it.", "e"),
 q("Two identical balls hit a wall at the same speed. A sticks to the wall; B bounces straight back at the same speed. Compare the impulse from the wall.", ["B's is twice A's", "Same", "A's is bigger", "B's is zero"], "A: Δp = mv. B: Δp = 2mv. Bouncing needs a bigger impulse.", "m"),
]
U3["concept"] = [
 q("Can a normal force ever do work?", ["Yes, if the object moves along the direction of the normal force (like in an elevator)", "Never", "Only on ramps", "Only if friction is present"], "Work needs a force component along the motion.", "w"),
 q("Why doesn't a centripetal force do work?", ["It's always perpendicular to the motion", "It's too small", "Because speed is constant only by accident", "It does work"], "cos 90° = 0.", "w"),
 q("Ignoring air, what happens to the mechanical energy of a falling ball?", ["It stays the same; U turns into K", "It increases", "It decreases", "It becomes zero"], "Only gravity does work, so K + U is constant.", "e"),
 q("Why is the first hill of a roller coaster the tallest?", ["It has to give the coaster enough energy for the whole ride, and some is lost to friction", "To make it scary", "Because the motor is there", "So later hills can be taller"], "No later hill can be higher than the energy allows.", "e"),
 q("When you brake a car, the kinetic energy turns mostly into…", ["thermal energy in the brakes", "gravitational energy", "momentum", "nothing; it's destroyed"], "Energy changes form.", "d"),
 q("Why do airbags reduce injuries?", ["They make the stopping time longer, so the force is smaller for the same Δp", "They reduce your momentum change", "They absorb your mass", "They make you stop faster"], "FΔt = Δp.", "m"),
 q("In which collisions is momentum conserved?", ["All of them (with no outside force)", "Only elastic ones", "Only sticky ones", "None"], "Kinetic energy is the one that's only kept in elastic collisions.", "m"),
 q("A small cart and a big cart push apart from rest. Which has more momentum afterward?", ["Equal sizes, opposite directions", "The big cart", "The small cart", "Neither has any"], "Total stays 0.", "m"),
]

# =====================================================================================
# UNIT 4: CIRCULAR MOTION & GRAVITY
# =====================================================================================
close(1800 * 14 ** 2 / 40, 8820); close(14 ** 2 / (9.8 * 40), 0.50); close(2 * pi * 0.8 / 0.5, 10.05); close(0.015 * (2 * pi * 0.8 / 0.5) ** 2 / 0.8, 1.895)
close(0.4 * 16 / 0.9 - 0.4 * 9.8, 3.19); close(0.4 * 36 / 0.9 + 0.4 * 9.8, 19.92); close(sqrt(9.8 * 0.9), 2.97); close(6.67e-11 * 70 * 70 / 1.0, 3.27e-7, 1e-9)
v_orb = sqrt(6.67e-11 * 5.97e24 / 6.77e6); close(v_orb, 7668, 2)
U4 = {}
U4["big"] = f'''
{plain("Going around a circle at a steady speed still counts as accelerating, because your <i>direction</i> keeps changing. That acceleration points to the <b>center</b> of the circle. No force toward the center → no turning.")}
{plain("'Centripetal force' isn't a new kind of force. It's a job title. Some real force has to do the job of pulling toward the center: friction for a car on a flat curve, tension for a ball on a string, gravity for the Moon, the normal force for a rider in a loop.", "Centripetal force is a job, not a force")}
{plain("If the string breaks, the ball flies off in a <b>straight line along the tangent</b>, not straight outward. The 'thrown outward' feeling in a turning car is just your body trying to keep going straight (inertia) while the car turns under you.", "Let go and it goes straight")}
{plain("F<sub>c</sub> = mv²/r. Speed is squared: twice as fast needs <b>4 times</b> the force. A tighter turn (smaller r) needs more force. That's why you slow down for sharp curves, especially on ice where friction is small.", "What makes a turn harder")}
{plain("In a vertical circle, at the <b>bottom</b> the string has to hold you up <i>and</i> pull you toward the center, so tension is biggest: T − mg = mv²/r. At the <b>top</b>, gravity already points toward the center and helps, so tension is smallest: T + mg = mv²/r. Too slow at the top (v &lt; √(gr)) and the string goes slack.", "Vertical circles")}
{plain("Over the top of a hill you feel lighter (N = mg − mv²/r). At the bottom of a dip you feel heavier (N = mg + mv²/r). Your weight didn't change, the normal force did.", "Hills and dips")}
{plain("F = Gm₁m₂/r². Double the distance → ¼ the force (inverse square). Every pair of masses attracts, you and your desk included, but G is so tiny you'd never notice. Astronauts in orbit aren't 'beyond gravity': gravity there is still about 90% of Earth's surface value. They float because they and the station are falling together around Earth.", "Universal gravitation")}
{plain("For an orbit, gravity is the centripetal force: GMm/r² = mv²/r → v = √(GM/r). The satellite's mass cancels, so a wrench and the space station orbit at the same speed. Closer orbits are faster.", "Orbits")}'''
U4["solve"] = f'''
{howto("solve a circular motion problem", ["Draw the FBD at the moment you care about (top, bottom, side).", "Pick 'toward the center' as positive.", "ΣF<sub>toward center</sub> = mv²/r. Forces pointing out of the circle get a minus sign.", "If you're given the period instead of v: v = 2πr/T."])}
{worked("An 1800 kg car takes a flat 40 m radius curve at 14 m/s. Find the needed friction force and the smallest μ<sub>s</sub> that works.", "F<sub>c</sub> = mv²/r = 1800(196)/40 = <b>8820 N</b>, supplied by friction. μ<sub>s</sub>mg ≥ mv²/r → μ<sub>s</sub> ≥ v²/(gr) = 196/392 = <b>0.50</b>.")}
{worked("A 15 g stopper on a 0.80 m string goes around once every 0.50 s. Find its speed and the string tension (ignore the sag).", "v = 2πr/T = 2π(0.80)/0.50 = <b>10.1 m/s</b>. T = mv²/r = 0.015(101)/0.80 = <b>1.9 N</b>.")}
{worked("A 0.40 kg ball swings in a vertical circle on a 0.90 m string. Find the tension at the top (4.0 m/s) and the bottom (6.0 m/s), and the slowest it can go at the top.", "Top: T + mg = mv²/r → T = 0.4(16)/0.9 − 3.92 = <b>3.19 N</b>. Bottom: T − mg = mv²/r → T = 16 + 3.92 = <b>19.9 N</b>. Slowest at top: T = 0 → v = √(gr) = <b>2.97 m/s</b>.")}
{worked("Find the gravitational force between two 70 kg people 1.0 m apart.", "F = (6.67 × 10⁻¹¹)(70)(70)/1.0² = <b>3.3 × 10⁻⁷ N</b>. That's about the weight of a grain of sand.")}
{worked("What is g at a height of one Earth radius above the surface?", "Distance from the center doubles, so g drops to ¼: 9.8/4 = <b>2.45 m/s²</b>.")}
{worked("Find the orbital speed 400 km above Earth (M = 5.97 × 10²⁴ kg, R = 6.37 × 10⁶ m).", f"r = 6.37 × 10⁶ + 0.40 × 10⁶ = 6.77 × 10⁶ m. v = √(GM/r) ≈ <b>{v_orb:,.0f} m/s</b> (about 7.7 km/s).")}'''
U4["rank_intro"] = grav_rows([("Ref", 1, 1, 1), ("A", 2, 1, 1), ("B", 1, 1, 2), ("C", 2, 2, 2), ("D", 3, 1, 3), ("E", 4, 2, 4)])
U4["rank"] = [
 q("In the diagram above, the reference pair (masses 1 and 1, one unit apart) attracts with 100 N. Rank the gravitational force in rows A–E. (Numbers are masses; spacing is distance.)", ["A > C > E > D > B", "E > D > C > A > B", "A = C > E > D > B", "B > D > E > C > A"], "F = 100 N × m₁m₂/R²: A 200, B 25, C 100, D 33, E 50 N.", "g"),
 q("Rank the centripetal force needed: A m = 1, v = 2, r = 1; B m = 2, v = 2, r = 2; C m = 1, v = 4, r = 2; D m = 4, v = 1, r = 1.", ["C > A = B = D", "D > C > B > A", "All the same", "A > B > C > D"], "mv²/r: A 4, B 4, C 8, D 4 N.", "f"),
 q("A ball on a string moves in a vertical circle at constant speed. Rank the tension at the bottom, the side and the top.", ["bottom > side > top", "top > side > bottom", "all the same", "side > bottom > top"], "Bottom: T = mv²/r + mg. Side: T = mv²/r. Top: T = mv²/r − mg.", "v"),
 q("A car drives at the same speed over a hilltop, along flat road and through a dip. Rank the normal force.", ["dip > flat > hilltop", "hilltop > flat > dip", "all the same", "flat > dip > hilltop"], "Dip: N = mg + mv²/r. Hill: N = mg − mv²/r.", "v"),
 q("Satellites orbit Earth at radii A 7000 km, B 10,000 km, C 42,000 km. Rank their orbital speeds.", ["A > B > C", "C > B > A", "All the same", "B > A > C"], "v = √(GM/r): closer is faster.", "g"),
 q("A 20 kg and a 30 kg child sit the same distance from the center of a spinning merry-go-round. Compare the centripetal force on each.", ["Bigger on the 30 kg child", "Bigger on the 20 kg child", "Same", "Zero on both"], "Same v and r, so F ∝ m.", "f"),
 q("A ball whirls in a horizontal circle. If the speed doubles (same radius), the tension…", ["quadruples", "doubles", "stays the same", "halves"], "F ∝ v².", "f"),
 q("Compare your weight on Earth's surface, at the International Space Station and in deep space far from any planet.", ["surface > ISS > deep space", "all the same", "ISS = deep space = 0", "deep space > ISS > surface"], "Gravity at the ISS is about 90% of surface gravity. It's only near zero far from everything.", "g"),
]
U4["concept"] = [
 q("A car goes around a curve at a constant 20 m/s. Is it accelerating?", ["Yes, its direction is changing", "No, its speed is constant", "Only if it speeds up", "Only on banked curves"], "Velocity includes direction.", "c"),
 q("What supplies the centripetal force for a car on a flat curve?", ["static friction from the road", "the engine", "centrifugal force", "the normal force"], "The tires grip sideways toward the center.", "f"),
 q("You swing a ball on a string and it snaps. The ball moves…", ["in a straight line tangent to the circle", "straight outward from the center", "in a curve", "toward the center"], "No force → straight line (1st law).", "c"),
 q("Why can a bucket of water swing in a vertical circle without spilling?", ["At the top, gravity (and the bucket) provide the centripetal force, so the water keeps curving with the bucket", "Gravity turns off at the top", "Centrifugal force pushes it out", "The water is too heavy to fall"], "If v² ≥ gr at the top, gravity alone isn't enough to pull the water out of its curved path faster than the bucket.", "v"),
 q("Is g = 9.8 m/s² true everywhere?", ["No, it gets smaller farther from Earth's center", "Yes, everywhere", "Only in space", "Only at the equator"], "g = GM/r².", "g"),
 q("Do you pull on Earth as hard as Earth pulls on you?", ["Yes, equal and opposite (3rd law)", "No, Earth pulls harder", "No, you don't pull at all", "Only when you jump"], "Same force; Earth's acceleration is tiny.", "g"),
 q("Why do astronauts float in the space station?", ["They and the station are both in free fall around Earth", "There's no gravity in space", "The station has no air", "They're too far from Earth for gravity"], "Orbit = falling while moving sideways fast enough to keep missing Earth.", "g"),
 q("If the distance between two masses triples, the gravitational force becomes…", ["1/9 as big", "1/3 as big", "3 times as big", "9 times as big"], "Inverse square.", "g"),
]

def extras(n, sfx, X, tags, rank_pre=()):
    """Returns (big ideas chapter, packet chapter, ranking chapter, concept chapter, data)."""
    big = chapter(f"big-ch-{sfx}", "Big Ideas, Simply", "Big ideas", [topic(f"big-{sfx}", "The big ideas, in plain words", X["big"], sub="Read this first. Everything else in the unit builds on these.")])
    solve = chapter(f"pk-ch-{sfx}", "Packet Problems, Step by Step", "Packet", [topic(f"pk-{sfx}", "Problems like your packet, solved", X["solve"], sub="The problem types from your class packets, with a recipe and a full worked example for each. g = 9.8 m/s².")])
    rank_secs = [topic(f"rankhow-{sfx}", "How to do ranking tasks", RANK_HOW + X.get("rank_intro", ""))] + list(rank_pre)
    rank_secs.append(quiz_section(f"rank-quiz-{sfx}", "Ranking and comparison tasks", f"{len(X['rank'])} ranking and 'greater, less or the same' questions like the ones in your packets. Reason it out, then check.", f"quiz-rank-{sfx}", tags))
    rank = chapter(f"rank-q-{sfx}", "Ranking Tasks", "Ranking", rank_secs)
    concept = chapter(f"concept-{sfx}", "Concept Check", "Concepts", [quiz_section(f"concept-quiz-{sfx}", "Concept check", f"{len(X['concept'])} quick 'do you get why?' questions. If you can explain these, you understand the unit.", f"quiz-concept-{sfx}", tags)])
    shuffle(X["rank"], 700 + n); shuffle(X["concept"], 800 + n)
    return big, solve, rank, concept, {f"quiz-rank-{sfx}": X["rank"], f"quiz-concept-{sfx}": X["concept"]}
