"""Math 3C Unit 3B: 3D figures (surface area, volume, frustums, volumes of revolution, scaling)."""
from m3c_common import *
from math import sqrt, pi
TAGS = {"p": "Prisms & cylinders", "y": "Pyramids & cones", "s": "Spheres", "f": "Frustums & composites", "r": "Revolution", "k": "Scaling"}
close(90 * pi, 282.74); close(78 * pi, 245.04); close(100 * pi, 314.16); close(90 * pi, 282.74)
close(288 * pi, 904.78); close(144 * pi, 452.39); close(126 * pi, 395.84); close(pi * 6 / 3 * (36 + 18 + 9), 126 * pi)
close(40 * 2.5**3, 625); close(4 / 3 * pi * 27, 36 * pi); close(1 / 3 * pi * 9 * 8 + 2 / 3 * pi * 27, 42 * pi)
assert 2 * (20 + 24 + 30) == 148 and 2 * 6 + 12 * 10 == 132 and 100 + 0.5 * 40 * 13 == 360 and sqrt(25 + 144) == 13

SOLIDS = '''<svg viewBox="0 0 640 200" class="kgraph" role="img" aria-label="Sketches of a cylinder, a cone, a square pyramid and a sphere with radius, height and slant height marked" style="width:100%;max-width:680px;display:block;margin:10px auto">
<g fill="none" stroke="#0F2A5F" stroke-width="2">
<ellipse cx="80" cy="35" rx="45" ry="12"/><line x1="35" y1="35" x2="35" y2="145"/><line x1="125" y1="35" x2="125" y2="145"/>
<path d="M35 145 A45 12 0 0 0 125 145"/><path d="M35 145 A45 12 0 0 1 125 145" stroke-dasharray="4 4"/>
<path d="M200 145 A45 12 0 0 0 290 145"/><path d="M200 145 A45 12 0 0 1 290 145" stroke-dasharray="4 4"/><line x1="245" y1="25" x2="200" y2="145"/><line x1="245" y1="25" x2="290" y2="145"/>
<polygon points="360,150 440,150 470,125 390,125" /><line x1="415" y1="25" x2="360" y2="150"/><line x1="415" y1="25" x2="440" y2="150"/><line x1="415" y1="25" x2="470" y2="125"/><line x1="415" y1="25" x2="390" y2="125" stroke-dasharray="4 4"/>
<circle cx="565" cy="88" r="60"/><ellipse cx="565" cy="88" rx="60" ry="14" stroke-dasharray="4 4"/></g>
<g stroke-width="2.5"><line x1="80" y1="145" x2="125" y2="145" stroke="#EA580C"/><line x1="80" y1="35" x2="80" y2="145" stroke="#2563EB" stroke-dasharray="5 3"/>
<line x1="245" y1="145" x2="290" y2="145" stroke="#EA580C"/><line x1="245" y1="25" x2="245" y2="145" stroke="#2563EB" stroke-dasharray="5 3"/><line x1="245" y1="25" x2="290" y2="145" stroke="#059669"/>
<line x1="415" y1="25" x2="415" y2="137" stroke="#2563EB" stroke-dasharray="5 3"/><line x1="415" y1="25" x2="455" y2="137" stroke="#059669"/>
<line x1="565" y1="88" x2="625" y2="88" stroke="#EA580C"/></g>
<g font-size="13" font-weight="700"><text x="98" y="174" fill="#EA580C">r</text><text x="64" y="95" fill="#2563EB">h</text><text x="52" y="196" fill="#0F2A5F">cylinder</text>
<text x="264" y="174" fill="#EA580C">r</text><text x="230" y="100" fill="#2563EB">h</text><text x="274" y="85" fill="#059669">ℓ</text><text x="230" y="196" fill="#0F2A5F">cone</text>
<text x="400" y="95" fill="#2563EB">h</text><text x="447" y="66" fill="#059669">ℓ</text><text x="388" y="196" fill="#0F2A5F">pyramid</text>
<text x="590" y="82" fill="#EA580C">r</text><text x="545" y="196" fill="#0F2A5F">sphere</text></g></svg>'''

