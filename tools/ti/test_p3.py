"""Runs every P3ENERGY solver in the simulator and checks the work screen against answers computed here in Python."""
import sys, math
from tisim import *
D = sys.argv[1] if len(sys.argv) > 1 else "../../downloads"
L = load(f"{D}/P3ENERGY.8xp")
g = 9.8
fails = 0; count = 0

def n(x):
    """what the program prints for x (Y₀ rounding, then TI display)"""
    a = abs(x)
    if 0.1 <= a < 1e6: r = round(x, 3)
    elif x == 0: r = 0
    else:
        e = math.floor(math.log10(a)); r = round(x * 10 ** (3 - e)) * 10 ** (e - 3)
    return tidisp(r)

def go(path, ins, expect, show=False, tail=(("key", 45), ("menu", "CONTINUE"))):
    global fails, count
    sc = [("menu", m) for m in path] + [("menu", v) if isinstance(v, str) else ("in", v) for v in ins] + list(tail)
    c = Calc(L, sc); count += 1
    try: c.run()
    except Exception as e:
        fails += 1; print("ERROR", path, ins, e); return c
    w = c.works[-1] if c.works else ""
    miss = [e for e in expect if e not in w]
    if miss or c.leak: fails += 1
    print("OK  " if not miss and not c.leak else "FAIL", " > ".join(path[-2:]), ins, "| leak", c.leak, ("MISSING " + str(miss)) if miss else "")
    if show or miss: print("   " + w.replace("!", "\n   "))
    return c

E = ["ENERGY+COASTERS"]; EM = E + ["MORE"]
go(E + ["DROP/HILL SPEED"], [20, 0], [f"V={n(math.sqrt(2 * g * 20))} M/S"])
go(E + ["DROP/HILL SPEED"], [12, 5], [f"V²={n(25 + 2 * g * 12)}", f"V={n(math.sqrt(25 + 2 * g * 12))} M/S"])
go(E + ["DROP/HILL SPEED"], [-10, 3], ["CAN'T CLIMB"])
go(E + ["HOW HIGH IT GOES"], [14, 2], [f"={n(196 / 19.6)} M", f"={n(2 + 196 / 19.6)} M"])
go(EM + ["HEIGHT AT SPEED"], [30, 0, 15], [f"J={n(30 - 225 / 19.6)} M"])
go(E + ["HEAT/FRICTION"], [60, 20, 0, 0, 15, 40], [f"HEAT={n(60 * g * 20 - 0.5 * 60 * 225)} J", f"={n((60 * g * 20 - 0.5 * 60 * 225) / 40)} N"], show=True)
go(EM + ["SLIDE TO A STOP"], [20, 0.5], [f"D={n(400 / (2 * 0.5 * g))} M", f"={n(20 / 4.9)} S"])
go(EM + ["PENDULUM"], [2, 60, 0.5], [f"={n(2 * (1 - 0.5))} M", f"V={n(math.sqrt(2 * g * 1))} M/S", f"T={n(0.5 * g + 0.5 * 2 * g * 1 / 2)} N"])
v2 = 0 + 2 * g * 10 * (math.sin(math.radians(30)) - 0.2 * math.cos(math.radians(30)))
go(EM + ["RAMP W FRICTION"], [30, 10, 0.2, 0], [f"V²={n(v2)}", f"V={n(math.sqrt(v2))} M/S"])
go(EM + ["RAMP W FRICTION"], [10, 10, 0.5, 0], ["STOPS BEFORE"])
go(EM + ["KE AND PE"], [3, 4, 5], ["KE=24 J", f"PE={n(3 * g * 5)} J", f"TOTAL={n(24 + 3 * g * 5)} J"])
S = E + ["SPRINGS"]
go(S + ["LAUNCH SPEED"], [800, 0.1, 0.5], ["V=4 M/S", "SPRING ENERGY=4 J"])
go(S + ["SPRING ENERGY"], [200, 0.3], ["US=9 J", "=60 N"])
go(S + ["SQUISH TO STOP"], [2, 3, 450], [f"X={n(3 * math.sqrt(2 / 450))} M"])
go(S + ["FIND K"], [49, 0.1], ["K=490 N/M"])
go(S + ["SPRING TO HEIGHT"], [500, 0.2, 0.25], [f"H={n(500 * 0.04 / (2 * 0.25 * g))} M"])
x = (2 * g + math.sqrt((2 * g) ** 2 + 2 * 1000 * 2 * g * 0.5)) / 1000
go(S + ["DROP ON SPRING"], [2, 0.5, 1000], [f"X={n(x)} M"])
# coaster points: several points with different track shapes on one growing work screen
H0, M0 = 30, 500
def vv(h, u=0): return math.sqrt(u * u + 2 * g * (H0 - h))
sc = [("menu", "ENERGY+COASTERS"), ("menu", "COASTER POINTS"), ("in", M0), ("in", H0), ("in", 0),
      ("in", 10), ("menu", "FLAT/JUST SPEED"), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
      ("in", 20), ("menu", "TOP OF A HILL"), ("in", 8), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
      ("in", 5), ("menu", "TOP OF A LOOP"), ("in", 6), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
      ("in", 0), ("menu", "BOTTOM OF LOOP"), ("in", 6), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
      ("in", 3), ("menu", "BOTTOM OF A DIP"), ("in", 12), ("key", 45), ("menu", "CONTINUE"), ("menu", "NEXT POINT"),
      ("in", 40), ("menu", "FLAT/JUST SPEED"), ("key", 45), ("menu", "CONTINUE"), ("menu", "DONE")]
