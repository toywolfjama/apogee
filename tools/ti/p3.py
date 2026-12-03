"""P3ENERGY: Unit 3 (Energy & Momentum) guided solvers + notes for the TI-84 Plus CE. Replaces PHYSNOTE.
g defaults to 9.8 (SET G changes it). Every solver ends on the WORK + ANSWER screen."""
from tilib import *

NOTES = [
 ("ENERGY", [
  ["E=E'", "START ENERGY =", "END ENERGY", "KE=1/2MV²", "PE=MGH", "SPRING=1/2KX²", ""],
  ["NO MATH?", "SAME DROP=", " SAME SPEED", "(ANY PATH, ANY", " MASS)", "2X SPEED=", " 4X KE"],
  ["FRICTION", "HEAT=E START", "  -E END", "HEAT=F*D", "SLIDE TO STOP", "D=V²/(2*MU*G)", ""],
 ]),
 ("COASTERS", [
  ["COASTER STEPS", "1 POINT A=START", "2 E=E' TO EACH", " POINT", "V²=VA²+", " 2G(HA-H)", "3 CURVES: FORCE"],
  ["TRACK FORCE", "HILL TOP", " N=MG-MV²/R", "DIP BOTTOM", " N=MG+MV²/R", "LOOP TOP", " N=MV²/R-MG"],
  ["LOOPS", "MIN V AT TOP", " =SQRT(G*R)", "MIN START H", " =2.5R", "N<0 MEANS IT", "LEAVES TRACK"],
 ]),
 ("WORK+POWER", [
  ["WORK", "W=F*D*COS θ", "90 DEG=NO WORK", "NET WORK=", " CHANGE IN KE", "AREA UNDER F-D", ""],
  ["POWER", "P=W/T", "P=F*V", "1 HP=746 W", "LIFT P=MGH/T", "", ""],
 ]),
 ("MOMENTUM", [
  ["MOMENTUM", "P=MV", "RIGHT +, LEFT -", "P BEFORE=", " P AFTER", "ALWAYS KEPT IN", "CRASHES"],
  ["CRASH TYPES", "STICK=KE LOST", "BOUNCE=SOME", " KE LOST", "ELASTIC=KE KEPT", "EXPLODE=KE", " GAINED"],
  ["DROP INTO CART", "FALLS STRAIGHT", "DOWN=NO SIDE P", "V'=MV/(M+M2)", "CART SLOWS DOWN", "SAND LEAKS OUT=", " SAME SPEED"],
  ["JUMP OFF", "P BEFORE=", " (M+M2)V", "P AFTER=", " MV'+M2*VJUMP", "STEP OFF=", " CART SAME V"],
 ]),
 ("IMPULSE", [
  ["IMPULSE", "J=F*T=M*DV", "AREA UNDER F-T", "BOUNCE BACK=", " BIGGER DV", "LONGER TIME=", " SMALLER FORCE"],
 ]),
 ("MULTI-STEP", [
  ["MULTI STEP", "SPLIT AT 'THEN'", "SLIDE  E=E'", "CRASH  P=P'", "SWING  E=E'", "FLOOR FRICTION", " D=V²/(2MU*G)"],
  ["BALLISTIC", "1 CRASH P=P'", " V'=MV/(M+M2)", "2 SWING E=E'", " H=V'²/(2G)", "KE IS LOST IN", "THE CRASH"],
 ]),
 ("SCI NOTATION", [
  ["SCI NOTATION", "TYPE 6.67E-11:", "", "6.67 2ND ,", "(-) 11", "2ND , GIVES E", ""],
  ["NEGATIVES", "USE THE (-) KEY", "NOT THE MINUS", "LEFT OR DOWN", "IS NEGATIVE", "", ""],
 ]),
]
for t, sl in NOTES:
    for x in sl:
        for i, ln in enumerate(x): x[i] = ln.replace(":", "")

