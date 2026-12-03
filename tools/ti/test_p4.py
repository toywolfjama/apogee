"""Runs every P4CIRCLE solver in the simulator and checks the work screen against answers computed here in Python."""
import sys, math
from tisim import *
D = sys.argv[1] if len(sys.argv) > 1 else "../../downloads"
L = load(f"{D}/P4CIRCLE.8xp")
g, BG, ME, RE = 9.8, 6.67e-11, 5.97e24, 6.37e6
fails = 0; count = 0
pi = math.pi

def n(x):
    a = abs(x)
    if 0.1 <= a < 1e6: r = round(x, 3)
    elif x == 0: r = 0
    else:
        e = math.floor(math.log10(a)); r = round(x * 10 ** (3 - e)) * 10 ** (e - 3)
    return tidisp(r)

def go(path, ins, expect, show=False):
    global fails, count
    sc = [("menu", m) for m in path] + [("menu", v) if isinstance(v, str) else ("in", v) for v in ins] + [("key", 45), ("menu", "CONTINUE")]
    c = Calc(L, sc); count += 1
    try: c.run()
    except Exception as e:
        fails += 1; print("ERROR", path, ins, e); return
    w = c.works[-1] if c.works else ""
    miss = [e for e in expect if e not in w]
    if miss or c.leak: fails += 1
    print("OK  " if not miss and not c.leak else "FAIL", " > ".join(path[-2:]), ins, "| leak", c.leak, ("MISSING " + str(miss)) if miss else "")
    if show or miss: print("   " + w.replace("!", "\n   "))

B = ["CIRCLE BASICS"]
go(B + ["SPEED FROM T"], [2, 4], [f"V={n(2 * pi * 2 / 4)} M/S", "=.25 HZ", f"A={n((pi) ** 2 / 2)}".replace("A=", "=")], show=True)
go(B + ["PERIOD FROM V"], [5, 10], [f"T={n(2 * pi * 5 / 10)} S"])
go(B + ["RPM/FREQUENCY"], [33, 0.15], [f"={n(33 / 60)} HZ", f"T={n(60 / 33)} S", f"V={n(2 * pi * 0.15 * 33 / 60)} M/S"])
go(B + ["CENTER ACCEL"], [20, 50], ["A=8 M/S²", f"{n(8 / 9.8)} G'S"])
go(B + ["CENTER FORCE"], [1200, 15, 45], ["F=6000 N"])
go(B + ["FIND V, R OR M", "FIND SPEED"], [50, 0.5, 1], ["V=10 M/S"])
go(B + ["FIND V, R OR M", "FIND RADIUS"], [6000, 1200, 15], ["R=45 M"])
go(B + ["FIND V, R OR M", "FIND MASS"], [6000, 15, 45], ["M=1200 KG"])
C = ["CURVES+STRINGS"]
go(C + ["FLAT CURVE"], [1800, 14, 40], ["F=8820 N" if False else "=8820 N", f"FN=MG={n(1800 * g)} N", f"={n(196 / (g * 40))}"])
go(C + ["MAX SPEED CURVE"], [0.5, 40], [f"V={n(math.sqrt(0.5 * g * 40))} M/S", f"={n(3.6 * math.sqrt(0.5 * g * 40))} KM/H"])
go(C + ["BANKED CURVE"], [20, 100], [f"V={n(math.sqrt(g * 100 * math.tan(math.radians(20))))} M/S"])
go(C + ["MORE", "BANK ANGLE"], [20, 100], [f"θ={n(math.degrees(math.atan(400 / (g * 100))))}°"])
go(C + ["FLAT STRING"], [0.2, 3, 0.5], ["T=3.6 N"])
r5 = 1.5 * math.sin(math.radians(30))
go(C + ["CONICAL PEND"], [1.5, 30, 0.4], [f"R={n(r5)}".replace("R=", "="), f"={n(0.4 * g / math.cos(math.radians(30)))} N", f"={n(math.sqrt(g * r5 * math.tan(math.radians(30))))} M/S"], show=True)
go(C + ["ROTOR RIDE"], [2.5, 0.4, 60], [f"={n(math.sqrt(g * 2.5 / 0.4))} M/S", f"WALL FN=MV²/R={n(60 * (g * 2.5 / 0.4) / 2.5)} N"])
go(C + ["MORE", "COIN ON TURNTABL"], [0.3, 0.12], [f"={n(math.sqrt(0.3 * g * 0.12))} M/S", f"MAX RPM=60V/(2πR)={n(60 * math.sqrt(0.3 * g * 0.12) / (2 * pi * 0.12))}"])
go(C + ["MORE", "TABLE+HANGING M"], [0.2, 0.5, 0.1], [f"T=.1*9.8={n(0.98)} N".replace("T=.1*9.8=", "="), f"V={n(math.sqrt(0.98 * 0.5 / 0.2))} M/S"])
# loops
Lp = ["LOOPS+COASTERS"]
vb = math.sqrt(16 + 4 * g * 0.9)
go(Lp + ["STRING TOP/BOTTM"], [0.4, 0.9, "THE TOP", 4], [f"VB=√(4²+4*9.8*.9)={n(vb)} M/S", f"T TOP={n(0.4 * 16 / 0.9 - 0.4 * g)} N",
    f"T BOTTOM={n(0.4 * vb ** 2 / 0.9 + 0.4 * g)} N", f"BOTTOM-TOP={n(6 * 0.4 * g)} N", f"={n(math.sqrt(g * 0.9))} M/S"], show=True)
