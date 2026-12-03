"""P4CIRCLE: Unit 4 (Circular Motion & Gravity) guided solvers + notes for the TI-84 Plus CE.
g defaults to 9.8. Big G = 6.67E-11. Earth values are filled in when you type 0 for a planet's mass or radius."""
from tilib import *

NOTES = [
 ("CIRCLE BASICS", [
  ["CIRCLE MOTION", "SPEED STAYS THE", "SAME, DIRECTION", "CHANGES, SO IT", "ACCELERATES", "A=V²/R", "TOWARD CENTER"],
  ["PERIOD", "T=TIME FOR 1", " LAP", "V=2PI*R/T", "F=1/T", "RPM T=60/RPM", ""],
 ]),
 ("CENTER FORCE", [
  ["CENTER FORCE", "F=MV²/R", "IT IS A JOB,", "NOT A NEW FORCE", "WHO DOES IT?", "CAR CURVE=FRICT", "STRING=TENSION"],
  ["MORE", "ORBIT=GRAVITY", "LOOP=FN+GRAVITY", "LET GO=FLIES", "OFF STRAIGHT", "(TANGENT LINE)", "NOT OUTWARD"],
 ]),
 ("LOOPS", [
  ["VERTICAL CIRCLE", "TOP", "  T+MG=MV²/R", "BOTTOM", "  T-MG=MV²/R", "TENSION BIGGEST", "AT THE BOTTOM"],
  ["MIN SPEED TOP", "V=SQRT(G*R)", "(TENSION OR FN", " =0 THERE)", "MIN START H", "=2.5R ABOVE THE", "BOTTOM"],
  ["LOOP + ENERGY", "E=E' FOR THE", "SPEED AT EACH", "POINT, THEN", "F=MV²/R FOR", "THE FORCE", ""],
 ]),
 ("HILLS+DIPS", [
  ["HILL TOP", "MG-FN=MV²/R", "FEEL LIGHTER", "FN=0 WHEN", "V=SQRT(G*R)", "", ""],
  ["DIP BOTTOM", "FN-MG=MV²/R", "FEEL HEAVIER", "G'S=FN/MG", "", "", ""],
 ]),
 ("CURVES", [
  ["FLAT CURVE", "FRICTION=MV²/R", "MU*MG=MV²/R", "VMAX=", " SQRT(MU*G*R)", "MASS CANCELS", ""],
  ["BANKED", "TAN θ=V²/(GR)", "NO FRICTION", "NEEDED AT", "THAT SPEED", "", ""],
 ]),
 ("GRAVITY", [
  ["GRAVITY", "F=GM1M2/R²", "G=6.67E-11", "R=CENTER TO", " CENTER", "2X R=1/4 F", ""],
  ["G ON A PLANET", "G=GM/R²", "AT HEIGHT H", "R=R PLANET+H", "2X DISTANCE=", "1/4 THE G", ""],
  ["ORBITS", "GRAVITY IS THE", "CENTER FORCE", "V=SQRT(GM/R)", "T=2PI*R/V", "SATELLITE MASS", "DOESNT MATTER"],
  ["FLOATING", "ASTRONAUTS ARE", "IN FREE FALL", "GRAVITY THERE", "IS STILL ABOUT", "9/10 OF EARTH'S", ""],
 ]),
 ("PLANET DATA", [
  ["EARTH", "M=5.97E24 KG", "R=6.37E6 M", "MOON", "M=7.35E22 KG", "R=1.74E6 M", "DIST=3.84E8 M"],
  ["SUN", "M=1.99E30 KG", "EARTH ORBIT", "R=1.5E11 M", "MARS", "M=6.42E23 KG", "R=3.39E6 M"],
  ["JUPITER", "M=1.90E27 KG", "R=6.99E7 M", "1 DAY=86400 S", "1 YEAR=", " 3.16E7 S", ""],
 ]),
 ("RATIOS", [
  ["RATIOS", "F=MV²/R", "2X SPEED=4X F", "2X R=1/2 F", "GRAVITY", "2X DISTANCE=", "1/4 FORCE"],
 ]),
 ("SCI NOTATION", [
  ["SCI NOTATION", "TYPE 6.67E-11", "", "6.67 2ND ,", "(-) 11", "2ND , GIVES E", ""],
 ]),
]