REV_SVG = '''<svg viewBox="0 0 520 180" class="kgraph" role="img" aria-label="A right triangle spun around one leg makes a cone" style="width:100%;max-width:560px;display:block;margin:10px auto">
<g stroke="#0F2A5F" stroke-width="2" fill="none"><line x1="60" y1="20" x2="60" y2="160" stroke-dasharray="6 4"/>
<polygon points="60,40 60,150 140,150" fill="rgba(37,99,235,.15)"/>
<path d="M90 30 A30 8 0 1 1 40 34" stroke="#EA580C"/><path d="M40 34 l-3 -8 m3 8 l8 -3" stroke="#EA580C"/>
<line x1="210" y1="95" x2="270" y2="95" stroke-width="2.5"/><path d="M262 88 L272 95 L262 102" stroke-width="2.5"/>
<line x1="400" y1="20" x2="400" y2="160" stroke-dasharray="6 4"/><line x1="400" y1="40" x2="320" y2="150"/><line x1="400" y1="40" x2="480" y2="150"/>
<path d="M320 150 A80 14 0 0 0 480 150"/><path d="M320 150 A80 14 0 0 1 480 150" stroke-dasharray="4 4"/></g>
<g font-size="13" font-weight="700"><text x="38" y="100" fill="#2563EB">3</text><text x="95" y="170" fill="#EA580C">4</text><text x="408" y="100" fill="#2563EB">h = 3</text><text x="430" y="175" fill="#EA580C">r = 4</text><text x="98" y="22" fill="#EA580C">spin</text></g></svg>'''

CORE = f'''<p>Unit 3B moves from flat shapes to solids. You'll find how much a solid holds (volume) and how much material covers it (surface area). You'll also cut cones into frustums, spin flat shapes into solids, and scale things up and down.</p>
{SOLIDS}
{table(["Solid", "Volume", "Surface area"], [["Prism", "V = Bh", "SA = 2B + Ph"], ["Cylinder", "V = πr²h", "SA = 2πr² + 2πrh"], ["Pyramid", "V = ⅓Bh", "SA = B + ½Pℓ"], ["Cone", "V = ⅓πr²h", "SA = πr² + πrℓ"], ["Sphere", "V = 4/3 πr³", "SA = 4πr²"]])}
<p class="sub">B = area of the base, P = perimeter of the base, h = height, ℓ = slant height.</p>
{plain("Volume is how many unit cubes fit inside. Surface area is how much wrapping paper you'd need to cover the outside. For any solid that goes 'straight up' (prism, cylinder), volume is just the base area stacked up h times: V = Bh. Anything that comes to a point (pyramid, cone) holds exactly one third of that.")}
{mini(("Learning targets", "<ul><li>Surface area and volume of prisms, cylinders, pyramids, cones and spheres.</li><li>Volume of a frustum.</li><li>Volumes of revolution.</li><li>Effects of scaling on length, area and volume.</li></ul>"), ("Watch out", "<ul><li>h (straight up) vs ℓ (slant, along the face)</li><li>Radius vs diameter</li><li>Units: area in units², volume in units³</li></ul>"))}'''

PRISM = topic("prism-m3b", "Prisms and cylinders", f'''
{howto("find the volume", ["Find the area of the base B (the shape that's the same all the way through).", "Multiply by the height: V = Bh. For a cylinder, B = πr², so V = πr²h."])}
{howto("find the surface area", ["Two bases: 2B.", "The sides unroll into one big rectangle: (perimeter of the base) × h. For a cylinder that's 2πr × h.", "Add them: SA = 2B + Ph."])}
{plain("Peel the label off a soup can and it's a rectangle. Its width is the height of the can, and its length is the distance around the can, 2πr. That's where 2πrh comes from.")}
{worked("Cylinder with r = 3, h = 10.", "V = π(9)(10) = <b>90π ≈ 282.74</b>. SA = 2π(9) + 2π(3)(10) = 18π + 60π = <b>78π ≈ 245.04</b>.")}
{worked("Rectangular prism 4 × 5 × 6.", "V = 120. SA = 2(4·5 + 4·6 + 5·6) = 2(74) = <b>148</b>.")}
{worked("Triangular prism: base is a right triangle with legs 3 and 4 (hypotenuse 5), length 10.", "B = ½(3)(4) = 6, so V = 60. SA = 2(6) + (3 + 4 + 5)(10) = 12 + 120 = <b>132</b>.")}
''', pill=("p", "Prisms"), sub="V = Bh; SA = 2B + Ph.")