L = []
add = L.extend
add(["ClrHome", 'Disp "LOADING..."'])
code, ranges = slides(NOTES)
add(code)
add(["9.8→G", "Degree"] + FMT)
add(["Lbl M",
     'Menu("P3ENERGY UNIT 3","FIND WHAT?",FW,"ENERGY+COASTERS",E0,"WORK+POWER",W0,"MOMENTUM",P0,"MULTI-STEP",X0,"NOTES",NM,"MORE",MO',
     "Lbl MO", 'Menu("MORE","HIDDEN VALUES",H0,"SET G (9.8/10)",ZZ,"QUIT",Q,"BACK",M',
     "Lbl FW",
     'Menu("FIND WHAT?","SPEED",F1,"HEIGHT/DISTANCE",F2,"FORCE",F3,"ENERGY/WORK/HEAT",F4,"POWER",W0,"MOMENTUM/IMPULSE",P0,"BACK",M',
     "Lbl F1",
     'Menu("SPEED AFTER...","A DROP OR HILL",E1,"COASTER POINTS",EC,"A SPRING",S1,"A CRASH",P0,"A PUSH (F*T)",I2,"WORK DONE",W2,"MORE",F5',
     "Lbl F5",
     'Menu("SPEED MORE","PENDULUM",E5,"RAMP W FRICTION",E6,"DROP INTO CART",P3,"JUMP OFF A CART",P7,"BACK",F1',
     "Lbl F2",
     'Menu("HEIGHT/DISTANCE","HOW HIGH IT GOES",E2,"SLIDE TO A STOP",EB,"SPRING SQUISH",S3,"PENDULUM",E5,"SWING AFTER HIT",P5,"HEIGHT AT SPEED",E8,"BACK",FW',
     "Lbl F3",
     'Menu("FORCE","FRICTION/HEAT",EA,"AVERAGE FORCE",I3,"TRACK FORCE",EC,"SPRING F=KX",S4,"FORCE FROM WORK",W2,"BACK",FW',
     "Lbl F4",
     'Menu("ENERGY/WORK/HEAT","KE AND PE",E7,"WORK F*D*COS",W1,"HEAT LOST",EA,"SPRING ENERGY",S2,"KE LOST IN CRASH",P1,"WORK FROM GRAPH",W6,"BACK",FW',
     "Lbl E0",
     'Menu("ENERGY+COASTERS","DROP/HILL SPEED",E1,"HOW HIGH IT GOES",E2,"COASTER POINTS",EC,"HEAT/FRICTION",EA,"SPRINGS",S0,"MORE",E9,"BACK",M',
     "Lbl E9",
     'Menu("ENERGY MORE","SLIDE TO A STOP",EB,"PENDULUM",E5,"RAMP W FRICTION",E6,"KE AND PE",E7,"HEIGHT AT SPEED",E8,"BACK",E0',
     "Lbl S0",
     'Menu("SPRINGS","LAUNCH SPEED",S1,"SPRING ENERGY",S2,"SQUISH TO STOP",S3,"FIND K",S4,"SPRING TO HEIGHT",S5,"DROP ON SPRING",S6,"BACK",E0',
     "Lbl P0",
     'Menu("MOMENTUM","STICK TOGETHER",P1,"BOUNCE (1 KNOWN)",P2,"DROP INTO CART",P3,"PUSH APART",P4,"BULLET+BLOCK",P5,"IMPULSE",I0,"MORE",P9',
     "Lbl P9",
     'Menu("MOMENTUM MORE","ELASTIC (2 UNKN)",P6,"JUMP OFF A CART",P7,"3 OBJECTS STICK",PA,"BULLET THROUGH",PB,"HEIGHT TO BULLET",PC,"BACK",P0',
     "Lbl I0",
     'Menu("IMPULSE","MOMENTUM P=MV",I1,"SPEED AFTER F*T",I2,"FORCE FROM DV",I3,"F-T GRAPH",I4,"BOUNCE VS STOP",I5,"BACK",P0',
     "Lbl W0",
     'Menu("WORK+POWER","WORK F*D*COS",W1,"WORK=CHANGE KE",W2,"POWER=W/T",W3,"LIFTING POWER",W4,"POWER=F*V",W5,"F-D GRAPH",W6,"BACK",M',
     "Lbl X0",
     'Menu("MULTI-STEP","SLIDE THEN CRASH",X1,"CRASH THEN SLIDE",X2,"CRASH THEN SWING",P5,"SPRING THEN HIT",X3,"DROP AND BOUNCE",X4,"CRASH THEN HILL",X5,"BACK",M',
     "Lbl H0",
     'Menu("HIDDEN VALUES","WEIGHT TO MASS",H1,"KM/H TO M/S",H2,"SPEED FROM KE",H3,"SPEED FROM P",H4,"RAMP HEIGHT",H5,"GRAMS TO KG",H6,"BACK",MO'])

S = []
NEG = "LEFT/DOWN: USE (-) KEY"
# ------------------------------------------------------------------ energy
S += solver("E1", "SPEED AFTER A DROP/HILL", ["DROP=START H - END H", "START V=0 IF AT REST"],
    [("H", "DROP", "M"), ("U", "START V", "M/S")],
    ["U²+2GH→R", "0→E", "If R<0", "1→E", "If E=0", "√(R)→V"],
    ["E=E' (MASS CANCELS)", "1/2V²=1/2V0²+GH", "V²=V0²+2GH", "V²={U}²+2*{G}*{H}", "V²={R}"], "E0",
    cond("E=1", ["NEGATIVE: IT CAN'T CLIMB", "THAT HIGH"], ["V=√({R})", "V={V} M/S"]))
S += solver("E2", "HOW HIGH IT GOES", ["START H=0 IF AT THE", "GROUND"], [("V", "SPEED", "M/S"), ("H", "START H", "M")],
    ["V²/(2G)→D", "H+D→J"],
    ["1/2MV²=MGH (MASS CANCELS)", "RISE=V²/(2G)", "={V}²/(2*{G})={D} M", "TOP HEIGHT={H}+{D}", "={J} M"], "E0")