L = []
add = L.extend
add(["ClrHome", 'Disp "LOADING..."'])
code, ranges = slides(NOTES)
add(code)
add(["9.8→G", "Degree"] + FMT)
add(["Lbl M",
     'Menu("P4CIRCLE UNIT 4","FIND WHAT?",FW,"CIRCLE BASICS",B0,"CURVES+STRINGS",C0,"LOOPS+COASTERS",L0,"GRAVITY+ORBITS",G0,"NOTES",NM,"MORE",MO',
     "Lbl MO", 'Menu("MORE","RATIO QUESTIONS",R0,"HIDDEN VALUES",H0,"SET G (9.8/10)",ZZ,"QUIT",Q,"BACK",M',
     "Lbl FW",
     'Menu("FIND WHAT?","SPEED",F1,"FORCE/TENSION",F2,"PERIOD/RPM",B0,"MIN SPEED/HEIGHT",F3,"G OR WEIGHT",F4,"ORBITS",G0,"BACK",M',
     "Lbl F1",
     'Menu("SPEED","FROM PERIOD",B1,"FROM RPM",B3,"FROM CENTER F",BV,"MAX ON A CURVE",C2,"LOOP (ENERGY)",L5,"ORBIT SPEED",G4,"BACK",FW',
     "Lbl F2",
     'Menu("FORCE/TENSION","CENTER FORCE",B5,"FLAT CURVE",C1,"STRING TENSION",L1,"TRACK FORCE",F6,"GRAVITY GMM/R²",G1,"CONICAL PEND",C5,"BACK",FW',
     "Lbl F6",
     'Menu("TRACK FORCE","LOOP TOP/BOTTOM",L2,"HILL OR DIP",L6,"FROM A HEIGHT",L5,"FERRIS WHEEL",L8,"COASTER POINT",LC,"BACK",F2',
     "Lbl F3",
     'Menu("MIN SPEED/HEIGHT","LOOP TOP SPEED",L3,"LOOP START H",L4,"WATER BUCKET",L7,"LEAVES A HILL",LB,"ROTOR RIDE",C6,"BACK",FW',
     "Lbl F4",
     'Menu("G OR WEIGHT","G ON A PLANET",G2,"G AT A HEIGHT",G3,"WEIGHT ON PLANET",G7,"WEIGHT IN ORBIT",GB,"BACK",FW',
     "Lbl B0",
     'Menu("CIRCLE BASICS","SPEED FROM T",B1,"PERIOD FROM V",B2,"RPM/FREQUENCY",B3,"CENTER ACCEL",B4,"CENTER FORCE",B5,"FIND V, R OR M",B6,"BACK",M',
     "Lbl B6", 'Menu("FROM F=MV²/R","FIND SPEED",BV,"FIND RADIUS",BR,"FIND MASS",BM,"BACK",B0',
     "Lbl C0",
     'Menu("CURVES+STRINGS","FLAT CURVE",C1,"MAX SPEED CURVE",C2,"BANKED CURVE",C3,"FLAT STRING",C4,"CONICAL PEND",C5,"ROTOR RIDE",C6,"MORE",C9',
     "Lbl C9", 'Menu("CURVES MORE","COIN ON TURNTABL",C7,"TABLE+HANGING M",C8,"BANK ANGLE",CA,"BACK",C0',
     "Lbl L0",
     'Menu("LOOPS+COASTERS","STRING TOP/BOTTM",L1,"LOOP TOP/BOTTOM",L2,"MIN TOP SPEED",L3,"MIN START HEIGHT",L4,"FROM A HEIGHT",L5,"HILLS AND DIPS",L6,"MORE",L9',
     "Lbl L9",
     'Menu("LOOPS MORE","WATER BUCKET",L7,"FERRIS WHEEL",L8,"PENDULUM SWING",LA,"LEAVES A HILL",LB,"COASTER POINT",LC,"BACK",L0',
     "Lbl G0",
     'Menu("GRAVITY+ORBITS","FORCE GMM/R²",G1,"G ON A PLANET",G2,"G AT A HEIGHT",G3,"ORBIT SPEED+T",G4,"R FROM PERIOD",G5,"PLANET MASS",G6,"MORE",G9',
     "Lbl G9",
     'Menu("GRAVITY MORE","WEIGHT ON PLANET",G7,"WEIGHT IN ORBIT",GB,"FORCE=0 POINT",GA,"PLANET DATA",GD,"BACK",G0',
     "Lbl G6",
     'Menu("PLANET MASS FROM","ORBIT R AND T",GE,"ORBIT R AND V",GF,"SURFACE G AND R",GG,"BACK",G0',
     "Lbl R0",
     'Menu("RATIO QUESTIONS","CENTER FORCE",RA,"GRAVITY FORCE",RB,"ORBIT V AND T",RC,"G ON A PLANET",RD,"BACK",MO',
     "Lbl H0",
     'Menu("HIDDEN VALUES","RPM TO PERIOD",H1,"KM/H TO M/S",H2,"WEIGHT TO MASS",H3,"KM TO M",H4,"DIAMETER TO R",H5,"HEIGHT TO R",H6,"BACK",MO'])

S = []
BG = "6.67ᴇ⁻11"
EARTH = ["0→E", "If M=0", "Then", "5.97ᴇ24→M", "1→E", "End", "If R=0", "Then", "6.37ᴇ6→R", "1→E", "End"]
earth_lines = cond("E=1", ["USING EARTH: M=5.97ᴇ24 KG", "R=6.37ᴇ6 M"])
SCI = "SCI NOTATION: 2ND , = E"

# ------------------------------------------------------------------ basics
S += solver("B1", "SPEED FROM THE PERIOD", ["PERIOD T=TIME FOR 1 LAP"], [("R", "RADIUS", "M"), ("T", "PERIOD", "S")],
    ["2πR/T→V", "V²/R→A"],
    ["ONE LAP=2πR IN TIME T", "V=2πR/T=2π*{R}/{T}", "V={V} M/S", "FREQUENCY F=1/T={1/T} HZ", "RPM=60/T={60/T}",
     "CENTER ACCEL A=V²/R", "A={V}²/{R}={A} M/S²"], "B0", guard="R≤0 or T≤0")
S += solver("B2", "PERIOD FROM THE SPEED", [], [("R", "RADIUS", "M"), ("V", "SPEED", "M/S")], ["2πR/V→T"],
    ["V=2πR/T SO T=2πR/V", "T=2π*{R}/{V}", "T={T} S", "FREQUENCY={1/T} HZ", "RPM={60/T}"], "B0", guard="R≤0 or V≤0")