PYR = topic("pyr-m3b", "Pyramids and cones", f'''
{plain("Fill a cone with water and pour it into a cylinder with the same base and height. It takes exactly three cones to fill it. That's the ⅓ in V = ⅓Bh.")}
{howto("find the volume", ["Find the base area B (πr² for a cone).", "Use the <b>height</b> (straight up from the base to the tip), not the slant.", "V = ⅓ · B · h."])}
{howto("find the surface area", ["Base: B.", "Sides: for a pyramid, each triangle face is ½ · side · ℓ, so all of them together are ½Pℓ. For a cone, the side is πrℓ.", "If you only have h, find ℓ with the Pythagorean theorem: ℓ² = h² + r² (cone) or ℓ² = h² + (half the base side)² (square pyramid)."])}
{worked("Cone with r = 5, h = 12.", "ℓ = √(25 + 144) = 13. V = ⅓π(25)(12) = <b>100π ≈ 314.16</b>. SA = π(25) + π(5)(13) = 25π + 65π = <b>90π ≈ 282.74</b>.")}
{worked("Square pyramid with base 10 and height 12.", "Slant: √(5² + 12²) = 13. V = ⅓(100)(12) = <b>400</b>. SA = 100 + ½(40)(13) = <b>360</b>.")}
{trap("Using the slant height ℓ in the volume formula. Volume always uses the straight-up height h. Surface area uses ℓ.")}
''', pill=("y", "Cones"), sub="One third of the prism or cylinder.")

SPH = topic("sph-m3b", "Spheres", f'''
{eq("V = 4/3 πr³ &nbsp;&nbsp;&nbsp; SA = 4πr²")}
{plain("A sphere's surface area is exactly 4 circles' worth (4πr²), like the peel of an orange covering four orange-sized circles. Volume is cubed (r³) because it's 3D. Area is squared because it's 2D.")}
{worked("Sphere with r = 6.", "V = 4/3 π(216) = <b>288π ≈ 904.78</b>. SA = 4π(36) = <b>144π ≈ 452.39</b>.")}
{worked("Hemisphere (half sphere) with r = 3, including the flat bottom.", "V = ½ · 4/3 π(27) = <b>18π</b>. SA = ½ · 4π(9) + π(9) = 18π + 9π = <b>27π</b>.")}
{worked("Going backwards: a sphere has SA = 100π. Find its volume.", "4πr² = 100π → r = 5. V = 4/3 π(125) = <b>500π/3 ≈ 523.60</b>.")}
''', pill=("s", "Spheres"), sub="4/3πr³ and 4πr².")

FRUS = topic("frus-m3b", "Frustums and composite solids", f'''
{plain("A frustum is a cone (or pyramid) with its top chopped off, like a lampshade or a cup. Easiest way: find the volume of the whole cone, then subtract the little cone that got cut off.")}
<svg viewBox="0 0 360 210" class="kgraph" role="img" aria-label="A cone with its top cut off, leaving a frustum" style="max-width:380px;width:100%;display:block;margin:10px auto">
<g fill="none" stroke="#0F2A5F" stroke-width="2"><path d="M100 170 A80 16 0 0 0 260 170"/><path d="M100 170 A80 16 0 0 1 260 170" stroke-dasharray="4 4"/>
<line x1="180" y1="20" x2="100" y2="170" stroke-dasharray="4 4"/><line x1="180" y1="20" x2="260" y2="170" stroke-dasharray="4 4"/>
<line x1="140" y1="95" x2="100" y2="170"/><line x1="220" y1="95" x2="260" y2="170"/><ellipse cx="180" cy="95" rx="40" ry="8" fill="rgba(37,99,235,.15)"/></g>
<g stroke-width="2.5"><line x1="180" y1="170" x2="260" y2="170" stroke="#EA580C"/><line x1="180" y1="95" x2="220" y2="95" stroke="#EA580C"/><line x1="290" y1="95" x2="290" y2="170" stroke="#2563EB"/></g>
<g font-size="13" font-weight="700"><text x="206" y="204" fill="#EA580C">R = 6</text><text x="228" y="90" fill="#EA580C">r = 3</text><text x="296" y="136" fill="#2563EB">h = 6</text><text x="186" y="40" fill="#0F2A5F">cut-off cone</text></g></svg>
{steps("Frustum: cone r = 6, h = 12, cut at mid-height", [
 ("a|big cone: ⅓π(6²)(12) = 144π|s", "Whole cone before the cut."),
 ("b|small cone: ⅓π(3²)(6) = 18π|v", "Cut at half the height, so the top cone is half size: r = 3, h = 6."),
 ("c|frustum = 144π − 18π = 126π ≈ 395.84|g", "Whole minus the piece removed."),
])}
{box("tip", "Frustum formula (optional shortcut)", "V = (πh/3)(R² + Rr + r²), where h is the frustum's own height. Here: (6π/3)(36 + 18 + 9) = 2π(63) = 126π. Same answer.")}
<h4>Composite solids</h4>
{howto("find the volume of a combined solid", ["Split it into solids you know.", "Find each volume.", "Add them (or subtract a hollow part)."])}
{worked("Ice cream cone: cone r = 3, h = 8, with a hemisphere of ice cream on top.", "Cone ⅓π(9)(8) = 24π. Hemisphere ½ · 4/3π(27) = 18π. Total <b>42π ≈ 131.95</b>.")}
{worked("Capsule: cylinder r = 3, h = 10, with a hemisphere on each end.", "Cylinder 90π + two hemispheres (one whole sphere) 36π = <b>126π</b>.")}
''', pill=("f", "Frustums"), sub="Big cone − little cone.")