S += solver("E8", "HEIGHT AT A SPEED", ["NO FRICTION"], [("H", "START H", "M"), ("U", "START V", "M/S"), ("V", "V THERE", "M/S")],
    ["H+(U²-V²)/(2G)→J"],
    ["E=E'", "GH+1/2V0²=GJ+1/2V²", "J=H+(V0²-V²)/(2G)", "J={H}+({U}²-{V}²)/(2*{G})", "J={J} M"], "E9",
    cond("J<0", ["NEGATIVE: IT NEVER GOES", "THAT FAST"]))
S += solver("EA", "HEAT LOST TO FRICTION", ["DISTANCE 0 IF NOT GIVEN"],
    [("M", "MASS", "KG"), ("H", "START H", "M"), ("U", "START V", "M/S"), ("J", "END H", "M"), ("V", "END V", "M/S"), ("D", "DISTANCE", "M")],
    ["MGH+.5MU²→A", "MGJ+.5MV²→B", "A-B→W", "If D>0", "W/D→F"],
    ["E START=MGH+1/2MV²", "={MGH}+{.5MU²}={A} J", "E END={MGJ}+{.5MV²}={B} J", "HEAT=E START-E END", "HEAT={W} J"], "E0",
    cond("D>0", ["HEAT=F*D SO F=HEAT/D", "F={W}/{D}={F} N"]) + cond("W<0", ["NEGATIVE: ENERGY WAS ADDED", "(A PUSH OR MOTOR)"]))
S += solver("EB", "SLIDE TO A STOP", ["FLAT FLOOR WITH FRICTION"], [("V", "START V", "M/S"), ("K", "MU", "")],
    ["KG→A", "V²/(2A)→D", "V/A→T"],
    ["FRICTION WORK=KE", "MU*M*G*D=1/2MV²", "D=V²/(2*MU*G)", "D={V}²/(2*{K}*{G})", "D={D} M", "A=MU*G={A} M/S²", "TIME=V/A={T} S"], "E9", guard="K≤0")
S += solver("E5", "PENDULUM", ["ANGLE FROM STRAIGHT DOWN", "MASS 0 TO SKIP TENSION"],
    [("L", "LENGTH", "M"), ("θ", "ANGLE", "DEG"), ("M", "MASS", "KG")],
    ["L(1-cos(θ))→H", "√(2GH)→V", "MG+MV²/L→T"],
    ["HEIGHT DROP H=L(1-COS θ)", "H={L}*(1-COS {θ})={H} M", "E=E' AT THE BOTTOM", "V=√(2GH)=√(2*{G}*{H})", "V={V} M/S"], "E9",
    cond("M>0", ["TENSION AT BOTTOM", "T=MG+MV²/L", "T={MG}+{MV²/L}", "T={T} N"]), guard="L≤0")
S += solver("E6", "RAMP WITH FRICTION", ["SLIDING DOWN THE RAMP"],
    [("θ", "ANGLE", "DEG"), ("D", "RAMP LENGTH", "M"), ("K", "MU", ""), ("U", "START V", "M/S")],
    ["Dsin(θ)→H", "U²+2GD(sin(θ)-Kcos(θ))→R", "0→E", "If R<0", "1→E", "If E=0", "√(R)→V"],
    ["HEIGHT=D SIN θ={H} M", "FRICTION=MU*MG COS θ", "E=E'+HEAT (MASS CANCELS)", "V²=V0²+2GD(SIN θ-MU COS θ)",
     "V²={U}²+2*{G}*{D}*({sin(θ)}-{K}*{cos(θ)})", "V²={R}"], "E9",
    cond("E=1", ["NEGATIVE: IT STOPS BEFORE", "THE BOTTOM"], ["V={V} M/S"]), guard="θ≤0 or θ≥90")
S += solver("E7", "KE AND PE", [], [("M", "MASS", "KG"), ("V", "SPEED", "M/S"), ("H", "HEIGHT", "M")], [],
    ["KE=1/2MV²=1/2*{M}*{V}²", "KE={.5MV²} J", "PE=MGH={M}*{G}*{H}", "PE={MGH} J", "TOTAL={.5MV²+MGH} J"], "E9")
# springs
S += solver("S1", "SPRING LAUNCH SPEED", ["NO FRICTION"], [("K", "SPRING K", "N/M"), ("X", "SQUISH", "M"), ("M", "MASS", "KG")],
    ["X√(K/M)→V"], ["1/2KX²=1/2MV²", "V=X√(K/M)", "V={X}*√({K}/{M})", "V={V} M/S", "SPRING ENERGY={.5KX²} J"], "S0", guard="M≤0 or K≤0")
S += solver("S2", "SPRING ENERGY", [], [("K", "SPRING K", "N/M"), ("X", "STRETCH", "M")], [],
    ["US=1/2KX²=1/2*{K}*{X}²", "US={.5KX²} J", "FORCE AT X=KX={KX} N"], "S0")
S += solver("S3", "SQUISH TO STOP IT", [], [("M", "MASS", "KG"), ("V", "SPEED", "M/S"), ("K", "SPRING K", "N/M")],
    ["V√(M/K)→X"], ["1/2MV²=1/2KX²", "X=V√(M/K)", "X={V}*√({M}/{K})", "X={X} M", "MAX FORCE=KX={KX} N"], "S0", guard="K≤0")