S += solver("B3", "RPM OR FREQUENCY", ["RADIUS 0 TO SKIP SPEED"], [("N", "RPM", ""), ("R", "RADIUS", "M")],
    ["N/60→F", "60/N→T", "2πRF→V"],
    ["F=RPM/60={N}/60={F} HZ", "PERIOD T=1/F=60/RPM", "T={T} S"], "B0",
    cond("R>0", ["V=2πR/T=2π*{R}/{T}", "V={V} M/S", "A=V²/R={V²/R} M/S²"]), guard="N≤0 or R<0")
S += solver("B4", "CENTRIPETAL ACCELERATION", ["IT POINTS TO THE CENTER"], [("V", "SPEED", "M/S"), ("R", "RADIUS", "M")], ["V²/R→A"],
    ["A=V²/R={V}²/{R}", "A={A} M/S²", "THAT IS {A/G} G'S"], "B0", guard="R≤0")
S += solver("B5", "CENTER FORCE F=MV²/R", ["THE NET FORCE TOWARD", "THE CENTER"], [("M", "MASS", "KG"), ("V", "SPEED", "M/S"), ("R", "RADIUS", "M")],
    ["MV²/R→F"], ["F=MV²/R={M}*{V}²/{R}", "F={F} N", "A=V²/R={V²/R} M/S²"], "B0", guard="R≤0")
S += solver("BV", "SPEED FROM CENTER FORCE", ["STRING BREAKS AT A FORCE?", "THAT GIVES THE MAX SPEED"],
    [("F", "FORCE", "N"), ("M", "MASS", "KG"), ("R", "RADIUS", "M")], ["√(FR/M)→V"],
    ["F=MV²/R SO V=√(FR/M)", "V=√({F}*{R}/{M})", "V={V} M/S"], "B6", guard="M≤0 or F*R<0")
S += solver("BR", "RADIUS FROM CENTER FORCE", [], [("F", "FORCE", "N"), ("M", "MASS", "KG"), ("V", "SPEED", "M/S")], ["MV²/F→R"],
    ["F=MV²/R SO R=MV²/F", "R={M}*{V}²/{F}", "R={R} M"], "B6", guard="F≤0")
S += solver("BM", "MASS FROM CENTER FORCE", [], [("F", "FORCE", "N"), ("V", "SPEED", "M/S"), ("R", "RADIUS", "M")], ["FR/V²→M"],
    ["F=MV²/R SO M=FR/V²", "M={F}*{R}/{V}²", "M={M} KG"], "B6", guard="V=0")
# ------------------------------------------------------------------ curves and strings
S += solver("C1", "CAR ON A FLAT CURVE", ["FRICTION IS THE CENTER", "FORCE"], [("M", "MASS", "KG"), ("V", "SPEED", "M/S"), ("R", "RADIUS", "M")],
    ["MV²/R→F", "MG→N", "V²/(GR)→K"],
    ["FRICTION=MV²/R", "F={M}*{V}²/{R}={F} N", "FN=MG={N} N", "MU NEEDED=F/FN=V²/(GR)", "MU={V}²/({G}*{R})={K}",
     "LESS MU THAN THAT: SKIDS"], "C0", guard="R≤0")
S += solver("C2", "MAX SPEED ON A CURVE", ["FLAT CURVE, MASS CANCELS"], [("K", "MU", ""), ("R", "RADIUS", "M")],
    ["√(KGR)→V"],
    ["MU*MG=MV²/R", "V=√(MU*G*R)", "V=√({K}*{G}*{R})", "V={V} M/S", "={3.6V} KM/H", "={2.237V} MPH"], "C0", guard="K<0 or R<0")
S += solver("C3", "BANKED CURVE (NO FRICTION)", ["ANGLE OF THE BANK"], [("θ", "ANGLE", "DEG"), ("R", "RADIUS", "M")],
    ["√(GRtan(θ))→V"],
    ["FN COS θ=MG", "FN SIN θ=MV²/R", "DIVIDE: TAN θ=V²/(GR)", "V=√(GR TAN θ)", "V=√({G}*{R}*TAN {θ})", "V={V} M/S",
     "AT THIS SPEED NO FRICTION", "IS NEEDED"], "C0", guard="R≤0 or θ≤0 or θ≥90")
S += solver("CA", "BANK ANGLE FOR A SPEED", [], [("V", "SPEED", "M/S"), ("R", "RADIUS", "M")], ["tan⁻¹(V²/(GR))→θ"],
    ["TAN θ=V²/(GR)", "={V}²/({G}*{R})={V²/(GR)}", "θ={θ}°"], "C9", guard="R≤0")
S += solver("C4", "BALL ON A FLAT STRING", ["HORIZONTAL CIRCLE ON A", "TABLE: TENSION=MV²/R"], [("M", "MASS", "KG"), ("V", "SPEED", "M/S"), ("R", "STRING", "M")],
    ["MV²/R→T"], ["TENSION=MV²/R", "T={M}*{V}²/{R}", "T={T} N", "IF IT BREAKS IT FLIES OFF", "IN A STRAIGHT LINE"], "C0", guard="R≤0")