REV = topic("rev-m3b", "Volumes of revolution", f'''
{plain("Spin a flat shape around a line (the axis) really fast and it sweeps out a solid. A rectangle spun around one side makes a cylinder. A right triangle spun around a leg makes a cone. A semicircle spun around its diameter makes a sphere.")}
{REV_SVG}
{howto("find a volume of revolution", ["Sketch the shape and the axis. Imagine it spinning.", "Name the solid it makes (cylinder, cone, sphere, or a cylinder with a hole).", "The side touching the axis is the <b>height</b>. The distance out from the axis is the <b>radius</b>.", "Use the volume formula."])}
{table(["Spin this", "Around", "Get", "Volume"], [["Rectangle 2 × 5", "the side of length 5", "cylinder r = 2, h = 5", "20π"], ["Rectangle 2 × 5", "the side of length 2", "cylinder r = 5, h = 2", "50π"], ["Right triangle legs 3, 4", "the leg of 3", "cone r = 4, h = 3", "16π"], ["Right triangle legs 3, 4", "the leg of 4", "cone r = 3, h = 4", "12π"], ["Semicircle r = 3", "its diameter", "sphere r = 3", "36π"]])}
{worked("The rectangle from x = 1 to x = 3, y = 0 to y = 4 is spun around the y-axis.", "It makes a cylinder with a hole (a washer). Outer r = 3, inner r = 1, h = 4. V = π(3²)(4) − π(1²)(4) = <b>32π</b>.")}
{trap("Spinning around a different side changes everything. Always check which side is on the axis.")}
''', pill=("r", "Revolution"), sub="Spin a flat shape, get a solid.")

SCALE = topic("scale-m3b", "Scaling: lengths, areas and volumes", f'''
{plain("Double every edge of a cube and you can fit 8 of the old cubes inside (2 × 2 × 2). Area goes up by 4 (2 × 2), because area has two directions. Volume goes up by 8, because volume has three.")}
{eq("lengths × k &nbsp;&nbsp; areas × k² &nbsp;&nbsp; volumes × k³")}
{lab(title="Scale factor lab", sub="Drag k. Length, area and volume all grow, but not at the same rate.", x=[0, 4], y=[0, 30], gx=0.5, gy=5, params={"k": [0.25, 3, 0.25, 2, "k"]}, fns=[fn("x", "length × k"), fn("x^2", "area × k²", c="#EA580C"), fn("x^3", "volume × k³", c="#059669")], dots=[["k", "k", "", "#2563EB"], ["k", "k^2", "", "#EA580C"], ["k", "k^3", "", "#059669"]], read=[["k =", "k"], ["k² =", "k^2"], ["k³ =", "k^3"]])}
{howto("solve a scaling problem", ["Find k from the measurement type you're given. Lengths: k = new/old. Areas: k² = ratio, so k = √ratio. Volumes: k³ = ratio, so k = ∛ratio.", "Convert k to what's asked: k, k² or k³.", "Multiply."])}
{worked("Two similar cylinders have heights 4 and 10. The small one holds 40 cm³. What does the big one hold?", "k = 10/4 = 2.5. Volume × k³ = 15.625. 40 × 15.625 = <b>625 cm³</b>.")}
{worked("Two similar solids have volumes 27 and 64. What is the ratio of their surface areas?", "k³ = 27:64 → k = 3:4. Areas: k² = <b>9:16</b>.")}
{worked("A model is built at 1:20. The model's area is 15 in². What's the real area?", "Areas × 20² = 400. 15 × 400 = <b>6000 in²</b>.")}
{trap("Multiplying a volume by k instead of k³. If the sides triple, the volume is 27 times as big.")}
''', pill=("k", "Scaling"), sub="k, k², k³.")