S += solver("S4", "FIND SPRING K", ["HANGING MASS? F=MG"], [("F", "FORCE", "N"), ("X", "STRETCH", "M")],
    ["F/X→K"], ["F=KX SO K=F/X", "K={F}/{X}", "K={K} N/M"], "S0", guard="X=0")
S += solver("S5", "SPRING SHOOTS IT UP", ["HEIGHT ABOVE THE START"], [("K", "SPRING K", "N/M"), ("X", "SQUISH", "M"), ("M", "MASS", "KG")],
    ["KX²/(2MG)→H"], ["1/2KX²=MGH", "H=KX²/(2MG)", "H={K}*{X}²/(2*{M}*{G})", "H={H} M"], "S0", guard="M≤0")
S += solver("S6", "DROP ONTO A SPRING", ["H=DROP TO THE SPRING TOP"], [("M", "MASS", "KG"), ("H", "DROP", "M"), ("K", "SPRING K", "N/M")],
    ["(MG+√(M²G²+2KMGH))/K→X"],
    ["MG(H+X)=1/2KX²", "1/2KX²-MGX-MGH=0", "X=(MG+√((MG)²+2K*MGH))/K", "X=({MG}+√({MG}²+2*{K}*{MGH}))/{K}", "X={X} M", "MAX FORCE=KX={KX} N"], "S0", guard="M≤0 or K≤0 or H<0")
# coaster points: every point adds to one work screen
S += ["Lbl EC", "ClrHome",
      'Disp "COASTER POINTS","NO FRICTION. POINT A IS","THE START. THEN TYPE EACH","POINT AND WHAT THE TRACK","DOES THERE. MASS 0 IF","IT ISN\'T GIVEN"',
      'Input "MASS (KG) ",M', 'Input "START H (M) ",H', 'Input "START V (M/S) ",U', "U²+2GH→S", "1→P",
      '"BCDEFGHIJKLMNOPQRSTUVWXYZ"→Str8']
S += assign(["GIVEN", "POINT A H={H} M V={U} M/S", "EVERY POINT E=E'", "V²=VA²+2G(HA-H)"]) + \
     cond("M>0", ["TOTAL E=MGH+1/2MV²", "={MGH}+{.5MU²}={MGH+.5MU²} J"]) + ["Str0→Str1"]   # Str1 keeps every point; the viewer adds a title to Str0
S += ["Lbl ED", "ClrHome", 'Disp "POINT "+sub(Str8,P,1)', 'Input "HEIGHT (M) ",J', "S-2GJ→R",
      'Menu("THE TRACK HERE","FLAT/JUST SPEED",EF,"TOP OF A HILL",EG,"BOTTOM OF A DIP",EH,"TOP OF A LOOP",EI,"BOTTOM OF LOOP",EJ',
      "Lbl EF", "0→Z", "Goto EK", "Lbl EG", "1→Z", "Goto EK", "Lbl EH", "2→Z", "Goto EK", "Lbl EI", "3→Z", "Goto EK", "Lbl EJ", "4→Z",
      "Lbl EK", "If Z>0", "Then", "ClrHome", 'Disp "POINT "+sub(Str8,P,1),"CURVE RADIUS (M)"', "If M=0", 'Input "MASS (KG) ",M',
      'Input "RADIUS (M) ",Q', "End",
      "If R≥0", "Then", "√(R)→V", "If Z>0", "MV²/Q→K", "If Z=1", "MG-K→N", "If Z=2 or Z=4", "MG+K→N", "If Z=3", "K-MG→N", "End",
      'Str1+"!POINT "+sub(Str8,P,1)+" H="+toString(Y₀(J))+" M"→Str0']
S += cond("R<0", ["V²={R}, NEGATIVE: IT CAN'T", "GET THIS HIGH. IT ROLLS BACK"])
S += cond("R≥0", ["V²={U}²+2*{G}*({H}-{J})", "V²={R}", "V={V} M/S"])
S += cond("R≥0 and Z=0 and M>0", ["KE={.5MV²} J PE={MGJ} J"])
S += cond("R≥0 and Z=1", ["HILL TOP MG-N=MV²/R", "N={MG}-{M}*{V}²/{Q}", "N={N} N"])
S += cond("R≥0 and Z=2", ["DIP BOTTOM N-MG=MV²/R", "N={MG}+{M}*{V}²/{Q}", "N={N} N"])
S += cond("R≥0 and Z=3", ["LOOP TOP N+MG=MV²/R", "N={M}*{V}²/{Q}-{MG}", "N={N} N", "MIN SPEED HERE=√(GR)", "={√(GQ)} M/S"])
S += cond("R≥0 and Z=4", ["LOOP BOTTOM N-MG=MV²/R", "N={MG}+{M}*{V}²/{Q}", "N={N} N"])
S += cond("R≥0 and Z≥1 and N<0", ["N<0 SO IT LEAVES THE TRACK"])
S += cond("R≥0 and Z≥1 and N≥0", ["FEELS LIKE {N/(MG)} G'S"])
S += ["Str0→Str1"] + show("EM") + ["Lbl EM", 'Menu("COASTER","NEXT POINT",EN,"START OVER",EC,"DONE",E0', "Lbl EN", "P+1→P", "Goto ED"]
# ------------------------------------------------------------------ work + power
S += solver("W1", "WORK BY A FORCE", ["ANGLE BETWEEN FORCE AND", "MOTION (0 IF SAME WAY)"], [("F", "FORCE", "N"), ("D", "DISTANCE", "M"), ("θ", "ANGLE", "DEG")],
    ["FDcos(θ)→W"], ["W=F*D*COS θ", "W={F}*{D}*COS {θ}", "W={W} J"], "W0",
    cond("abs(W)<1ᴇ⁻9", ["90 DEGREES: NO WORK"]) + cond("W<-1ᴇ⁻9", ["NEGATIVE: THE FORCE IS", "AGAINST THE MOTION"]))