S += solver("C5", "CONICAL PENDULUM", ["ANGLE FROM STRAIGHT DOWN"], [("L", "STRING", "M"), ("θ", "ANGLE", "DEG"), ("M", "MASS", "KG")],
    ["Lsin(θ)→R", "MG/cos(θ)→T", "√(GRtan(θ))→V", "2πR/V→P"],
    ["CIRCLE RADIUS R=L SIN θ", "R={L}*SIN {θ}={R} M", "UP-DOWN: T COS θ=MG", "T={MG}/COS {θ}={T} N", "IN: T SIN θ=MV²/R",
     "V=√(GR TAN θ)={V} M/S", "PERIOD=2πR/V={P} S"], "C0", guard="L≤0 or θ≤0 or θ≥90")
S += solver("C6", "ROTOR RIDE", ["WALL PUSHES IN (FN),", "FRICTION HOLDS YOU UP"],
    [("R", "RADIUS", "M"), ("K", "MU", ""), ("M", "MASS", "KG")],
    ["√(GR/K)→V", "2πR/V→T", "MV²/R→N"],
    ["FRICTION=MG AND", "FRICTION=MU*FN=MU*MV²/R", "MU*MV²/R=MG", "MIN V=√(GR/MU)", "V=√({G}*{R}/{K})={V} M/S",
     "PERIOD=2πR/V={T} S", "WALL FN=MV²/R={N} N", "FRICTION=MG={MG} N"], "C0", guard="R≤0 or K≤0")
S += solver("C7", "COIN ON A TURNTABLE", ["HOW FAST BEFORE IT SLIDES"], [("K", "MU", ""), ("R", "RADIUS", "M")],
    ["√(KGR)→V", "60V/(2πR)→N"],
    ["FRICTION=CENTER FORCE", "MU*MG=MV²/R", "V MAX=√(MU*G*R)", "=√({K}*{G}*{R})={V} M/S", "MAX RPM=60V/(2πR)={N}"], "C9", guard="R≤0 or K<0")
S += solver("C8", "TABLE + HANGING MASS", ["STRING THROUGH A HOLE:", "HANGING WEIGHT=TENSION"],
    [("A", "PUCK", "KG"), ("R", "RADIUS", "M"), ("B", "HANGING", "KG")],
    ["BG→T", "√(TR/A)→V", "2πR/V→P"],
    ["TENSION=HANGING WEIGHT", "T={B}*{G}={T} N", "T=M PUCK*V²/R", "V=√(TR/M)=√({T}*{R}/{A})", "V={V} M/S", "PERIOD={P} S"], "C9", guard="A≤0 or R≤0 or B<0")
# ------------------------------------------------------------------ loops and coasters
S += ["Lbl L1", "ClrHome", 'Disp "BALL ON A STRING IN A","VERTICAL CIRCLE"', 'Input "MASS (KG) ",M', 'Input "STRING (M) ",R', '"L0"→Str7', "If R≤0 or M≤0", "Goto ER",
      'Menu("SPEED GIVEN AT","THE TOP",LD,"THE BOTTOM",LE,"CONSTANT SPEED",LG',
      "Lbl LD", 'Input "TOP V (M/S) ",V', "√(V²+4GR)→U", "1→Z", "Goto LF",
      "Lbl LE", 'Input "BOTTOM V (M/S) ",U', "U²-4GR→X", "0→V", "If X≥0", "√(X)→V", "2→Z", "If X<0", "4→Z", "Goto LF",
      "Lbl LG", 'Input "SPEED (M/S) ",V', "V→U", "3→Z",
      "Lbl LF", "√((U²+V²)/2)→W", "MV²/R-MG→T", "MU²/R+MG→B", "MW²/R→S"]
S += assign(["GIVEN", "MASS={M} KG  STRING={R} M"])
S += cond("Z=1", ["TOP V={V} M/S", "ENERGY TO THE BOTTOM:", "VB²=VT²+2G(2R)", "VB=√({V}²+4*{G}*{R})={U} M/S"])
S += cond("Z=2 or Z=4", ["BOTTOM V={U} M/S", "ENERGY TO THE TOP:", "VT²=VB²-2G(2R)", "VT²={U}²-4*{G}*{R}={X}"])
S += cond("Z=4", ["NEGATIVE: IT NEVER", "REACHES THE TOP"])
S += cond("Z=2", ["VT={V} M/S"])
S += cond("Z=3", ["CONSTANT SPEED {V} M/S"])
S += cond("Z≠4", ["TOP: T+MG=MV²/R", "T={M}*{V}²/{R}-{MG}", "T TOP={T} N", "SIDE: T=MV²/R", "T SIDE={S} N",
                  "BOTTOM: T-MG=MV²/R", "T={M}*{U}²/{R}+{MG}", "T BOTTOM={B} N", "BOTTOM-TOP={B-T} N"])
S += cond("Z≠4 and T<0", ["T TOP<0: STRING GOES", "SLACK, TOO SLOW AT THE TOP"])
S += cond("Z≠4", ["MIN TOP SPEED=√(GR)", "={√(GR)} M/S"]) + show("L0")
# loop track at one point
S += ["Lbl L2", "ClrHome", 'Disp "RIDER INSIDE A LOOP","TRACK PUSHES IN (FN)"', 'Input "MASS (KG) ",M', 'Input "RADIUS (M) ",R', 'Input "SPEED (M/S) ",V',
      '"L0"→Str7', "If R≤0 or M≤0", "Goto ER", "MV²/R→F", 'Menu("WHERE ON LOOP?","TOP OF THE LOOP",LH,"BOTTOM",LI,"SIDE (HALFWAY)",LJ',
      "Lbl LH", "F-MG→N", "1→Z", "Goto LK", "Lbl LI", "F+MG→N", "2→Z", "Goto LK", "Lbl LJ", "F→N", "3→Z", "Lbl LK"]