go(Lp + ["STRING TOP/BOTTM"], [0.4, 0.9, "THE BOTTOM", 6], [f"VT={n(math.sqrt(36 - 4 * g * 0.9))} M/S", f"T BOTTOM={n(0.4 * 36 / 0.9 + 0.4 * g)} N"])
go(Lp + ["STRING TOP/BOTTM"], [0.4, 0.9, "THE BOTTOM", 3], ["NEVER", "REACHES THE TOP"])
go(Lp + ["STRING TOP/BOTTM"], [0.5, 1, "CONSTANT SPEED", 2], [f"T TOP={n(0.5 * 4 - 0.5 * g)} N", "SLACK"])
go(Lp + ["LOOP TOP/BOTTOM"], [60, 10, 12, "TOP OF THE LOOP"], [f"FN={n(60 * 144 / 10 - 60 * g)} N", f"FEELS LIKE {n((60 * 144 / 10 - 60 * g) / (60 * g))} G'S"])
go(Lp + ["LOOP TOP/BOTTOM"], [60, 10, 20, "BOTTOM"], [f"FN={n(60 * 400 / 10 + 60 * g)} N"])
go(Lp + ["LOOP TOP/BOTTOM"], [60, 10, 5, "TOP OF THE LOOP"], ["FALLS OFF"])
go(Lp + ["LOOP TOP/BOTTOM"], [60, 10, 12, "SIDE (HALFWAY)"], [f"FN={n(60 * 144 / 10)} N"])
go(Lp + ["MIN TOP SPEED"], [8], [f"V={n(math.sqrt(g * 8))} M/S", f"={n(math.sqrt(5 * g * 8))} M/S"])
go(Lp + ["MIN START HEIGHT"], [10, 0], ["H=25 M"])
go(Lp + ["MIN START HEIGHT"], [10, 15], [f"H={n(25 - 225 / 19.6)} M"])
H, R, M = 30, 10, 500
A = 2 * g * H; Bv = 2 * g * (H - R); Cv = 2 * g * (H - 2 * R)
go(Lp + ["FROM A HEIGHT"], [H, 0, R, M], [f"V BOTTOM={n(math.sqrt(A))} M/S", f"FN={n(M * g)}+{n(M)}*{n(math.sqrt(A))}²/{n(R)}={n(M * g + M * A / R)} N",
    f"V SIDE={n(math.sqrt(Bv))} M/S", f"V TOP={n(math.sqrt(Cv))} M/S", f"FN TOP={n(M * Cv / R - M * g)} N", "MAKES IT AROUND", "={25} M".replace("{25}", "25")], show=True)