S += solver("W2", "WORK = CHANGE IN KE", ["DISTANCE 0 IF NOT GIVEN"], [("M", "MASS", "KG"), ("U", "START V", "M/S"), ("V", "END V", "M/S"), ("D", "DISTANCE", "M")],
    [".5M(V²-U²)→W", "If D>0", "W/D→F"],
    ["NET WORK=CHANGE IN KE", "W=1/2MV²-1/2MV0²", "W=1/2*{M}*({V}²-{U}²)", "W={W} J"], "W0",
    cond("D>0", ["AVERAGE NET FORCE=W/D", "F={W}/{D}={F} N"]), guard="M≤0")
S += solver("W3", "POWER = WORK/TIME", [], [("W", "WORK", "J"), ("T", "TIME", "S")], ["W/T→P"],
    ["P=W/T={W}/{T}", "P={P} W", "={P/1000} KW", "={P/746} HP"], "W0", guard="T≤0")
S += solver("W4", "POWER TO LIFT", ["CLIMBING STAIRS, LIFTING"], [("M", "MASS", "KG"), ("H", "HEIGHT", "M"), ("T", "TIME", "S")],
    ["MGH→W", "W/T→P"], ["WORK=MGH={M}*{G}*{H}", "W={W} J", "P=W/T={W}/{T}", "P={P} W", "={P/746} HP"], "W0", guard="T≤0")
S += solver("W5", "POWER = FORCE*SPEED", ["CONSTANT SPEED: F=FRICTION"], [("F", "FORCE", "N"), ("V", "SPEED", "M/S")], ["F*V→P"],
    ["P=F*V={F}*{V}", "P={P} W", "={P/746} HP"], "W0")
S += ["Lbl W6", 'Menu("F-D GRAPH SHAPE","RECTANGLE",WA,"TRIANGLE",WB,"TRAPEZOID",WC,"BACK",W0']
S += solver("WA", "F-D GRAPH: RECTANGLE", ["WORK=AREA UNDER F-D"], [("F", "FORCE", "N"), ("D", "DISTANCE", "M")], ["FD→W"],
    ["AREA=F*D={F}*{D}", "W={W} J"], "W6")
S += solver("WB", "F-D GRAPH: TRIANGLE", ["WORK=AREA UNDER F-D"], [("F", "PEAK FORCE", "N"), ("D", "DISTANCE", "M")], [".5FD→W"],
    ["AREA=1/2*F*D=1/2*{F}*{D}", "W={W} J"], "W6")
S += solver("WC", "F-D GRAPH: TRAPEZOID", ["WORK=AREA UNDER F-D"], [("A", "START F", "N"), ("B", "END F", "N"), ("D", "DISTANCE", "M")],
    [".5(A+B)D→W"], ["AREA=1/2(F1+F2)*D", "=1/2({A}+{B})*{D}", "W={W} J"], "W6")
# ------------------------------------------------------------------ momentum
mom = [("A", "MASS 1", "KG"), ("U", "V1", "M/S"), ("B", "MASS 2", "KG"), ("V", "V2", "M/S")]
S += solver("P1", "STICK TOGETHER", [NEG, "V=0 IF AT REST"], mom,
    ["(AU+BV)/(A+B)→W", ".5AU²+.5BV²→K", ".5(A+B)W²→L"],
    ["P BEFORE=M1V1+M2V2", "={A}*{U}+{B}*{V}={AU+BV}", "P AFTER=(M1+M2)V'", "V'={AU+BV}/{A+B}", "V'={W} M/S",
     "KE BEFORE={K} J", "KE AFTER={L} J", "KE LOST={K-L} J", "(HEAT AND SOUND)"], "P0",
    cond("W<0", ["NEGATIVE: MOVES LEFT/BACK"]), guard="A≤0 or B≤0")
