"""Runs every Math 3C solver in the TI-BASIC simulator and checks the work screen for known answers."""
import sys, math
from tisim import *
D = sys.argv[1] if len(sys.argv) > 1 else "../../downloads"
FINAL = load(f"{D}/M3CFINAL.8xp")
TRIG = load(f"{D}/M3CTRIG.8xp")
fails = 0

def f(x):
    """what toString(round(x,3)) prints"""
    x = round(x, 3)
    s = str(int(x)) if float(x).is_integer() else ("%.10g" % x)
    if s.startswith("0."): s = s[1:]
    if s.startswith("-0."): s = "-" + s[2:]
    return s.replace("-", "⁻")

def go(prog, path, ins, expect, show=False):
    """path: menu choices; ins: inputs. A string inside ins is a menu choice made after the inputs before it."""
    global fails
    sc = [("menu", m) for m in path] + [("menu", v) if isinstance(v, str) else ("in", v) for v in ins] + [("key", 45), ("menu", "CONTINUE")]
    c = Calc(prog, sc)
    try:
        c.run()
    except Exception as e:
        print("ERROR", path, ins, e); fails += 1; return
    w = c.works[-1] if c.works else ""
    miss = [e for e in expect if e not in w]
    if miss: fails += 1
    print("OK  " if not miss else "FAIL", " > ".join(path[-2:]), ins, "| leak", c.leak, ("MISSING " + str(miss)) if miss else "")
    if show or miss: print("   " + w.replace("!", "\n   "))

T = ["TRIANGLES (U4)"]
# ---- triangles (both programs)
for prog, pre in ((FINAL, T), (TRIG, ["SOLVE A TRIANGLE"])):
    C = math.degrees(math.acos((25 + 49 - 81) / 70)); A = math.degrees(math.acos((49 + 81 - 25) / 126))
    go(prog, pre + ["3 SIDES (SSS)"], [5, 7, 9], [f"C={f(C)}°", f"A={f(A)}°", f"B=180-A-C={f(180 - A - C)}°", "AREA=17.412"], show=prog is TRIG)
    go(prog, pre + ["3 SIDES (SSS)"], [2, 3, 9], ["NOT A TRIANGLE"])