S += assign(["GIVEN", "M={M} KG R={R} M V={V} M/S", "MV²/R={M}*{V}²/{R}={F} N"])
S += cond("Z=1", ["TOP: FN+MG=MV²/R", "FN={F}-{MG}", "FN={N} N"])
S += cond("Z=2", ["BOTTOM: FN-MG=MV²/R", "FN={F}+{MG}", "FN={N} N"])
S += cond("Z=3", ["SIDE: FN=MV²/R (GRAVITY", "IS ALONG THE TRACK)", "FN={N} N"])
S += cond("N<0", ["FN<0: NOT FAST ENOUGH,", "IT FALLS OFF THE TRACK"], ["FEELS LIKE {N/(MG)} G'S"]) + show("L0")
S += solver("L3", "MIN SPEED AT THE TOP", ["LOOP OR STRING: AT THE MIN", "ONLY GRAVITY PULLS IN"], [("R", "RADIUS", "M")],
    ["√(GR)→V", "√(5GR)→U"],
    ["AT THE MIN FN (OR T)=0", "MG=MV²/R", "V=√(GR)=√({G}*{R})", "V={V} M/S", "MATCHING BOTTOM SPEED", "=√(5GR)={U} M/S"], "L0", guard="R≤0")
S += solver("L4", "MIN START HEIGHT (LOOP)", ["NO FRICTION. START V 0", "IF IT STARTS AT REST"], [("R", "RADIUS", "M"), ("U", "START V", "M/S")],
    ["2.5R-U²/(2G)→H"],
    ["TOP OF LOOP NEEDS V²=GR", "E=E': GH+1/2V0²=G(2R)+1/2GR", "H=2.5R-V0²/(2G)", "H=2.5*{R}-{U}²/(2*{G})", "H={H} M", "(ABOVE THE LOOP BOTTOM)"], "L0",
    cond("H<0", ["NEGATIVE: IT MAKES IT EVEN", "FROM THE BOTTOM"]), guard="R≤0")
S += solver("L5", "COASTER LOOP FROM A HEIGHT", ["H=START ABOVE LOOP BOTTOM", "NO FRICTION. START V 0"],
    [("H", "START H", "M"), ("U", "START V", "M/S"), ("R", "LOOP R", "M"), ("M", "MASS", "KG")],
    ["U²+2GH→A", "U²+2G(H-R)→B", "U²+2G(H-2R)→C", "√(A)→X", "MX²/R+MG→N",
     "0→Y", "0→W", "If B≥0", "√(B)→W", "If C≥0", "√(C)→Y", "MW²/R→S", "MY²/R-MG→T"],
    ["E=E' FOR EVERY SPEED", "BOTTOM: V²=V0²+2GH", "V²={U}²+2*{G}*{H}={A}", "V BOTTOM={X} M/S", "FN-MG=MV²/R",
     "FN={MG}+{M}*{X}²/{R}={N} N", "FEELS LIKE {N/(MG)} G'S"], "L0",
    cond("B<0", ["IT NEVER GETS HALFWAY UP"]) +
    cond("B≥0", ["SIDE: V²=V0²+2G(H-R)={B}", "V SIDE={W} M/S", "FN=MV²/R={S} N"]) +
    cond("C<0 and B≥0", ["TOP: V²={C}, IT NEVER", "REACHES THE TOP"]) +
    cond("C≥0", ["TOP: V²=V0²+2G(H-2R)={C}", "V TOP={Y} M/S", "FN+MG=MV²/R", "FN={M}*{Y}²/{R}-{MG}", "FN TOP={T} N"]) +
    cond("C≥0 and T≥0", ["FN≥0: IT MAKES IT AROUND", "FEELS LIKE {T/(MG)} G'S AT TOP"]) +
    cond("C≥0 and T<0", ["FN<0: TOO SLOW, IT FALLS", "OFF NEAR THE TOP"]) +
    assign(["MIN START H=2.5R-V0²/(2G)", "={2.5R-U²/(2G)} M"], True), guard="R≤0 or M≤0 or H<0")
S += ["Lbl L6", "ClrHome", 'Disp "HILLS AND DIPS"', 'Input "MASS (KG) ",M', 'Input "SPEED (M/S) ",V', 'Input "RADIUS (M) ",R', '"L0"→Str7', "If R≤0 or M≤0", "Goto ER", "MV²/R→F",
      'Menu("WHERE?","TOP OF A HILL",LL,"BOTTOM OF A DIP",LM', "Lbl LL", "MG-F→N", "1→Z", "Goto LN", "Lbl LM", "MG+F→N", "2→Z", "Lbl LN"]