REVIEW = topic("review-m3b", "Review sheet", f'''
{table(["Topic", "Remember"], [["Prism / cylinder", "V = Bh; SA = 2B + Ph"], ["Pyramid / cone", "V = ⅓Bh; SA = B + ½Pℓ (cone: πr² + πrℓ)"], ["Sphere", "V = 4/3πr³; SA = 4πr²"], ["Slant height", "ℓ² = h² + r²"], ["Frustum", "big cone − small cone"], ["Revolution", "side on the axis = height; distance from the axis = radius"], ["Scaling", "k, k², k³"]])}
''', sub="The whole unit on one screen.")

PQ = check([
 q("Volume of a cylinder with r = 3, h = 10:", ["90π", "30π", "60π", "300π"], 0, "π(9)(10).", "p"),
 q("Surface area of a cylinder with r = 3, h = 10:", ["78π", "60π", "69π", "96π"], 0, "18π + 60π.", "p"),
 q("Surface area of a 4 × 5 × 6 box:", ["148", "120", "74", "240"], 0, "2(20 + 24 + 30).", "p"),
 q("A triangular prism has a base triangle with area 6 and length 10. Volume?", ["60", "30", "20", "120"], 0, "V = Bh.", "p"),
 q("What does 2πrh measure on a cylinder?", ["the curved side (label area)", "the volume", "the two bases", "the circumference"], 0, "Unrolled, it's a rectangle 2πr by h.", "p"),
 q("Volume of a cone with r = 5, h = 12:", ["100π", "300π", "60π", "130π"], 0, "⅓π(25)(12).", "y"),
 q("Slant height of a cone with r = 5, h = 12:", ["13", "17", "7", "√119"], 0, "√(25 + 144).", "y"),
 q("Surface area of a cone with r = 5 and slant height 13:", ["90π", "65π", "25π", "100π"], 0, "25π + 65π.", "y"),
 q("Volume of a square pyramid, base 10 and height 12:", ["400", "1200", "600", "360"], 0, "⅓(100)(12).", "y"),
 q("Surface area of that pyramid (slant 13):", ["360", "260", "400", "620"], 0, "100 + ½(40)(13).", "y"),
 q("A cone and a cylinder have the same base and height. The cone's volume is…", ["⅓ of the cylinder's", "½ of the cylinder's", "the same", "3 times the cylinder's"], 0, "Three cones fill the cylinder.", "y"),
 q("Volume of a sphere with r = 6:", ["288π", "144π", "216π", "864π"], 0, "4/3 π(216).", "s"),
 q("Surface area of a sphere with r = 6:", ["144π", "36π", "288π", "48π"], 0, "4π(36).", "s"),
 q("Volume of a hemisphere with r = 3:", ["18π", "36π", "9π", "27π"], 0, "Half of 36π.", "s"),
 q("A sphere has surface area 100π. Its radius is…", ["5", "10", "25", "√100π"], 0, "4πr² = 100π → r² = 25.", "s"),
 q("A cone (r = 6, h = 12) is cut at mid-height. Volume of the frustum?", ["126π", "144π", "72π", "108π"], 0, "144π − 18π.", "f"),
 q("Ice cream cone: cone r = 3, h = 8 plus a hemisphere of r = 3. Total volume?", ["42π", "24π", "60π", "33π"], 0, "24π + 18π.", "f"),
 q("A 2 × 5 rectangle is spun around its side of length 5. Volume?", ["20π", "50π", "10π", "100π"], 0, "Cylinder r = 2, h = 5.", "r"),
 q("A right triangle with legs 3 and 4 is spun around the leg of 3. Volume?", ["16π", "12π", "48π", "36π"], 0, "Cone r = 4, h = 3.", "r"),
 q("A semicircle with radius 3 is spun around its diameter. The solid is…", ["a sphere with volume 36π", "a cylinder with volume 27π", "a cone with volume 9π", "a hemisphere with volume 18π"], 0, "Spinning a half circle makes a whole sphere.", "r"),
 q("Two similar cylinders have heights 4 and 10. The small one holds 40. The big one holds…", ["625", "100", "250", "1000"], 0, "k = 2.5, k³ = 15.625.", "k"),
 q("Two similar solids have volumes 27 and 64. Ratio of surface areas?", ["9:16", "3:4", "27:64", "81:256"], 0, "k = 3/4, k² = 9/16.", "k"),
 q("If every length of a solid triples, its volume is multiplied by…", ["27", "3", "9", "6"], 0, "3³.", "k"),
 q("A model is 1:20. Model area 15 in². Real area?", ["6000 in²", "300 in²", "120,000 in²", "750 in²"], 0, "× 20² = 400.", "k"),
])