go(FINAL, T + ["2 SIDES+ANGLE IN"], [7, 9, 50], [f"={f(math.sqrt(130 - 126 * math.cos(math.radians(50))))}", "AREA=1/2 ab SIN C=24.13"], show=True)
go(FINAL, T + ["2 ANGLES+A SIDE"], [40, 60, "SIDE a (OPP A)", 10], ["C=180-A-B=80°", "RATIO", "15.557", f"b=15.557*SIN 60={f(10 * math.sin(math.radians(60)) / math.sin(math.radians(40)))}"], show=True)
go(FINAL, T + ["2 ANGLES+A SIDE"], [100, 90], ["MUST BE UNDER 180"])
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [30, 6, 10], ["TWO TRIANGLES", "=56.443°", "B'=180-56.443=123.557°"], show=True)
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [35, 8, 12], ["TWO TRIANGLES", "=59.358°"])
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [30, 4, 10], ["NO TRIANGLE", "HEIGHT h=b SIN A=5"])
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [30, 5, 10], ["ONE TRIANGLE", "B=SIN⁻¹(1)=90°"])
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [30, 12, 10], ["ONE TRIANGLE"])
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [120, 8, 10], ["NO TRIANGLE", "LONGEST"])
go(FINAL, T + ["2 SIDE+ANGLE OUT"], [120, 12, 10], ["ONE TRIANGLE"])
go(FINAL, T + ["MORE", "RIGHT TRIANGLE", "2 LEGS"], [5, 12], ["c=√(5²+12²)=13", "=22.62°"])
go(FINAL, T + ["MORE", "RIGHT TRIANGLE", "LEG+HYPOTENUSE"], [5, 13], ["b=12"])
go(FINAL, T + ["MORE", "RIGHT TRIANGLE", "HYP+ANGLE"], [20, 35], ["a=c SIN A=20*SIN 35=11.472", "=16.383"])
go(FINAL, T + ["MORE", "RIGHT TRIANGLE", "LEG+ANGLE"], [28, "ACROSS FROM A", 12], ["c=12/SIN 28=25.56", "=22.569"])
go(FINAL, T + ["MORE", "RIGHT TRIANGLE", "LEG+ANGLE"], [40, "NEXT TO A", 15], ["a=15*TAN 40=12.586"])
go(FINAL, T + ["MORE", "AREA", "2 SIDES+ANGLE"], [8, 11, 40], ["=28.283"])
go(FINAL, T + ["MORE", "AREA", "3 SIDES (HERON)"], [5, 7, 9], ["s=(a+b+c)/2=10.5", "=17.412"])
go(FINAL, T + ["MORE", "AREA", "BASE+HEIGHT"], [12, 8], ["=48"])
go(FINAL, T + ["MORE", "2 PATHS APART"], [300, 400, 60], ["d=360.555"])
# ---- quadratics
Q = ["QUADRATICS (U1)"]
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [1, 12, 61], ["X²+12X+61=0", "D=⁻100", "EXACT X=-6+/-5i", "X=⁻6+/-5i"], show=True)
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [1, -8, 25], ["EXACT X=4+/-3i"])
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [1, -2, -5], ["EXACT X=1+/-√(6)", "X=3.449", "OR X=⁻1.449"])
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [2, 0, 18], ["EXACT X=+/-3i"])
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [4, -4, 1], ["1 REAL SOLUTION", "X=-B/(2A)=.5"])
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [2, 3, 4], ["EXACT X=(-3+/-i√(23))/4"])
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [-1, 2, 3], ["AS FRACTIONS X=", "3", "-1"])
go(FINAL, Q + ["BOTH SIDES FORM"], [3, -18, 11, 0, -5, 7], ["3X²-18X+11=-5X+7", "3X²-13X+4=0", "AS FRACTIONS X=4 OR 1/3"], show=True)
go(FINAL, Q + ["BOTH SIDES FORM"], [4, -8, 13, 0, 0, 10], ["AS FRACTIONS X=3/2 OR 1/2"])
go(FINAL, Q + ["SOLVE AX²+BX+C=0"], [0, 2, 3], ["NOT QUADRATIC"])
for (a, b, c), want in [((6, 7, -3), ["6X²+7X-3", "(3X-1)", "(2X+3)", "1/3", "-3/2"]), ((2, 0, -50), ["FACTORED 2(X-5)(X+5)"]),
                        ((1, 5, -14), ["(X+7)", "(X-2)"]), ((3, -10, -8), ["(3X+2)", "(X-4)"]), ((4, -12, 0), ["FACTORED 4X(X-3)", "X=0 OR 3"]),
                        ((1, 1, 1), ["DOESN'T FACTOR"]), ((-2, -2, 12), ["FACTORED -2(X+3)(X-2)", "LEFT WITH X²+X-6"]), ((12, -17, 6), ["(3X-2)", "(4X-3)"]),
                        ((1, -6, 9), ["(X-3)(X-3)"]), ((9, 0, -4), ["(3X-2)", "(3X+2)"])]:
    go(FINAL, Q + ["FACTOR (AC)"], [a, b, c], want, show=(a, b, c) == (6, 7, -3))