S += solver("P2", "BOUNCE OFF (1 KNOWN)", [NEG, "TYPE V1 AFTER THE CRASH"], mom + [("X", "V1 AFTER", "M/S")],
    ["(AU+BV-AX)/B→Y", ".5AU²+.5BV²→K", ".5AX²+.5BY²→L"],
    ["P BEFORE=P AFTER", "M1V1+M2V2=M1V1'+M2V2'", "{AU+BV}={A}*{X}+{B}V2'", "V2'=({AU+BV}-{AX})/{B}", "V2'={Y} M/S",
     "KE BEFORE={K} J", "KE AFTER={L} J"], "P0",
    cond("abs(K-L)<1ᴇ⁻6", ["KE THE SAME: ELASTIC"]) + cond("L<K-1ᴇ⁻6", ["KE LOST={K-L} J: INELASTIC"]) +
    cond("L>K+1ᴇ⁻6", ["KE WENT UP? CHECK YOUR", "SIGNS (OR IT'S AN EXPLOSION)"]), guard="A≤0 or B≤0")
S += solver("P3", "DROP INTO A MOVING CART", ["SOMETHING FALLS STRAIGHT", "DOWN INTO THE CART"],
    [("A", "CART MASS", "KG"), ("U", "CART V", "M/S"), ("B", "DROPPED", "KG")],
    ["AU/(A+B)→W", ".5AU²→K", ".5(A+B)W²→L"],
    ["IT FALLS STRAIGHT DOWN, SO", "IT BRINGS NO SIDEWAYS P", "P BEFORE=M CART*V={AU}", "P AFTER=(M CART+M DROP)V'",
     "V'={AU}/{A+B}", "V'={W} M/S (SLOWER)", "KE BEFORE={K} J", "KE AFTER={L} J", "KE LOST={K-L} J",
     "THROWN IN SIDEWAYS? USE", "STICK TOGETHER", "SAND LEAKING OUT? THE", "SPEED STAYS THE SAME"], "P0", guard="A≤0 or B≤0")
S += solver("P4", "PUSH APART/RECOIL/BLAST", ["V BEFORE=0 IF AT REST", NEG],
    [("A", "MASS 1", "KG"), ("B", "MASS 2", "KG"), ("V", "V BEFORE", "M/S"), ("X", "V1 AFTER", "M/S")],
    ["((A+B)V-AX)/B→Y", ".5(A+B)V²→K", ".5AX²+.5BY²→L"],
    ["P BEFORE=(M1+M2)V", "={A+B}*{V}={(A+B)V}", "P AFTER=M1V1'+M2V2'", "V2'=({(A+B)V}-{A}*{X})/{B}", "V2'={Y} M/S",
     "KE BEFORE={K} J", "KE AFTER={L} J", "KE MADE={L-K} J (FROM THE", "SPRING, PUSH OR BLAST)"], "P0",
    cond("Y<0", ["NEGATIVE: IT GOES LEFT/BACK"]), guard="A≤0 or B≤0")
S += solver("P5", "BULLET+BLOCK (BALLISTIC)", ["STRING L 0 IF NONE"],
    [("A", "BULLET", "KG"), ("U", "BULLET V", "M/S"), ("B", "BLOCK", "KG"), ("L", "STRING L", "M")],
    ["AU/(A+B)→W", "W²/(2G)→H", "0→E", "If L>0 and H≤L", "Then", "cos⁻¹(1-H/L)→θ", "1→E", "End"],
    ["STEP 1 CRASH: P=P'", "M1V=(M1+M2)V'", "V'={AU}/{A+B}", "V'={W} M/S", "STEP 2 SWING: E=E'", "1/2V'²=GH",
     "H=V'²/(2G)={W}²/(2*{G})", "H={H} M", "KE LOST IN THE CRASH", "={.5AU²}-{.5(A+B)W²}={.5AU²-.5(A+B)W²} J"], "P0",
    cond("E=1", ["SWING ANGLE=COS⁻¹(1-H/L)", "={θ}°"]), guard="A≤0 or B≤0")
S += solver("PC", "HEIGHT TO BULLET SPEED", ["BACKWARDS BALLISTIC"], [("A", "BULLET", "KG"), ("B", "BLOCK", "KG"), ("H", "RISE", "M")],
    ["√(2GH)→W", "(A+B)W/A→U"],
    ["STEP 1 SWING (BACKWARDS)", "V'=√(2GH)=√(2*{G}*{H})", "V'={W} M/S", "STEP 2 CRASH: P=P'", "M1V=(M1+M2)V'",
     "V=({A+B})*{W}/{A}", "BULLET V={U} M/S"], "P9", guard="A≤0 or B≤0")
S += solver("PB", "BULLET GOES THROUGH", ["BLOCK STARTS AT REST"],
    [("A", "BULLET", "KG"), ("U", "V IN", "M/S"), ("X", "V OUT", "M/S"), ("B", "BLOCK", "KG")],
    ["A(U-X)/B→Y", ".5AU²→K", ".5AX²+.5BY²→L"],
    ["P BEFORE=P AFTER", "M1V=M1V OUT+M2V BLOCK", "V BLOCK={A}*({U}-{X})/{B}", "V BLOCK={Y} M/S", "KE LOST={K-L} J"], "P9", guard="A≤0 or B≤0")