c = Calc(L, sc); c.run(); w = c.works[-1]; count += 1
if w.count("WORK AND ANSWER") > 0: print("HEADER INSIDE STR0?")
want = ["POINT A H=30 M V=0 M/S", f"TOTAL E=", "POINT B H=10 M", f"V={n(vv(10))} M/S", "KE=", "POINT C H=20 M", f"V={n(vv(20))} M/S",
        f"N={n(M0 * g - M0 * vv(20) ** 2 / 8)} N", "N<0 SO IT LEAVES THE TRACK", "POINT D H=5 M", f"N={n(M0 * vv(5) ** 2 / 6 - M0 * g)} N",
        f"={n(math.sqrt(g * 6))} M/S", "POINT E H=0 M", f"N={n(M0 * g + M0 * vv(0) ** 2 / 6)} N", "POINT F H=3 M",
        f"N={n(M0 * g + M0 * vv(3) ** 2 / 12)} N", f"FEELS LIKE {n((M0 * g + M0 * vv(3) ** 2 / 12) / (M0 * g))} G'S", "POINT G H=40 M", "IT ROLLS BACK"]
miss = [x for x in want if x not in w]
if miss or c.leak: fails += 1
print("OK  " if not miss and not c.leak else "FAIL", "COASTER 6 POINTS | leak", c.leak, "menus", c.menus[-3:], ("MISSING " + str(miss)) if miss else "")
print("   " + w.replace("!", "\n   "))
c = Calc(L, [("menu", "ENERGY+COASTERS"), ("menu", "COASTER POINTS"), ("in", 0), ("in", 20), ("in", 4), ("in", 2),
             ("menu", "TOP OF A LOOP"), ("in", 70), ("in", 5), ("key", 45), ("menu", "CONTINUE"), ("menu", "START OVER"),
             ("in", 0), ("in", 10), ("in", 0), ("in", 4), ("menu", "FLAT/JUST SPEED"), ("key", 45), ("menu", "CONTINUE"), ("menu", "DONE")])