S += assign(["GIVEN", "M={M} KG V={V} M/S R={R} M", "MV²/R={F} N  MG={MG} N"])
S += cond("Z=1", ["HILL TOP: MG-FN=MV²/R", "FN={MG}-{F}", "FN={N} N (LIGHTER)", "WEIGHTLESS AT V=√(GR)", "={√(GR)} M/S"])
S += cond("Z=2", ["DIP: FN-MG=MV²/R", "FN={MG}+{F}", "FN={N} N (HEAVIER)"])
S += cond("N<0", ["FN<0: THE CAR LEAVES THE", "ROAD (AIRBORNE)"], ["FEELS LIKE {N/(MG)} G'S"]) + show("L0")
S += solver("L7", "WATER BUCKET", ["SPEED AT TOP 0 TO JUST", "FIND THE MINIMUM"], [("R", "RADIUS", "M"), ("M", "WATER", "KG"), ("V", "TOP V", "M/S")],
    ["√(GR)→U", "60U/(2πR)→N", "MV²/R-MG→F"],
    ["AT THE TOP GRAVITY ALONE", "MUST BE ENOUGH: MG≤MV²/R", "MIN V=√(GR)={U} M/S", "MIN RPM=60V/(2πR)={N}"], "L9",
    cond("V>0 and F≥0", ["AT {V} M/S THE BUCKET", "PUSHES ON THE WATER", "FN=MV²/R-MG={F} N"]) +
    cond("V>0 and F<0", ["AT {V} M/S IT'S TOO SLOW:", "THE WATER FALLS OUT"]), guard="R≤0")
S += solver("L8", "FERRIS WHEEL", ["PERIOD=TIME FOR 1 TURN"], [("M", "MASS", "KG"), ("R", "RADIUS", "M"), ("T", "PERIOD", "S")],
    ["2πR/T→V", "MV²/R→F", "MG-F→A", "MG+F→B"],
    ["V=2πR/T={V} M/S", "MV²/R={F} N", "TOP: MG-FN=MV²/R", "FN TOP={A} N (LIGHTER)", "BOTTOM: FN-MG=MV²/R",
     "FN BOTTOM={B} N (HEAVIER)", "NORMAL WEIGHT MG={MG} N"], "L9", guard="R≤0 or T≤0 or M≤0")
S += solver("LA", "PENDULUM SWING", ["ANGLE FROM STRAIGHT DOWN,", "RELEASED FROM REST"], [("M", "MASS", "KG"), ("L", "STRING", "M"), ("θ", "ANGLE", "DEG")],
    ["L(1-cos(θ))→H", "√(2GH)→V", "MG+MV²/L→T", "MGcos(θ)→A"],
    ["DROP H=L(1-COS θ)={H} M", "BOTTOM SPEED V=√(2GH)", "V={V} M/S", "BOTTOM: T-MG=MV²/L", "T={MG}+{M}*{V}²/{L}", "T BOTTOM={T} N",
     "AT THE RELEASE POINT V=0", "T=MG COS θ={A} N"], "L9", guard="L≤0 or M≤0")
S += solver("LB", "FASTEST OVER A HILL", ["FASTER THAN THIS AND IT", "LEAVES THE ROAD"], [("R", "RADIUS", "M")], ["√(GR)→V"],
    ["AIRBORNE WHEN FN=0", "MG=MV²/R", "V=√(GR)=√({G}*{R})", "V={V} M/S", "={3.6V} KM/H"], "L9", guard="R≤0")
S += ["Lbl LC", "ClrHome", 'Disp "COASTER POINT","SPEED FROM ENERGY, THEN","THE TRACK FORCE"', 'Input "START H (M) ",H', 'Input "START V (M/S) ",U',
      'Input "POINT H (M) ",J', 'Input "RADIUS (M) ",R', 'Input "MASS (KG) ",M', '"L9"→Str7', "If R≤0 or M≤0", "Goto ER",
      'Menu("THE POINT IS","TOP OF A HILL",LO,"BOTTOM OF A DIP",LP,"TOP OF A LOOP",LQ,"BOTTOM OF LOOP",LR',
      "Lbl LO", "1→Z", "Goto LS", "Lbl LP", "2→Z", "Goto LS", "Lbl LQ", "3→Z", "Goto LS", "Lbl LR", "4→Z",
      "Lbl LS", "U²+2G(H-J)→A", "0→V", "If A≥0", "√(A)→V", "MV²/R→F", "MG-F→N", "If Z=2 or Z=4", "MG+F→N", "If Z=3", "F-MG→N"]
S += assign(["GIVEN", "START H={H} M V={U} M/S", "POINT H={J} M  R={R} M", "M={M} KG", "E=E': V²=V0²+2G(H0-H)", "V²={U}²+2*{G}*({H}-{J})", "V²={A}"])
S += cond("A<0", ["NEGATIVE: IT NEVER GETS", "TO THIS POINT"])
S += cond("A≥0", ["V={V} M/S", "MV²/R={F} N"])
S += cond("A≥0 and Z=1", ["HILL: FN=MG-MV²/R"]) + cond("A≥0 and (Z=2 or Z=4)", ["BOTTOM: FN=MG+MV²/R"]) + cond("A≥0 and Z=3", ["LOOP TOP: FN=MV²/R-MG"])
S += cond("A≥0", ["FN={N} N"])
S += cond("A≥0 and N<0", ["FN<0: IT LEAVES THE TRACK"]) + cond("A≥0 and N≥0", ["FEELS LIKE {N/(MG)} G'S"]) + show("L9")
# ------------------------------------------------------------------ gravity and orbits
S += solver("G1", "GRAVITY F=GM1M2/R²", [SCI, "R=CENTER TO CENTER"], [("A", "MASS 1", "KG"), ("B", "MASS 2", "KG"), ("R", "DISTANCE", "M")],
    [f"{BG}AB/R²→F"],
    ["F=GM1M2/R²", "F=6.67ᴇ⁻11*{A}*{B}/{R}²", "F={F} N", "SAME FORCE ON BOTH (3RD LAW)", "ACCEL OF 1=F/M1={F/A} M/S²", "ACCEL OF 2=F/M2={F/B} M/S²"], "G0", guard="R≤0")