go(Lp + ["FROM A HEIGHT"], [22, 0, 10, 500], [f"FN TOP={n(500 * 2 * g * 2 / 10 - 500 * g)} N", "TOO SLOW"])
go(Lp + ["FROM A HEIGHT"], [15, 0, 10, 500], ["NEVER", "REACHES THE TOP"])
go(Lp + ["HILLS AND DIPS"], [800, 15, 30, "TOP OF A HILL"], [f"FN={n(800 * g - 800 * 225 / 30)} N (LIGHTER)", f"={n(math.sqrt(g * 30))} M/S"])
go(Lp + ["HILLS AND DIPS"], [800, 15, 30, "BOTTOM OF A DIP"], [f"FN={n(800 * g + 800 * 225 / 30)} N (HEAVIER)"])
go(Lp + ["HILLS AND DIPS"], [800, 20, 30, "TOP OF A HILL"], ["AIRBORNE"])
LM = Lp + ["MORE"]
go(LM + ["WATER BUCKET"], [1, 2, 4], [f"MIN V=√(GR)={n(math.sqrt(g))} M/S", f"FN=MV²/R-MG={n(2 * 16 - 2 * g)} N"])
go(LM + ["WATER BUCKET"], [1, 2, 2], ["TOO SLOW"])
go(LM + ["FERRIS WHEEL"], [60, 15, 30], [f"V=2πR/T={n(2 * pi * 15 / 30)} M/S", f"FN TOP={n(60 * g - 60 * (pi) ** 2 / 15)} N", f"FN BOTTOM={n(60 * g + 60 * (pi) ** 2 / 15)} N"])
vp = math.sqrt(2 * g * 2 * (1 - 0.5))
go(LM + ["PENDULUM SWING"], [0.5, 2, 60], [f"V={n(vp)} M/S", f"T BOTTOM={n(0.5 * g + 0.5 * vp ** 2 / 2)} N", f"={n(0.5 * g * 0.5)} N"])
go(LM + ["LEAVES A HILL"], [20], [f"V={n(math.sqrt(g * 20))} M/S"])
vc = math.sqrt(4 + 2 * g * (40 - 12))
go(LM + ["COASTER POINT"], [40, 2, 12, 8, 600, "TOP OF A LOOP"], [f"V={n(vc)} M/S", f"FN={n(600 * vc ** 2 / 8 - 600 * g)} N"])
go(LM + ["COASTER POINT"], [40, 2, 12, 8, 600, "TOP OF A HILL"], ["LEAVES THE TRACK"])
go(LM + ["COASTER POINT"], [10, 0, 12, 8, 600, "BOTTOM OF A DIP"], ["NEVER GETS"])
# gravity
G0 = ["GRAVITY+ORBITS"]
go(G0 + ["FORCE GMM/R²"], [70, 70, 1], [f"F={n(BG * 4900)} N"], show=True)
go(G0 + ["FORCE GMM/R²"], [ME, 7.35e22, 3.84e8], [f"F={n(BG * ME * 7.35e22 / 3.84e8 ** 2)} N", f"={n(BG * ME * 7.35e22 / 3.84e8 ** 2 / ME)} M/S²"])
go(G0 + ["G ON A PLANET"], [0, 0], ["USING EARTH", f"G={n(BG * ME / RE ** 2)} M/S²"])
go(G0 + ["G ON A PLANET"], [7.35e22, 1.74e6], [f"G={n(BG * 7.35e22 / 1.74e6 ** 2)} M/S²"])
go(G0 + ["G AT A HEIGHT"], [0, 0, RE], [f"G={n(BG * ME / (2 * RE) ** 2)} M/S²", "=.25"])
r4 = RE + 4e5; v4 = math.sqrt(BG * ME / r4)
go(G0 + ["ORBIT SPEED+T"], [0, 0, 4e5], [f"V={n(v4)} M/S", f"={n(2 * pi * r4 / v4)} S", f"={n(2 * pi * r4 / v4 / 3600)} HOURS"], show=True)
rg = (BG * ME * 86400 ** 2 / (4 * pi ** 2)) ** (1 / 3)
go(G0 + ["R FROM PERIOD"], [0, 86400, 0], [f"R={n(rg)} M", f"={n((rg - RE) / 1000)} KM"])
go(G0 + ["PLANET MASS", "ORBIT R AND T"], [3.84e8, 27.3 * 86400], [f"M={n(4 * pi ** 2 * 3.84e8 ** 3 / (BG * (27.3 * 86400) ** 2))} KG"])
go(G0 + ["PLANET MASS", "ORBIT R AND V"], [r4, v4], [f"M={n(v4 ** 2 * r4 / BG)} KG"])
go(G0 + ["PLANET MASS", "SURFACE G AND R"], [9.8, RE], [f"M={n(9.8 * RE ** 2 / BG)} KG"])
G9 = G0 + ["MORE"]
go(G9 + ["WEIGHT ON PLANET"], [60, 6.42e23, 3.39e6], [f"WEIGHT={n(60 * BG * 6.42e23 / 3.39e6 ** 2)} N", "ON EARTH=588 N"])
go(G9 + ["WEIGHT IN ORBIT"], [70, 4e5], [f"G THERE=GM/R²={n(BG * ME / r4 ** 2)} M/S²", "FREE FALL"])
go(G9 + ["FORCE=0 POINT"], [ME, 7.35e22, 3.84e8], [f"X={n(3.84e8 / (1 + math.sqrt(7.35e22 / ME)))} M FROM MASS 1"])
R0 = ["MORE", "RATIO QUESTIONS"]
go(R0 + ["CENTER FORCE"], [1, 2, 0.5], ["NEW F=8 TIMES"])
go(R0 + ["GRAVITY FORCE"], [2, 1, 2], ["NEW F=.5 TIMES"])
go(R0 + ["ORBIT V AND T"], [4], ["V TIMES .5", "T TIMES 8"])
go(R0 + ["G ON A PLANET"], [2, 2], ["G TIMES=2/2²=.5", "G THERE=4.9 M/S²"])
Hd = ["MORE", "HIDDEN VALUES"]
go(Hd + ["RPM TO PERIOD"], [30], ["T=2 S", "F=.5 HZ"])
go(Hd + ["KM/H TO M/S"], [90], ["=25 M/S"])
go(Hd + ["WEIGHT TO MASS"], [980], ["M=100 KG"])
go(Hd + ["KM TO M"], [400], ["400 KM=400000 M"])
go(Hd + ["DIAMETER TO R"], [12], ["=6 M"])
go(Hd + ["HEIGHT TO R"], [0, 4e5], ["EARTH R", f"={n(r4)} M"])
go(["FIND WHAT?", "SPEED", "LOOP (ENERGY)"], [H, 0, R, M], ["MAKES IT AROUND"])
go(["FIND WHAT?", "FORCE/TENSION", "TRACK FORCE", "HILL OR DIP"], [800, 15, 30, "BOTTOM OF A DIP"], ["HEAVIER"])
go(["FIND WHAT?", "MIN SPEED/HEIGHT", "LOOP START H"], [10, 0], ["H=25 M"])
go(["FIND WHAT?", "G OR WEIGHT", "WEIGHT IN ORBIT"], [70, 4e5], ["FREE FALL"])
go(["MORE", "SET G (9.8/10)"], [10, "LOOPS+COASTERS", "MIN START HEIGHT", 10, 10], ["H=20 M"])
c = Calc(L, [("menu", "GRAVITY+ORBITS"), ("menu", "MORE"), ("menu", "PLANET DATA"), ("key", 26), ("key", 45), ("menu", "BACK"), ("menu", "MORE"), ("menu", "QUIT")])
print("planet data:", c.run(), c.menus)
c = Calc(L, [("menu", "NOTES"), ("menu", "MORE"), ("menu", "SCI NOTATION"), ("key", 45), ("menu", "BACK"), ("menu", "MORE"), ("menu", "QUIT")])
print("notes:", c.run(), c.menus)
go(["LOOPS+COASTERS", "FROM A HEIGHT"], [30, 0, 0, 500], ["CHECK YOUR NUMBERS"])
go(["CURVES+STRINGS", "CONICAL PEND"], [1, 95, 2], ["CHECK YOUR NUMBERS"])
print(count, "runs, FAILURES:", fails)