go(FINAL, Q + ["VERTEX+GRAPH"], [1, -6, 5], ["VERTEX (3,⁻4)", "RANGE Y≥⁻4", "VERTEX FORM Y=(X-3)²-4", "X-INTERCEPTS 5 AND 1"], show=True)
go(FINAL, Q + ["VERTEX+GRAPH"], [-2, 4, 6], ["VERTEX (1,8)", "OPENS DOWN", "VERTEX FORM Y=-2(X-1)²+8"])
go(FINAL, Q + ["VERTEX FORM"], [2, -3, 4, 5], ["A=2", "ANSWER Y=2(X-2)²-3"])
go(FINAL, Q + ["RADICALS+ABS", "ABS(AX+B)+C=D"], [1, 2, 1, -4, 3], ["X=3", "X=⁻4"])
go(FINAL, Q + ["RADICALS+ABS", "ABS(AX+B)+C=D"], [1, 1, 4, 6, 0], ["NO SOLUTION"])
go(FINAL, Q + ["RADICALS+ABS", "ABS(AX+B)=CX+D"], [1, 2, 2, -1], ["X=3", "CHECKS OUT", "X=⁻.333", "EXTRANEOUS"], show=True)
go(FINAL, Q + ["RADICALS+ABS", "SIMPLIFY √(N)"], [72], ["=6√(2)"])
go(FINAL, Q + ["RADICALS+ABS", "SIMPLIFY √(N)"], [-48], ["=4√(3)", "PUT AN i"])
go(FINAL, Q + ["RADICALS+ABS", "SIMPLIFY √(N)"], [49], ["PERFECT SQUARE=7"])
go(FINAL, Q + ["RADICALS+ABS", "ADD RADICALS"], [3, 50, -1, 8], ["ANSWER 13√(2)"])
go(FINAL, Q + ["RADICALS+ABS", "ADD RADICALS"], [-10, 175, 1, 112], ["ANSWER ⁻46√(7)"])
go(FINAL, Q + ["RADICALS+ABS", "ADD RADICALS"], [2, 3, 1, 5], ["CAN'T COMBINE"])
go(FINAL, Q + ["RADICALS+ABS", "MULTIPLY RADICAL"], [4, 5, 5, 15], ["ANSWER 100√(3)"])
go(FINAL, Q + ["RADICALS+ABS", "MULTIPLY RADICAL"], [6, 3, 10, 21], ["ANSWER 180√(7)"])
go(FINAL, Q + ["RADICALS+ABS", "RATIONALIZE"], [6, 3], ["ANSWER 2√(3)"])
go(FINAL, Q + ["RADICALS+ABS", "RATIONALIZE"], [10, 8], ["ANSWER (5/2)√(2)"])
go(FINAL, Q + ["RADICALS+ABS", "RATIONALIZE"], [10, 25], ["ANSWER 2"])
# ---- circles
Cc = ["CIRCLES (U2)"]
go(FINAL, Cc + ["CENTER+RADIUS"], [12, 20, 36], ["(X+6)²+(Y+10)²=100", "CENTER (⁻6,⁻10)", "R=√(100)=10"], show=True)
go(FINAL, Cc + ["CENTER+RADIUS"], [-6, 4, -12], ["(X-3)²+(Y+2)²=25"])
go(FINAL, Cc + ["CENTER+RADIUS"], [0, 0, -20], ["X²+Y²=20", "EXACT R=2√(5)"])
go(FINAL, Cc + ["CENTER+RADIUS"], [0, 0, 5], ["NOT A REAL CIRCLE"])
go(FINAL, Cc + ["WRITE EQUATION", "CENTER+A POINT"], [2, 5, -10, 21], ["(X-2)²+(Y-5)²=400"])
go(FINAL, Cc + ["WRITE EQUATION", "CENTER+A POINT"], [0, 8, math.sqrt(40), 11], ["X²+(Y-8)²=49"])
go(FINAL, Cc + ["WRITE EQUATION", "CENTER+RADIUS"], [-3, 1, math.sqrt(45)], ["(X+3)²+(Y-1)²=45"])
go(FINAL, Cc + ["WRITE EQUATION", "DIAMETER ENDS"], [-3, 4, 5, -2], ["=(1,1)", "(X-1)²+(Y-1)²=25"])
go(FINAL, Cc + ["TANGENT LINE"], [1, 2, 4, 6], ["=-3/4", "ANSWER Y=-3/4X+9"], show=True)
go(FINAL, Cc + ["TANGENT LINE"], [0, 0, 3, -4], ["ANSWER Y=3/4X-25/4"])
go(FINAL, Cc + ["TANGENT LINE"], [2, 1, 2, 5], ["Y=5"])
go(FINAL, Cc + ["TANGENT LINE"], [2, 1, 6, 1], ["X=6"])
go(FINAL, Cc + ["AREA+CIRCUMF", "RADIUS"], [5], ["AREA=πR²=25π", "AREA=78.54", "CIRCUMF=31.416"])
go(FINAL, Cc + ["AREA+CIRCUMF", "CIRCUMFERENCE"], [18 * math.pi], ["R=9", "=81π"])
go(FINAL, Cc + ["AREA+CIRCUMF", "AREA"], [50 * math.pi], ["R=7.071"])
go(FINAL, Cc + ["TANGENT LENGTH"], [6, 10], ["T=8"])
go(FINAL, Cc + ["ANGLES+ARCS", "KNOW THE ARC"], [110], ["INSCRIBED=1/2 ARC=55°"])
go(FINAL, Cc + ["ANGLES+ARCS", "INSCRIBED QUAD"], [70], ["=110°"])
# ---- area 3A
A_ = ["AREA+SECTORS(3A)"]
go(FINAL, A_ + ["ARC+SECTOR"], [9, 80], ["=4π=12.566", "=18π=56.549", "ARC=14π=43.982"], show=True)
go(FINAL, A_ + ["ARC+SECTOR"], [17, 82], ["=697π/90=24.33"])
go(FINAL, A_ + ["FIND ANGLE OR R", "ANGLE FROM ARC"], [9, 7 * math.pi], ["θ=140°"])
go(FINAL, A_ + ["FIND ANGLE OR R", "ANGLE FROM AREA"], [2, 8 * math.pi / 5], ["θ=144°"])
go(FINAL, A_ + ["FIND ANGLE OR R", "R FROM ARC"], [11 * math.pi / 9, 110], ["R=2"])
go(FINAL, A_ + ["FIND ANGLE OR R", "R FROM AREA"], [6 * math.pi, 135], ["R=4"])
go(FINAL, A_ + ["SEGMENT"], [10, 60], ["SEGMENT=9.059"])
go(FINAL, A_ + ["REGULAR POLYGON"], [6, 8], ["APOTHEM=6.928", "=166.277", "EXACT AREA=96√(3)", "INTERIOR ANGLE=120°"])
go(FINAL, A_ + ["REGULAR POLYGON"], [5, 10], ["=172.048"])
go(FINAL, A_ + ["SPECIAL RIGHT", "45-45-90 HYP"], [10], ["=5√(2)", "=7.071"])
go(FINAL, A_ + ["SPECIAL RIGHT", "30-60-90 LONG"], [9], ["=3√(3)=5.196", "=6√(3)=10.392"])
go(FINAL, A_ + ["SPECIAL RIGHT", "30-60-90 SHORT"], [5], ["=5√(3)", "HYPOTENUSE=2X=10"])
go(FINAL, A_ + ["SHADED AREAS", "SQUARE-CIRCLE IN"], [10], ["SHADED=100-25π", "=21.46"])
go(FINAL, A_ + ["SHADED AREAS", "RING"], [7, 4], ["=33π", "=103.673"])
go(FINAL, A_ + ["SHADED AREAS", "RECT+SEMICIRCLE"], [12, 8], ["TOTAL=96+8π", "=121.133"])
# ---- solids 3B
V = ["3D SOLIDS (3B)"]
go(FINAL, V + ["CYLINDER"], [3, 10], ["=90π=282.743", "=78π=245.044"])
go(FINAL, V + ["CONE", "RADIUS+HEIGHT"], [5, 12], ["=13", "=100π=314.159", "=90π=282.743"], show=True)
go(FINAL, V + ["CONE", "RADIUS+SLANT"], [6, 10], ["=8", "=96π"])
go(FINAL, V + ["SPHERE/HEMI"], [6], ["=288π=904.779", "=144π=452.389", "=144π=452.389"])
go(FINAL, V + ["PRISM/PYRAMID", "SQUARE PYRAMID"], [10, 12], ["=13", "=400", "=360"])
go(FINAL, V + ["PRISM/PYRAMID", "BOX (L,W,H)"], [4, 5, 6], ["VOLUME=LWH=120", "=148"])
go(FINAL, V + ["FRUSTUM"], [6, 3, 6], ["=126π", "=395.841"])
go(FINAL, V + ["SCALE FACTOR", "2 LENGTHS"], [4, 10, 0, 40], ["K=BIG/SMALL=10/4=2.5", "BIG VOLUME=40*15.625=625"])
go(FINAL, V + ["SCALE FACTOR", "2 VOLUMES"], [27, 64], ["K=CUBE ROOT=1.333", "AREAS TIMES K²=1.778"])
# notes viewer
c = Calc(FINAL, [("menu", "NOTES"), ("menu", "MORE"), ("menu", "CIRCLES"), ("key", 26), ("key", 45), ("menu", "BACK"), ("menu", "QUIT")])
print("notes:", c.run(), c.menus)
c = Calc(TRIG, [("menu", "SOLVE A TRIANGLE"), ("menu", "MORE"), ("menu", "WHICH LAW? NOTES"), ("key", 26), ("key", 45), ("menu", "BACK"), ("menu", "QUIT")])
print("trig notes:", c.run(), c.menus)
# ---- Law of Sines / Law of Cosines (their own menus, both programs)
for prog, pre in ((FINAL, T), (TRIG, ["SOLVE A TRIANGLE"])):
    b = 10 * math.sin(math.radians(60)) / math.sin(math.radians(40))
    go(prog, pre + ["LAW OF SINES", "FIND A SIDE"], [40, 10, 60], ["b=a*SIN B/SIN A", f"b={f(b)}", "C=180-A-B=80°"])
    B = math.degrees(math.asin(10 * math.sin(math.radians(30)) / 6))
    go(prog, pre + ["LAW OF SINES", "FIND AN ANGLE"], [30, 6, 10], [f"B=SIN⁻¹(.833)={f(B)}°", f"B'=180-B={f(180 - B)}°"])
    go(prog, pre + ["LAW OF SINES", "FIND AN ANGLE"], [30, 10, 6], ["ONLY ONE ANSWER"])
    go(prog, pre + ["LAW OF SINES", "FIND AN ANGLE"], [30, 3, 10], ["NO TRIANGLE"])
    go(prog, pre + ["LAW OF COSINES", "FIND A SIDE"], [7, 9, 50], ["c²=a²+b²-2ab COS C", f"c=√(49.009)={f(math.sqrt(130 - 126 * math.cos(math.radians(50))))}"])
    go(prog, pre + ["LAW OF COSINES", "FIND AN ANGLE"], [5, 7, 9], ["COS C=⁻.1", f"C=COS⁻¹(⁻.1)={f(math.degrees(math.acos(-.1)))}°", "OBTUSE"])
    go(prog, pre + ["LAW OF COSINES", "FIND AN ANGLE"], [2, 3, 9], ["NOT A TRIANGLE"])
    # bad numbers go to the "check your numbers" screen instead of crashing
    go(prog, pre + ["LAW OF SINES", "FIND A SIDE"], [0, 10, 60], ["CHECK YOUR NUMBERS"])
    go(prog, pre + ["LAW OF COSINES", "FIND A SIDE"], [7, -9, 50], ["CHECK YOUR NUMBERS"])