S += solver("P6", "ELASTIC (BOTH UNKNOWN)", [NEG, "KE IS KEPT"], mom,
    ["((A-B)U+2BV)/(A+B)→X", "((B-A)V+2AU)/(A+B)→Y"],
    ["P AND KE BOTH KEPT", "V1'=((M1-M2)V1+2M2V2)/(M1+M2)", "V1'={X} M/S", "V2'=((M2-M1)V2+2M1V1)/(M1+M2)", "V2'={Y} M/S",
     "CHECK P={AU+BV}={AX+BY}", "CHECK KE={.5AU²+.5BV²}", "={.5AX²+.5BY²} J"], "P9", guard="A≤0 or B≤0")
S += solver("P7", "JUMP OFF A MOVING CART", ["JUMP V IS FROM THE GROUND", NEG],
    [("A", "CART", "KG"), ("B", "PERSON", "KG"), ("V", "V BEFORE", "M/S"), ("X", "JUMP V", "M/S")],
    ["((A+B)V-BX)/A→Y"],
    ["P BEFORE=(M CART+M)V", "={A+B}*{V}={(A+B)V}", "P AFTER=M CART*V'+M*V JUMP", "V'=({(A+B)V}-{B}*{X})/{A}", "V'={Y} M/S",
     "JUST STEPS OFF (JUMP V=V)?", "THEN THE CART KEEPS V"], "P9", guard="A≤0 or B≤0")
S += solver("PA", "3 OBJECTS STICK", [NEG],
    [("A", "M1", "KG"), ("U", "V1", "M/S"), ("B", "M2", "KG"), ("V", "V2", "M/S"), ("C", "M3", "KG"), ("W", "V3", "M/S")],
    ["(AU+BV+CW)/(A+B+C)→D"],
    ["P BEFORE=M1V1+M2V2+M3V3", "={AU}+{BV}+{CW}={AU+BV+CW}", "V'=P/(M1+M2+M3)", "V'={AU+BV+CW}/{A+B+C}", "V'={D} M/S"], "P9", guard="A≤0 or B≤0 or C≤0")
# impulse
S += solver("I1", "MOMENTUM P=MV", [], [("M", "MASS", "KG"), ("V", "SPEED", "M/S")], ["MV→P"],
    ["P=MV={M}*{V}", "P={P} KG*M/S"], "I0")
S += solver("I2", "SPEED AFTER A PUSH (F*T)", ["START V=0 IF AT REST"], [("M", "MASS", "KG"), ("U", "START V", "M/S"), ("F", "FORCE", "N"), ("T", "TIME", "S")],
    ["FT→J", "U+J/M→V"],
    ["IMPULSE J=F*T={F}*{T}", "J={J} N*S", "J=M*DV SO DV=J/M={J/M}", "V=V0+DV={U}+{J/M}", "V={V} M/S"], "I0", guard="M≤0")
S += solver("I3", "FORCE FROM CHANGE IN V", ["BOUNCES BACK? V AFTER (-)"],
    [("M", "MASS", "KG"), ("U", "V BEFORE", "M/S"), ("V", "V AFTER", "M/S"), ("T", "TIME", "S")],
    ["M(V-U)→J", "J/T→F"],
    ["IMPULSE=CHANGE IN P", "J=M(V-V0)={M}*({V}-{U})", "J={J} N*S", "F=J/T={J}/{T}", "F={F} N"], "I0",
    cond("F<0", ["NEGATIVE: THE FORCE POINTS", "BACKWARD (LEFT)"]), guard="T≤0")
S += ["Lbl I4", 'Menu("F-T GRAPH SHAPE","RECTANGLE",IA,"TRIANGLE",IB,"TRAPEZOID",IC,"BACK",I0']
ft = lambda lab, title, ins, area, work: solver(lab, title, ["IMPULSE=AREA UNDER F-T", "MASS 0 TO SKIP SPEED"], ins + [("M", "MASS", "KG")],
    [area + "→J", "If M>0", "J/M→V"], work + ["J={J} N*S"], "I4", cond("M>0", ["CHANGE IN V=J/M={V} M/S"]))
S += ft("IA", "F-T GRAPH: RECTANGLE", [("F", "FORCE", "N"), ("T", "TIME", "S")], "FT", ["AREA=F*T={F}*{T}"])
S += ft("IB", "F-T GRAPH: TRIANGLE", [("F", "PEAK FORCE", "N"), ("T", "TIME", "S")], ".5FT", ["AREA=1/2*F*T=1/2*{F}*{T}"])
S += ft("IC", "F-T GRAPH: TRAPEZOID", [("A", "START F", "N"), ("B", "END F", "N"), ("T", "TIME", "S")], ".5(A+B)T", ["AREA=1/2(F1+F2)T", "=1/2({A}+{B})*{T}"])
S += solver("I5", "BOUNCE VS STOP", ["SAME BALL, SAME SPEED"], [("M", "MASS", "KG"), ("V", "SPEED", "M/S")], [],
    ["STOPS: DV=V", "J={M}*{V}={MV} N*S", "BOUNCES BACK SAME SPEED:", "DV=2V", "J=2*{M}*{V}={2MV} N*S", "BOUNCING TAKES TWICE THE", "IMPULSE (AND FORCE)"], "I0")
