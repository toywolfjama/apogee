"""My class, Unit 4: Momentum & Impulse. The AP Unit 4 page already matches this unit, so most chapters come from it."""
from gen_unit import *
from class_common import S, class_page, ext_link, APChapters
close(2 * 3 / (2 + 1), 2); close(0.5 * 2 * 9 - 0.5 * 3 * 4, 3); close(2 * 1 - 1 * 2, 0)

AP = APChapters()
CORE = f'''<p>Momentum is "mass in motion": p = mv, a vector that points the way the object moves. Forces change momentum, and the change depends on both the force and how long it acts (impulse). When objects only push on each other, the total momentum of the group never changes. That one rule handles every collision and explosion.</p>
{eq("p = mv &nbsp;&nbsp;&nbsp; J = FΔt = Δp &nbsp;&nbsp;&nbsp; Σp<sub>before</sub> = Σp<sub>after</sub>")}
{sim({"type": "collide", "m1": 2, "v1": 3, "m2": 1, "v2": 0, "mode": "stick"}, "A 2 kg cart at 3 m/s sticks to a 1 kg cart: total momentum stays 6 kg·m/s")}
<div class="grid2"><div class="mini"><h4>What's in this unit</h4><p>Momentum, impulse (J = FΔt = Δp), conservation of momentum, elastic vs. inelastic collisions, explosions, and problems that use momentum and energy together.</p></div>
<div class="mini"><h4>Where it came from</h4><p>The AP Unit 4 page covers exactly this unit, so most chapters here come from it. Momentum problems rarely use g, so the AP numbers match your class's. The Collision Carts chapter and the anchor chart are new.</p></div></div>'''

CARTS = topic("carts-c4", "The Collision Carts simulation, explained", f'''
<p>In {ext_link("https://www.physicsclassroom.com/interactive/momentum-collisions-and-explosions/collision-carts", "The Physics Classroom's Collision Carts Interactive")} you set the masses and starting velocities of two carts and choose elastic, inelastic or explosion. Things to notice, and the answers to the usual conceptual questions:</p>
<ul>
<li><b>Total momentum never changes</b>, in every mode. Add m₁v₁ + m₂v₂ before and after: same number.</li>
<li><b>Elastic</b> (bouncy): total kinetic energy is the same before and after. Equal-mass carts swap velocities.</li>
<li><b>Inelastic</b> (sticky): the carts leave together. Momentum is conserved, but kinetic energy drops; the missing energy became heat, sound and deformation.</li>
<li><b>Explosion</b>: the carts start together at rest (total p = 0) and push apart. They leave with equal and opposite momenta, so the lighter cart goes faster.</li>
<li><b>Each cart's</b> momentum changes, by equal and opposite amounts. The forces on the two carts are equal and opposite (third law) and act for the same time, so their impulses are equal and opposite.</li>
</ul>
{worked("A 2.0 kg cart at 3.0 m/s hits a 1.0 kg cart at rest and they stick. Find the final velocity and the kinetic energy lost.", "p: 2(3) = 3v → v = <b>2.0 m/s</b>. K before = ½(2)(9) = 9 J; after = ½(3)(4) = 6 J. Lost: <b>3 J</b>.")}
{sim({"type": "explode", "m1": 2, "m2": 1, "v0": 0, "v1f": -1}, "Explosion from rest: equal and opposite momenta")}
{worked("Two carts, 2.0 kg and 1.0 kg, push apart from rest. The 2.0 kg cart moves left at 1.0 m/s. What does the 1.0 kg cart do?", "0 = 2(−1) + 1v → v = <b>+2.0 m/s</b> (right). Half the mass, twice the speed.")}
''', sub="What the simulation shows and the answers to its conceptual questions.")

ANCHOR = topic("anchor-c4", "Momentum and energy review topics", f'''
<table class="tbl"><tr><th>Question</th><th>Tool</th></tr>
<tr><td>Force, time and change in speed</td><td>Impulse: FΔt = mΔv</td></tr>
<tr><td>Force–time graph</td><td>Area = impulse = Δp</td></tr>
<tr><td>Two objects collide or push apart</td><td>Momentum: Σp before = Σp after</td></tr>
<tr><td>Is it elastic?</td><td>Check whether total K is the same before and after</td></tr>
<tr><td>Heights, springs, speeds along a path</td><td>Energy</td></tr>
<tr><td>Collision, then swing up or slide</td><td>Momentum for the collision, then energy for the rest</td></tr></table>
<h4>Know without thinking</h4>
<ul><li>Momentum is conserved in every collision and explosion with no outside force; kinetic energy only in elastic ones.</li><li>Sticking together = perfectly inelastic = the most kinetic energy lost.</li><li>Bouncing gives a bigger Δp (and impulse) than stopping.</li><li>Longer contact time (airbags, padding, bending your knees) means a smaller force for the same Δp.</li></ul>
<p>Extra practice from your teacher's list: {ext_link("https://www.physicsclassroom.com/review-session/momentum-collisions-and-explosions", "The Physics Classroom review session: momentum, collisions and explosions")}.</p>
''', sub="The anchor chart, in one table.")

CH = [
 chapter("overview-c4", "Overview", "Overview", [topic("core-c4", "Core ideas", CORE)]),
 AP.take("unit-4", "momentum-ch-u4", "Momentum", "Momentum"),
 AP.take("unit-4", "impulse-ch-u4", "Impulse", "Impulse"),
 AP.take("unit-4", "conservation-ch-u4", "Conservation", "Conservation"),
 AP.take("unit-4", "collisions-ch-u4", "Collisions & Explosions", "Collisions"),
 chapter("carts-ch-c4", "Collision Carts", "Carts sim", [CARTS]),
 AP.take("unit-4", "multistep-ch-u4", "Momentum + Energy", "Mom + energy"),
 AP.take("unit-4", "labs-frq-u4", "Labs & FRQs", "Labs"),
 chapter("anchor-ch-c4", "Review Topics", "Review", [ANCHOR]),
 AP.take("unit-4", "review-ch-u4", "Equation Sheet & Mistakes", "Equations"),
 AP.take("unit-4", "practice-u4", "Practice Questions", "Practice", note=False),
 AP.take("unit-4", "challenge-u4", "Challenge Questions", "Challenge", note=False),
 AP.take("unit-4", "exam-ch-u4", "Practice Test", "Practice Test", note=False),
]
HTML = class_page(4, "Momentum & Impulse", 'Momentum<br><span class="hl">&amp; Impulse</span>',
  "Momentum, impulse, conservation of momentum, elastic and inelastic collisions, explosions and momentum + energy problems, plus the Collision Carts simulation explained, practice questions and a timed practice test.",
  "Momentum and impulse for AP Physics 1, in your class's order: collisions, explosions, impulse and practice.", CH, AP.data, extra_js=("cs-sims.js",), sources=AP.sources)
if __name__ == "__main__":
    open("/home/claude/ap-physics-study/courses/ap-physics-1/class-4.html", "w").write(HTML)
    print("class 4 written")