S += solver("G2", "G ON A PLANET", [SCI, "TYPE 0 FOR EARTH"], [("M", "PLANET M", "KG"), ("R", "PLANET R", "M")],
    EARTH + [f"{BG}M/R²→A"], [], "G0",
    earth_lines + assign(["G=GM/R²", "G=6.67ᴇ⁻11*{M}/{R}²", "G={A} M/S²", "THAT IS {A/9.8} TIMES EARTH'S"], True), guard="M<0 or R<0")
S += solver("G3", "G AT A HEIGHT", [SCI, "0 FOR EARTH. H=ABOVE THE", "SURFACE"], [("M", "PLANET M", "KG"), ("R", "PLANET R", "M"), ("H", "HEIGHT", "M")],
    EARTH + ["R+H→D", f"{BG}M/D²→A", f"{BG}M/R²→B"], [], "G0",
    earth_lines + assign(["DISTANCE R=R PLANET+H", "R={R}+{H}={D} M", "G=GM/R²=6.67ᴇ⁻11*{M}/{D}²", "G={A} M/S²",
                          "SURFACE G={B} M/S²", "RATIO=(R PLANET/R)²={A/B}"], True), guard="M<0 or R<0 or H<0")
S += solver("G4", "ORBIT SPEED AND PERIOD", [SCI, "0=EARTH. H=ABOVE SURFACE"], [("M", "PLANET M", "KG"), ("R", "PLANET R", "M"), ("H", "HEIGHT", "M")],
    EARTH + ["R+H→D", f"√({BG}M/D)→V", "2πD/V→T"], [], "G0",
    earth_lines + assign(["ORBIT R=R PLANET+H={D} M", "GRAVITY=CENTER FORCE", "GMM/R²=MV²/R", "V=√(GM/R)", "V=√(6.67ᴇ⁻11*{M}/{D})",
                          "V={V} M/S", "T=2πR/V={T} S", "={T/3600} HOURS", "={T/86400} DAYS", "G THERE=V²/R={V²/D} M/S²",
                          "SATELLITE MASS CANCELS"], True), guard="M<0 or R<0 or H<0")
S += solver("G5", "ORBIT RADIUS FROM PERIOD", [SCI, "0 FOR EARTH. 1 DAY=86400 S"], [("M", "PLANET M", "KG"), ("T", "PERIOD", "S"), ("R", "PLANET R", "M")],
    EARTH + [f"({BG}MT²/(4π²))^(1/3)→D", "D-R→H"], [], "G0",
    earth_lines + assign(["GM/R²=4π²R/T²", "R³=GMT²/(4π²)", "R=(6.67ᴇ⁻11*{M}*{T}²/(4π²))^(1/3)", "R={D} M (FROM THE CENTER)",
                          "HEIGHT=R-R PLANET={H} M", "={H/1000} KM"], True), guard="M<0 or T≤0 or R<0")
S += solver("GE", "PLANET MASS: ORBIT R AND T", [SCI], [("D", "ORBIT R", "M"), ("T", "PERIOD", "S")], [f"4π²D^3/({BG}T²)→M"],
    ["GM/R²=4π²R/T²", "M=4π²R³/(GT²)", "M=4π²*{D}³/(6.67ᴇ⁻11*{T}²)", "M={M} KG"], "G6", guard="D≤0 or T≤0")
S += solver("GF", "PLANET MASS: ORBIT R AND V", [SCI], [("D", "ORBIT R", "M"), ("V", "SPEED", "M/S")], [f"V²D/{BG}→M"],
    ["GM/R²=V²/R", "M=V²R/G", "M={V}²*{D}/6.67ᴇ⁻11", "M={M} KG"], "G6", guard="D≤0")
S += solver("GG", "PLANET MASS: G AND R", [SCI], [("A", "G THERE", "M/S²"), ("R", "PLANET R", "M")], [f"AR²/{BG}→M"],
    ["G=GM/R² SO M=GR²/G", "M={A}*{R}²/6.67ᴇ⁻11", "M={M} KG"], "G6", guard="R≤0")
S += solver("G7", "WEIGHT ON A PLANET", [SCI, "0 FOR EARTH"], [("W", "YOUR MASS", "KG"), ("M", "PLANET M", "KG"), ("R", "PLANET R", "M")],
    EARTH + [f"{BG}M/R²→A", "WA→F"], [], "G9",
    earth_lines + assign(["G=GM/R²={A} M/S²", "WEIGHT=MG={W}*{A}", "WEIGHT={F} N", "ON EARTH={9.8W} N", "MASS STAYS {W} KG"], True), guard="M<0 or R<0")
S += solver("GB", "WEIGHT IN ORBIT", ["AROUND EARTH", "H=HEIGHT ABOVE THE SURFACE"], [("W", "YOUR MASS", "KG"), ("H", "HEIGHT", "M")],
    ["6.37ᴇ6+H→D", f"{BG}*5.97ᴇ24/D²→A", "WA→F"],
    ["R=6.37ᴇ6+{H}={D} M", "G THERE=GM/R²={A} M/S²", "GRAVITY ON YOU={F} N", "={A/9.8} OF YOUR EARTH WEIGHT",
     "YOU FLOAT BECAUSE YOU AND", "THE SHIP ARE BOTH FALLING", "(FREE FALL), NOT BECAUSE", "GRAVITY IS GONE"], "G9", guard="H<0")