# ------------------------------------------------------------------ multi-step
S += solver("X1", "SLIDE DOWN, THEN CRASH", ["NO FRICTION. MASS 2 IS AT", "REST AND THEY STICK"], [("A", "MASS 1", "KG"), ("H", "SLIDE DROP", "M"), ("B", "MASS 2", "KG")],
    ["√(2GH)→U", "AU/(A+B)→W", "W²/(2G)→J"],
    ["STEP 1 SLIDE: E=E'", "V=√(2GH)=√(2*{G}*{H})", "V={U} M/S", "STEP 2 CRASH: P=P'", "V'={A}*{U}/{A+B}", "V'={W} M/S",
     "IF THEY RIDE UP A RAMP:", "H=V'²/(2G)={J} M"], "X0", guard="A≤0 or B≤0 or H<0")
S += solver("X2", "CRASH, THEN SLIDE TO STOP", ["THEY STICK, THEN SLIDE", "ON A ROUGH FLOOR"], mom + [("K", "MU", "")],
    ["(AU+BV)/(A+B)→W", "W²/(2KG)→D"],
    ["STEP 1 CRASH: P=P'", "V'=({A}*{U}+{B}*{V})/{A+B}", "V'={W} M/S", "STEP 2 SLIDE: FRICTION", "D=V'²/(2*MU*G)", "D={W}²/(2*{K}*{G})", "D={D} M"], "X0", guard="A≤0 or B≤0 or K≤0")
S += solver("X3", "SPRING LAUNCH, THEN HIT", ["MASS 2 IS AT REST,", "THEY STICK"], [("K", "SPRING K", "N/M"), ("X", "SQUISH", "M"), ("A", "MASS 1", "KG"), ("B", "MASS 2", "KG")],
    ["X√(K/A)→U", "AU/(A+B)→W"],
    ["STEP 1 SPRING: 1/2KX²=1/2MV²", "V=X√(K/M)={X}*√({K}/{A})", "V={U} M/S", "STEP 2 CRASH: P=P'", "V'={A}*{U}/{A+B}", "V'={W} M/S"], "X0", guard="A≤0 or B≤0 or K≤0")
S += solver("X4", "DROP AND BOUNCE", ["CONTACT TIME 0 TO SKIP"], [("M", "MASS", "KG"), ("H", "DROP", "M"), ("J", "BOUNCE UP", "M"), ("T", "CONTACT T", "S")],
    ["√(2GH)→U", "√(2GJ)→V", "M(U+V)→D", "If T>0", "D/T→F"],
    ["HITS AT V=√(2GH)={U} M/S", "LEAVES AT V=√(2GJ)={V} M/S", "IMPULSE=M(V UP+V DOWN)", "J={M}*({U}+{V})", "J={D} N*S",
     "ENERGY LOST=MG(H1-H2)", "={MG(H-J)} J"], "X0",
    cond("T>0", ["AVERAGE FORCE=J/T", "F={D}/{T}={F} N"]), guard="M≤0 or H<0 or J<0")
S += solver("X5", "CRASH, THEN UP A HILL", ["THEY STICK, NO FRICTION"], mom,
    ["(AU+BV)/(A+B)→W", "W²/(2G)→H"],
    ["STEP 1 CRASH: P=P'", "V'=({A}*{U}+{B}*{V})/{A+B}", "V'={W} M/S", "STEP 2 CLIMB: E=E'", "H=V'²/(2G)={W}²/(2*{G})", "H={H} M"], "X0", guard="A≤0 or B≤0")
# ------------------------------------------------------------------ hidden values
S += solver("H1", "WEIGHT TO MASS", ["WEIGHT IS IN NEWTONS"], [("W", "WEIGHT", "N")], ["W/G→M"], ["W=MG", "M=W/G={W}/{G}", "M={M} KG"], "H0")
S += solver("H2", "KM/H TO M/S", [], [("V", "SPEED", "KM/H")], ["V/3.6→U"], ["DIVIDE BY 3.6", "{V}/3.6={U} M/S"], "H0")
S += solver("H3", "SPEED FROM KE", [], [("K", "KE", "J"), ("M", "MASS", "KG")], ["√(2K/M)→V"], ["KE=1/2MV²", "V=√(2KE/M)=√(2*{K}/{M})", "V={V} M/S"], "H0", guard="M≤0")
S += solver("H4", "SPEED FROM MOMENTUM", [], [("P", "MOMENTUM", ""), ("M", "MASS", "KG")], ["P/M→V"], ["P=MV", "V=P/M={P}/{M}", "V={V} M/S"], "H0", guard="M≤0")
S += solver("H5", "RAMP HEIGHT", ["LENGTH ALONG THE RAMP"], [("D", "RAMP LENGTH", "M"), ("θ", "ANGLE", "DEG")], ["Dsin(θ)→H"],
    ["H=D SIN θ={D}*SIN {θ}", "H={H} M"], "H0")
S += solver("H6", "GRAMS TO KG", [], [("W", "MASS", "G")], ["W/1000→M"], ["DIVIDE BY 1000", "M={M} KG"], "H0")

# notes menus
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
    build("P3ENERGY", L, sys.argv[1] if len(sys.argv) > 1 else "../../downloads")