CHAL = check([
 q("A cylinder and a sphere both have radius 3, and the cylinder's height is 4. Which holds more?", ["they hold the same (36π each)", "the cylinder", "the sphere", "can't tell"], 0, "Sphere 4/3π(27) = 36π; cylinder π(9)(4) = 36π. Equal!", "s"),
 q("The rectangle from x = 1 to x = 3, y = 0 to 4 is spun around the y-axis. Volume?", ["32π", "36π", "4π", "16π"], 0, "Outer cylinder 36π minus hole 4π.", "r"),
 q("A frustum has R = 6, r = 3 and height 6. Using V = (πh/3)(R² + Rr + r²), V =", ["126π", "90π", "252π", "63π"], 0, "2π(36 + 18 + 9).", "f"),
 q("Two similar cones have surface areas 50 and 200. The small one's volume is 10. The big one's volume is…", ["80", "40", "20", "160"], 0, "k² = 4 → k = 2 → k³ = 8.", "k"),
 q("A sphere fits exactly inside a cube with edge 10. The empty space in the cube is about…", ["476.40", "523.60", "1000", "685.84"], 0, "1000 − 4/3π(125) ≈ 1000 − 523.60.", "f"),
 q("A cone has volume 96π and radius 6. Its slant height is…", ["10", "8", "√52", "14"], 0, "⅓π(36)h = 96π → h = 8; ℓ = √(64 + 36).", "y"),
])
close(1000 - 4 / 3 * pi * 125, 476.40)

EXQ = check([
 q("Volume of a cylinder with diameter 8 and height 5:", ["80π", "320π", "40π", "160π"], 0, "r = 4: π(16)(5).", "p", "calc"),
 q("Lateral (side) area of a cylinder, r = 4, h = 5:", ["40π", "80π", "20π", "72π"], 0, "2π(4)(5).", "p", "calc"),
 q("Volume of a cone, r = 3, h = 4:", ["12π", "36π", "15π", "9π"], 0, "⅓π(9)(4).", "y", "calc"),
 q("Surface area of a cone, r = 3, h = 4:", ["24π", "15π", "21π", "33π"], 0, "ℓ = 5: 9π + 15π.", "y", "calc"),
 q("Which formula uses the slant height?", ["surface area of a cone", "volume of a cone", "volume of a pyramid", "volume of a cylinder"], 0, "Volume always uses the true height.", "y", "concept"),
 q("Volume of a sphere with diameter 6:", ["36π", "288π", "72π", "12π"], 0, "r = 3: 4/3π(27).", "s", "calc"),
 q("A cone with r = 4, h = 9 is cut at one-third of the way down from the tip. The removed top cone has…", ["r = 4/3, h = 3", "r = 2, h = 3", "r = 4/3, h = 6", "r = 4, h = 3"], 0, "Similar cones: everything scales by 1/3.", "f", "concept"),
 q("Frustum from the cone above (r = 4, h = 9, top third removed). Volume?", ["416π/9", "48π", "16π/9", "52π"], 0, "48π − ⅓π(16/9)(3) = 48π − 16π/9 = 416π/9.", "f", "calc"),
 q("Right triangle with legs 6 and 8 spun around the leg of 8. Volume?", ["96π", "128π", "288π", "48π"], 0, "Cone r = 6, h = 8.", "r", "calc"),
 q("A square of side 4 spun around one side makes…", ["a cylinder with volume 64π", "a cube", "a cone with volume 64π/3", "a cylinder with volume 16π"], 0, "r = 4, h = 4.", "r", "concept"),
 q("Similar prisms: the scale factor is 2. If the small one has surface area 30, the large one has…", ["120", "60", "240", "90"], 0, "k² = 4.", "k", "calc"),
 q("Similar solids with volume ratio 8:125. Ratio of heights?", ["2:5", "4:25", "8:125", "√8:√125"], 0, "Cube root.", "k", "calc"),
])
close(48 * pi - 1 / 3 * pi * 16 / 9 * 3, 416 * pi / 9)