S += solver("GA", "WHERE GRAVITY CANCELS", ["POINT BETWEEN 2 MASSES", SCI], [("A", "MASS 1", "KG"), ("B", "MASS 2", "KG"), ("D", "DISTANCE", "M")],
    ["D/(1+√(B/A))→X"],
    ["GM1/X²=GM2/(D-X)²", "X=D/(1+√(M2/M1))", "X={D}/(1+√({B}/{A}))", "X={X} M FROM MASS 1", "={D-X} M FROM MASS 2"], "G9", guard="A≤0 or B≤0 or D≤0")
S += ["Lbl GD", f"{ranges['PLANET DATA'][0]}→A", f"{ranges['PLANET DATA'][1]}→B", "Goto S"]
# ------------------------------------------------------------------ ratios
S += solver("RA", "RATIO: CENTER FORCE", ["TYPE HOW MANY TIMES EACH", "CHANGES (1=SAME, .5=HALF)"],
    [("X", "MASS TIMES", ""), ("Y", "SPEED TIMES", ""), ("Z", "RADIUS TIMES", "")], ["XY²/Z→F"],
    ["F=MV²/R", "F TIMES=M*V²/R", "={X}*{Y}²/{Z}", "NEW F={F} TIMES THE OLD"], "R0", guard="Z=0")
S += solver("RB", "RATIO: GRAVITY FORCE", ["1=SAME, 2=DOUBLE, .5=HALF"],
    [("X", "MASS 1 TIMES", ""), ("Y", "MASS 2 TIMES", ""), ("Z", "DIST TIMES", "")], ["XY/Z²→F"],
    ["F=GM1M2/R²", "F TIMES={X}*{Y}/{Z}²", "NEW F={F} TIMES THE OLD"], "R0", guard="Z=0")
S += solver("RC", "RATIO: ORBIT SPEED + T", ["SAME PLANET, NEW RADIUS"], [("K", "RADIUS TIMES", "")], ["1/√(K)→V", "K^1.5→T"],
    ["V=√(GM/R): V TIMES 1/√(K)", "V TIMES {V}", "T=2πR/V: T TIMES K^1.5", "T TIMES {T}", "BIGGER ORBIT=SLOWER, LONGER"], "R0", guard="K≤0")
S += solver("RD", "RATIO: G ON A PLANET", ["COMPARED TO EARTH"], [("X", "MASS TIMES", ""), ("Y", "RADIUS TIMES", "")], ["X/Y²→A"],
    ["G=GM/R²", "G TIMES={X}/{Y}²={A}", "G THERE={9.8A} M/S²"], "R0", guard="Y=0")
# ------------------------------------------------------------------ hidden values
S += solver("H1", "RPM TO PERIOD", [], [("N", "RPM", "")], ["60/N→T"], ["T=60/RPM=60/{N}", "T={T} S", "F={N/60} HZ"], "H0", guard="N=0")
S += solver("H2", "KM/H TO M/S", [], [("V", "SPEED", "KM/H")], ["V/3.6→U"], ["DIVIDE BY 3.6", "{V}/3.6={U} M/S"], "H0")
S += solver("H3", "WEIGHT TO MASS", ["WEIGHT IS IN NEWTONS"], [("W", "WEIGHT", "N")], ["W/G→M"], ["M=W/G={W}/{G}", "M={M} KG"], "H0")
S += solver("H4", "KM TO M", [], [("D", "DISTANCE", "KM")], ["1000D→X"], ["TIMES 1000", "{D} KM={X} M"], "H0")
S += solver("H5", "DIAMETER TO RADIUS", [], [("D", "DIAMETER", "M")], ["D/2→R"], ["R=D/2={R} M"], "H0")
S += solver("H6", "HEIGHT TO ORBIT RADIUS", ["0 FOR EARTH"], [("R", "PLANET R", "M"), ("H", "HEIGHT", "M")],
    ["0→E", "If R=0", "Then", "6.37ᴇ6→R", "1→E", "End", "R+H→D"], [], "H0",
    cond("E=1", ["EARTH R=6.37ᴇ6 M"]) + assign(["ORBIT R=R PLANET+H", "R={R}+{H}={D} M"], True))

labs = {t: "O" + "123456789ABCDEF"[i] for i, (t, _) in enumerate(NOTES)}
titles = [t for t, _ in NOTES]
S += ["Lbl NM", 'Menu("NOTES",' + ",".join(f'"{t}",{labs[t]}' for t in titles[:5]) + ',"MORE",NN,"BACK",M',
      "Lbl NN", 'Menu("NOTES 2",' + ",".join(f'"{t}",{labs[t]}' for t in titles[5:]) + ',"BACK",NM']
for t, (a, b) in ranges.items():
    S += [f"Lbl {labs[t]}", f"{a}→A", f"{b}→B", "Goto S"]
S += slide_viewer("NM")
S += ERR_BLOCK
S += ["Lbl ZZ", "ClrHome", 'Disp "TYPE 9.8 OR 10"', 'Input "G=",G', "If G≤0", "9.8→G", "Goto M"]
add(S)
rets = [l[1:l.index('"', 1)] for l in L if l.endswith('→Str7') and l.startswith('"')]
q = L.index("Lbl ZZ")
L[q:q] = viewer(rets, "M")
add(["Lbl Q", "ClrHome", 'Disp "GOOD LUCK!"'])
if __name__ == "__main__":
    import sys
    build("P4CIRCLE", L, sys.argv[1] if len(sys.argv) > 1 else "../../downloads")