c.run(); count += 1
ok = f"V={n(math.sqrt(16 + 2 * g * 18))} M/S" in c.works[0] and "POINT B H=4 M" in c.works[-1] and "TOTAL E" not in c.works[-1] and c.leak == 0
fails += not ok; print("OK  " if ok else "FAIL", "COASTER ASKS MASS AT A CURVE + START OVER")
# work and power
W = ["WORK+POWER"]
go(W + ["WORK F*D*COS"], [500, 12, 40], [f"W={n(500 * 12 * math.cos(math.radians(40)))} J"])
go(W + ["WORK F*D*COS"], [50, 10, 90], ["NO WORK"])
go(W + ["WORK F*D*COS"], [30, 5, 180], ["W=⁻150 J", "AGAINST THE MOTION"])
go(W + ["WORK=CHANGE KE"], [6, 3, 1, 0.8], ["W=⁻24 J", "=⁻30 N"])
go(W + ["POWER=W/T"], [1960, 0.8], ["P=2450 W", f"={n(2450 / 746)} HP"])
go(W + ["LIFTING POWER"], [60, 4, 5], [f"W={n(60 * g * 4)} J", f"P={n(60 * g * 4 / 5)} W"])
go(W + ["POWER=F*V"], [300, 12], ["P=3600 W"])
go(W + ["F-D GRAPH", "TRIANGLE"], [40, 6], ["W=120 J"])
go(W + ["F-D GRAPH", "TRAPEZOID"], [10, 30, 4], ["W=80 J"])
# momentum
P = ["MOMENTUM"]; PM = P + ["MORE"]
go(P + ["STICK TOGETHER"], [3, 4, 1, 0], ["V'=3 M/S", "KE BEFORE=24 J", "KE AFTER=18 J", "KE LOST=6 J"], show=True)
go(P + ["STICK TOGETHER"], [2, 3, 4, -3], ["V'=⁻1 M/S", "MOVES LEFT"])
go(P + ["BOUNCE (1 KNOWN)"], [2, 5, 3, 0, 1], ["V2'=2.667 M/S", "KE LOST=13.333 J INELASTIC"])
go(P + ["BOUNCE (1 KNOWN)"], [1, 6, 2, 0, -2], ["V2'=4 M/S", "ELASTIC"])
go(P + ["DROP INTO CART"], [200, 6, 100], ["V'=4 M/S (SLOWER)", "KE BEFORE=3600 J", "KE AFTER=2400 J", "KE LOST=1200 J"], show=True)
go(P + ["DROP INTO CART"], [1500, 20, 80], [f"V'={n(1500 * 20 / 1580)} M/S"])
go(P + ["PUSH APART"], [60, 40, 0, -2], ["V2'=3 M/S", "KE MADE=300 J"])
go(P + ["PUSH APART"], [5, 0.01, 0, -1.2], ["V2'=600 M/S"])
go(P + ["PUSH APART"], [100, 50, 2, 1], ["V2'=4 M/S"])
w5 = 0.05 * 400 / 2.05
go(P + ["BULLET+BLOCK"], [0.05, 400, 2, 6], [f"V'={n(w5)} M/S", f"H={n(w5 ** 2 / 19.6)} M", f"={n(math.degrees(math.acos(1 - (w5 ** 2 / 19.6) / 6)))}°"], show=True)
go(P + ["BULLET+BLOCK"], [0.01, 300, 1.49, 0], [f"V'=2 M/S", f"H={n(4 / 19.6)} M"])
go(PM + ["HEIGHT TO BULLET"], [0.01, 1.99, 0.2], [f"V'={n(math.sqrt(2 * g * 0.2))} M/S", f"BULLET V={n(2 * math.sqrt(2 * g * 0.2) / 0.01)} M/S"])
go(PM + ["BULLET THROUGH"], [0.02, 400, 100, 2], ["V BLOCK=3 M/S"])
go(PM + ["ELASTIC (2 UNKN)"], [1, 4, 1, 0], ["V1'=0 M/S", "V2'=4 M/S"])
go(PM + ["ELASTIC (2 UNKN)"], [2, 3, 1, -3], ["V1'=⁻1 M/S", "V2'=5 M/S"])
go(PM + ["JUMP OFF A CART"], [80, 40, 3, 6], ["V'=1.5 M/S"])
go(PM + ["JUMP OFF A CART"], [80, 40, 3, -3], ["V'=6 M/S"])
go(PM + ["JUMP OFF A CART"], [80, 40, 3, 3], ["V'=3 M/S"])
go(PM + ["3 OBJECTS STICK"], [1, 6, 2, 0, 3, -2], ["V'=0 M/S"])
I = P + ["IMPULSE"]
go(I + ["MOMENTUM P=MV"], [1500, 20], ["P=30000 KG*M/S"])
go(I + ["SPEED AFTER F*T"], [2, 1, 10, 0.5], ["J=5 N*S", "V=3.5 M/S"])
go(I + ["FORCE FROM DV"], [0.15, 30, -20, 0.005], ["J=⁻7.5 N*S", "F=⁻1500 N", "BACKWARD"])
go(I + ["F-T GRAPH", "TRIANGLE"], [400, 0.05, 0.2], ["J=10 N*S", "=50 M/S"])
go(I + ["F-T GRAPH", "TRAPEZOID"], [100, 300, 0.1, 0], ["J=20 N*S"])
go(I + ["BOUNCE VS STOP"], [0.5, 8], ["J=0.5*8=4 N*S".replace("0.5", ".5"), "=8 N*S"])
# multi-step
X = ["MULTI-STEP"]
go(X + ["SLIDE THEN CRASH"], [2, 5, 3], [f"V={n(math.sqrt(2 * g * 5))} M/S", f"V'={n(2 * math.sqrt(2 * g * 5) / 5)} M/S", f"H=V'²/(2G)={n((2 * math.sqrt(2 * g * 5) / 5) ** 2 / 19.6)} M"])
go(X + ["CRASH THEN SLIDE"], [1500, 20, 1000, 0, 0.6], ["V'=12 M/S", f"D={n(144 / (2 * 0.6 * g))} M"])
go(X + ["CRASH THEN SWING"], [0.02, 250, 0.98, 0], ["V'=5 M/S", f"H={n(25 / 19.6)} M"])
go(X + ["SPRING THEN HIT"], [400, 0.1, 1, 1], ["V=2 M/S", "V'=1 M/S"])
go(X + ["DROP AND BOUNCE"], [0.5, 1.8, 0.8, 0.01], [f"J={n(0.5 * (math.sqrt(2 * g * 1.8) + math.sqrt(2 * g * 0.8)))} N*S", f"={n(0.5 * (math.sqrt(2 * g * 1.8) + math.sqrt(2 * g * 0.8)) / 0.01)} N", f"={n(0.5 * g)}"])
go(X + ["CRASH THEN HILL"], [2, 7, 5, 0], ["V'=2 M/S", f"H={n(4 / 19.6)} M"])
# hidden values, find-what routing, notes, set g
Hd = ["MORE", "HIDDEN VALUES"]
go(Hd + ["WEIGHT TO MASS"], [490], ["M=50 KG"])
go(Hd + ["KM/H TO M/S"], [72], ["=20 M/S"])
go(Hd + ["SPEED FROM KE"], [100, 2], ["V=10 M/S"])
go(Hd + ["SPEED FROM P"], [30, 6], ["V=5 M/S"])
go(Hd + ["RAMP HEIGHT"], [10, 30], ["H=5 M"])
go(Hd + ["GRAMS TO KG"], [250], ["M=.25 KG"])
go(["FIND WHAT?", "SPEED", "MORE", "DROP INTO CART"], [200, 6, 100], ["V'=4 M/S"])
go(["FIND WHAT?", "HEIGHT/DISTANCE", "SWING AFTER HIT"], [0.01, 300, 1.49, 0], ["V'=2 M/S"])
go(["FIND WHAT?", "FORCE", "AVERAGE FORCE"], [0.15, 30, -20, 0.005], ["F=⁻1500 N"])
go(["MORE", "SET G (9.8/10)"], [10, "ENERGY+COASTERS", "DROP/HILL SPEED", 20, 0], ["V=20 M/S"])
c = Calc(L, [("menu", "NOTES"), ("menu", "MORE"), ("menu", "SCI NOTATION"), ("key", 26), ("key", 45), ("menu", "BACK"), ("menu", "MORE"), ("menu", "QUIT")])
print("notes:", c.run(), c.menus)
go(["MOMENTUM", "STICK TOGETHER"], [0, 4, 0, 0], ["CHECK YOUR NUMBERS"])
go(["ENERGY+COASTERS", "MORE", "PENDULUM"], [0, 30, 1], ["CHECK YOUR NUMBERS"])
print(count, "runs, FAILURES:", fails)