FRQS = [
 {"q": "A paper cup is a frustum. It was made from a cone with radius 4 cm and height 12 cm by cutting off the top 6 cm (the tip end).", "parts": [
  {"p": "(a) Find the radius of the removed small cone. Explain how you know.", "rubric": [["r = 2", 1], ["Similar cones: half the height means half the radius", 1]], "answer": "The small cone is similar with height 6 out of 12, so k = ½ and r = 2."},
  {"p": "(b) Find the volume of the cup, exact and to the nearest hundredth.", "rubric": [["Big cone 64π", 1], ["Small cone 8π", 1], ["Cup 56π ≈ 175.93 cm³", 1]], "answer": "⅓π(16)(12) = 64π; ⅓π(4)(6) = 8π; 56π ≈ 175.93 cm³."},
  {"p": "(c) A similar cup is 1.5 times as tall. How much does it hold?", "rubric": [["k³ = 3.375", 1], ["56π × 3.375 = 189π ≈ 593.76 cm³", 1]], "answer": "Volume × 1.5³ = 3.375: 189π ≈ 593.76 cm³."},
 ]},
]
close(56 * pi, 175.93); close(189 * pi, 593.76)

CONCEPT = check([
 q("Why does a cone's volume have a ⅓?", ["A cone holds exactly one third of the cylinder with the same base and height", "Cones have 3 parts", "Because of π", "It's ½, not ⅓"], 0, "Three cones of water fill the cylinder.", "y"),
 q("What's the difference between h and ℓ for a cone?", ["h goes straight up through the inside; ℓ runs along the slanted side", "They're the same", "ℓ is the radius", "h is the slant"], 0, "Volume uses h; surface area uses ℓ.", "y"),
 q("If you double all the edges of a box, why does the volume go up 8 times?", ["It doubles in each of 3 directions: 2 × 2 × 2", "Because 2 + 2 + 2 = 6 ≈ 8", "Volume doubles too", "Only the height matters"], 0, "Volume scales by k³.", "k"),
 q("Spinning a rectangle around one of its sides makes which solid?", ["a cylinder", "a cone", "a sphere", "a prism"], 0, "The side on the axis becomes the height.", "r"),
 q("Why is a frustum's volume 'big cone − small cone'?", ["A frustum is a cone with its top cone cut off", "Frustums are two cones added", "That's just a formula", "It isn't"], 0, "Whole − removed.", "f"),
 q("Surface area is measured in units² and volume in units³ because…", ["area is 2D (covering) and volume is 3D (filling)", "volume is bigger", "it's a convention with no reason", "they're both units³"], 0, "Squares cover, cubes fill.", "p"),
])

CH = [
 chapter("overview-m3b", "Overview", "Overview", [topic("core-m3b", "Core ideas", CORE)]),
 chapter("prism-ch-m3b", "Prisms & Cylinders", "Prisms", [PRISM]),
 chapter("pyr-ch-m3b", "Pyramids & Cones", "Cones", [PYR]),
 chapter("sph-ch-m3b", "Spheres", "Spheres", [SPH]),
 chapter("frus-ch-m3b", "Frustums & Composites", "Frustums", [FRUS]),
 chapter("rev-ch-m3b", "Volumes of Revolution", "Revolution", [REV]),
 chapter("scale-ch-m3b", "Scaling", "Scaling", [SCALE]),
 chapter("review-ch-m3b", "Review", "Review", [REVIEW]),
]
build_m3c("m3c-3b", "3B", "3D Figures", '3D<br><span class="hl">Figures</span>',
  f"Surface area and volume of prisms, cylinders, pyramids, cones and spheres, plus frustums, volumes of revolution and scaling. Diagrams, step-by-step examples, {len(PQ) + len(CHAL)} practice questions and a practice test.",
  "Math 3C Unit 3B: surface area and volume, frustums, volumes of revolution and scale factors.",
  CH, PQ, CHAL, EXQ, FRQS, TAGS, minutes=(24, 15), concept=CONCEPT)