go(FINAL, T + ["MORE", "RIGHT TRIANGLE", "HYP+ANGLE"], [20, 95], ["CHECK YOUR NUMBERS"])
go(FINAL, T + ["MORE", "AREA", "3 SIDES (HERON)"], [-5, 7, 9], ["NOT A TRIANGLE"])
go(FINAL, T + ["MORE", "AREA", "BASE+HEIGHT"], [0, 8], ["CHECK YOUR NUMBERS"])

# ---- the work screen scrolls one line at a time and waits until CLEAR
c = Calc(FINAL, [("menu", t) for t in T + ["2 SIDES+ANGLE IN"]] + [("in", 7), ("in", 9), ("in", 50)] + [("key", 34), ("key", 34), ("key", 25), ("key", 26), ("key", 24), ("key", 45), ("menu", "SEE WORK AGAIN"), ("key", 45), ("menu", "CONTINUE")])
c.run()
first = [g for g in c.snaps]
top = [g[0].strip() for g in first]
# DOWN, DOWN, UP, RIGHT (next page), LEFT (back a page), CLEAR, SEE WORK AGAIN
ok = len(first) >= 7 and top[0] == top[5] == top[6] == "WORK AND ANSWER" and top[1] == top[3] == "GIVEN" and top[2] == "SIDE a=7" and top[4].startswith("c=")
ok = ok and "/" in first[0][9] and first[0][9].startswith("UP/DOWN")
if not ok: fails += 1
print("OK  " if ok else "FAIL", "scroll:", top, "|", first[0][9])

print("FAILURES:", fails)
