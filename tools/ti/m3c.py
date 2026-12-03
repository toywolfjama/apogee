"""Math 3C programs for the TI-84 Plus CE.
M3CTRIG  = Unit 4 (solving triangles): Law of Sines, Law of Cosines, SSA cases, right triangles, area.
M3CFINAL = cumulative review: the triangle solver plus quadratics, radicals, absolute value, circles,
           arcs/sectors/polygons/shaded areas and 3D solids, all with a WORK + ANSWER screen.
Temp variables: N,K,Z = simplify a radical (√N = K√Z); O,θ,Q = fraction strings. Str2-Str4 = answer strings."""
from tilib import *

# ---------------------------------------------------------------- helpers that emit TI code
def addw(*parts):
    """append one work line built from TI string expressions"""
    return ['Str0+"!"+' + "+".join(parts) + "→Str0"]

def rad(n="N"):
    """√N = K√Z with Z square-free (N > 0). Works for whole numbers; otherwise K=1, Z=N."""
    return [f"iPart(√({n})+1ᴇ⁻6)→K", "If K<1", "1→K",
            f"While K>1 and fPart({n}/K²)≠0", "K-1→K", "End", f"{n}/K²→Z"]

def frac(n, d, out):
    """out = n/d as a reduced fraction string like -3/4 (decimal if not whole numbers). d ≠ 0."""
    return [f"{n}→O", f"{d}→θ", "If θ<0", "Then", "-O→O", "-θ→θ", "End",
            "If fPart(O)=0 and fPart(θ)=0", "Then",
            "gcd(abs(O),θ)→Q", "O/Q→O", "θ/Q→θ",
            f"toString(abs(O))→{out}", "If θ≠1", f'{out}+"/"+toString(θ)→{out}',
            "Else", f"toString(round(abs(O/θ),4))→{out}", "End",
            "If O<0", f'"-"+{out}→{out}']

def fracpi(n, d, out):
    """out = (n/d)π written like 4π, 697π/90 or -3π/4"""
    return frac(n, d, out) + [f'inStr({out},"/")→J', "If J=0", f'{out}+"π"→{out}',
            "If J>0", f'sub({out},1,J-1)+"π"+sub({out},J,length({out})-J+1)→{out}']

def poly(a, b, c, out):
    """aX²+bX+c written nicely (no 1s, no +-)"""
    L = [f'" "→{out}']
    for v, x in ((a, "X²"), (b, "X")):
        L += [f"If {v}=1", f'{out}+"+{x}"→{out}', f"If {v}=-1", f'{out}+"-{x}"→{out}',
              f"If {v}>0 and {v}≠1", f'{out}+"+"+toString({v})+"{x}"→{out}',
              f"If {v}<0 and {v}≠-1", f'{out}+"-"+toString(abs({v}))+"{x}"→{out}']
    L += [f"If {c}>0", f'{out}+"+"+toString({c})→{out}', f"If {c}<0", f'{out}+"-"+toString(abs({c}))→{out}',
          f"If length({out})=1", f'" 0"→{out}', f"sub({out},2,length({out})-1)→{out}",
          f'If sub({out},1,1)="+"', f"sub({out},2,length({out})-1)→{out}"]
    return L

def shift(h, var, out):
    """(X-h) written nicely: X, (X-3) or (X+3)"""
    return [f'"{var}"→{out}', f"If {h}>0", f'"({var}-"+toString(round({h},4))+")"→{out}',
            f"If {h}<0", f'"({var}+"+toString(round(abs({h}),4))+")"→{out}']

def binx(p, q, out):
    """(pX+q) written nicely"""
    return [f"If {p}=1", f'"(X"→{out}', f"If {p}=-1", f'"(-X"→{out}', f"If abs({p})≠1", f'"("+toString({p})+"X"→{out}',
            f"If {q}>0", f'{out}+"+"+toString({q})→{out}', f"If {q}<0", f'{out}+"-"+toString(abs({q}))→{out}', f'{out}+")"→{out}']

def coef(a, out):
    """leading coefficient: '' for 1, '-' for -1"""
    return [f'"Y="+toString(round({a},4))→{out}', f"If {a}<0", f'"Y=-"+toString(round(abs({a}),4))→{out}',
            f"If {a}=1", f'"Y="→{out}', f"If {a}=-1", f'"Y=-"→{out}']

def plusk(k, out):
    """'+3', '-3' or '' for the constant on the end"""
    return [f'" "→{out}', f"If {k}>0", f'"+"+toString(round({k},4))→{out}', f"If {k}<0", f'"-"+toString(round(abs({k}),4))→{out}']

def circle_eq(h, k, r2):
    """work line: (X-h)²+(Y-k)²=r²"""
    return shift(h, "X", "Str3") + shift(k, "Y", "Str4") + addw('Str3+"²+"+Str4+"²="+toString(round(' + r2 + ',4))')

def exact_r(r2):
    """if r² is a whole number, add the simplified radical form of r"""
    return [f"If {r2}>0 and fPart({r2})=0", "Then", f"{r2}→N"] + rad() + cond("Z≠1 and K≠1", ["EXACT R={K}√({Z})"]) + \
           cond("Z≠1 and K=1", ["EXACT R=√({Z})"]) + ["End"]

def err_guard(flag_expr, lines, ret, lab):
    """if flag_expr is false skip to lab; otherwise show an explanation and go back to ret (no Goto inside blocks)"""
    return [f"If not({flag_expr})", f"Goto {lab}"] + assign(lines, True) + show(ret) + [f"Lbl {lab}"]

# ---------------------------------------------------------------- notes (16 chars x 7 lines, capitals)
TRI_NOTES = [
 ("WHICH LAW?", [
  ["WHICH LAW?", "RIGHT TRIANGLE", "  SOH CAH TOA", "KNOW AN ANGLE", "AND ITS OPPOSITE", "SIDE", "  LAW OF SINES"],
  ["WHICH LAW? 2", "SAS (ANGLE IN", "THE MIDDLE)", "  LAW OF COSINES", "SSS (3 SIDES)", "  LAW OF COSINES", ""],
  ["WHICH LAW? 3", "AAS OR ASA", "  3RD ANGLE=", "  180-THE OTHERS", "  THEN SINES", "SSA- SINES, BUT", "CHECK 0/1/2 TRIS"],
 ]),
 ("LAW OF SINES", [
  ["LAW OF SINES", "SIDE A/SIN(A)=", "SIDE B/SIN(B)=", "SIDE C/SIN(C)", "", "SIDE A IS ACROSS", "FROM ANGLE A"],
  ["USING IT", "FIND THE PAIR", "YOU KNOW BOTH OF", "RATIO=SIDE/SIN", "OTHER SIDE=", " RATIO*SIN(ANG)", ""],
  ["FIND AN ANGLE", "SIN(B)=", " B*SIN(A)/A", "B=SIN-1(THAT)", "2ND SIN FOR", "SIN-1", ""],
 ]),
 ("LAW OF COSINES", [
  ["LAW OF COSINES", "C²=A²+B²", " -2AB*COS(C)", "", "ANGLE C IS", "BETWEEN A AND B", ""],
  ["FIND AN ANGLE", "COS(C)=", "(A²+B²-C²)/(2AB)", "C=COS-1(THAT)", "", "DO THE BIGGEST", "ANGLE FIRST"],
  ["WHY IT WORKS", "IT IS PYTHAGORAS", "WITH A FIX", "C=90 GIVES", "COS(90)=0", "SO C²=A²+B²", ""],
 ]),
 ("SSA CASES", [
  ["SSA (AMBIGUOUS)", "KNOW ANGLE A,", "SIDE A ACROSS", "FROM IT, SIDE B", "HEIGHT H=", " B*SIN(A)", ""],
  ["A IS ACUTE", "A<H  0 TRIANGLES", "A=H  1 (RIGHT)", "H<A<B 2 TRIS", "A=B OR MORE", "  1 TRIANGLE", ""],
  ["2 TRIANGLES", "B1=SIN-1(...)", "B2=180-B1", "CHECK A+B2<180", "THEN FINISH", "EACH ONE", ""],
  ["A IS OBTUSE", "A>B  1 TRIANGLE", "A<B OR A=B", "  0 TRIANGLES", "", "", ""],
 ]),
 ("AREA", [
  ["TRIANGLE AREA", "1/2*A*B*SIN(C)", "C IS BETWEEN", "SIDES A AND B", "", "BASE+HEIGHT", " 1/2*B*H"],
  ["HERONS FORMULA", "S=(A+B+C)/2", "AREA=SQRT(", " S(S-A)(S-B)", " (S-C))", "", ""],
 ]),
 ("RIGHT TRIANGLE", [
  ["SOH CAH TOA", "SIN=OPP/HYP", "COS=ADJ/HYP", "TAN=OPP/ADJ", "ANGLE- USE", "SIN-1 COS-1", "OR TAN-1"],
  ["PYTHAGORAS", "A²+B²=C²", "C=HYPOTENUSE", "(ACROSS FROM 90)", "OTHER ANGLE=", " 90-FIRST ONE", ""],
 ]),
 ("MISTAKES", [
  ["CHECK FIRST", "DEGREE MODE!", "MODE, DEGREE", "SIN(30)=.5", "", "THIS PROGRAM", "SETS IT FOR YOU"],
  ["MISTAKES", "SSA- FORGETTING", "THE 2ND TRIANGLE", "SINES FOR AN", "OBTUSE ANGLE", "(USE COSINES)", ""],
  ["MISTAKES 2", "ROUNDING EARLY", "KEEP DECIMALS", "TO THE END", "ANGLES ADD", "TO 180", ""],
 ]),
]

FINAL_NOTES = [
 ("QUADRATICS", [
  ["SOLVE", "GET =0 FIRST", "1 FACTOR", "2 SQUARE ROOTS", "3 FORMULA", "4 GRAPH- 2ND", "TRACE ZERO"],
  ["FORMULA", "X=(-B+-SQRT(D))", "  /(2A)", "D=B²-4AC", "D>0 2 REAL", "D=0 1 REAL", "D<0 2 COMPLEX"],
  ["VERTEX FORM", "Y=A(X-H)²+K", "VERTEX (H,K)", "FLIP H'S SIGN", "A>0 OPENS UP", "A<0 DOWN", "X=-B/(2A)"],
  ["COMPLEX", "I=SQRT(-1)", "I²=-1", "SQRT(-25)=5I", "ANSWER A+BI", "A=-B/(2A)", ""],
 ]),
 ("RADICALS+ABS", [
  ["RADICALS", "PULL OUT", "SQUARE FACTORS", "SQRT(72)=", "  6SQRT(2)", "ADD ONLY LIKE", "RADICALS"],
  ["RATIONALIZE", "6/SQRT(3)", "*SQRT(3)/SQRT(3)", "=6SQRT(3)/3", "=2SQRT(3)", "", ""],
  ["ABS VALUE", "1 ISOLATE ABS", "2 SPLIT IN TWO", "  =+N AND =-N", "3 CHECK ANSWERS", "ABS=NEGATIVE?", "  NO SOLUTION"],
 ]),
 ("CIRCLES", [
  ["CIRCLE", "A=PI*R²", "C=2*PI*R", "(X-H)²+(Y-K)²", "  =R²", "CENTER (H,K)", "FLIP THE SIGNS"],
  ["ANGLES", "CENTRAL=ARC", "INSCRIBED=", "  1/2 ARC", "SEMICIRCLE=90", "INSCRIBED QUAD", "OPPOSITES=180"],
  ["TANGENTS", "TANGENT IS 90", "TO THE RADIUS", "2 TANGENTS FROM", "1 POINT ARE =", "SLOPE=NEGATIVE", "RECIPROCAL"],
  ["COMPLETE SQ", "GROUP X'S, Y'S", "(HALF THE X", " NUMBER)²", "ADD TO BOTH", "SIDES, SAME", "FOR Y"],
 ]),
 ("SECTORS+POLY", [
  ["ARC + SECTOR", "ARC=", " (θ/360)2PI*R", "SECTOR=", " (θ/360)PI*R²", "BIG SLICE?", "USE 360-θ"],
  ["SPECIAL RIGHT", "45-45-90", "  X, X, XSQRT(2)", "30-60-90", "  X, XSQRT(3),2X", "SHORT LEG IS", "ACROSS FROM 30"],
  ["POLYGONS", "CENTRAL=360/N", "APOTHEM FROM", "A RIGHT TRI", "AREA=1/2*A*P", "INTERIOR=", "(N-2)180/N"],
  ["SHADED", "WHOLE SHAPE", "MINUS THE PART", "CUT OUT", "KEEP PI UNTIL", "THE END", ""],
 ]),
 ("3D SOLIDS", [
  ["VOLUME", "PRISM/CYL=BH", "PYRAMID/CONE", "  =1/3 BH", "SPHERE", "  4/3 PI R CUBED", ""],
  ["SURFACE AREA", "CYL 2PIR²+2PIRH", "CONE PIR²+PIRL", "SPHERE 4PIR²", "L=SLANT", "L²=H²+R²", ""],
  ["FRUSTUM", "BIG CONE MINUS", "SMALL CONE", "", "SCALE K", "LENGTH*K AREA*K²", "VOLUME*K CUBED"],
 ]),
]

# ---------------------------------------------------------------- Unit 4: triangles
def triangles(back):
    S = ["Lbl T0",
         'Menu("WHAT DO I KNOW?","LAW OF SINES",LS,"LAW OF COSINES",LK,"3 SIDES (SSS)",T1,"2 SIDES+ANGLE IN",T2,"2 ANGLES+A SIDE",T3,"2 SIDE+ANGLE OUT",T4,"MORE",TM',
         "Lbl TM", f'Menu("MORE","RIGHT TRIANGLE",T5,"AREA",T9,"2 PATHS APART",TK,"WHICH LAW? NOTES",TW,"BACK",T0,"MAIN MENU",{back}',
         "Lbl LS", 'Menu("LAW OF SINES","FIND A SIDE",L1,"FIND AN ANGLE",L2,"BACK",T0',
         "Lbl LK", 'Menu("LAW OF COSINES","FIND A SIDE",L3,"FIND AN ANGLE",L4,"BACK",T0']
    # Law of Sines / Law of Cosines on their own, for "use the Law of ___ to find x"
    S += solver("L1", "LAW OF SINES: FIND A SIDE", ["a IS ACROSS FROM ANGLE A", "FINDS b, ACROSS FROM B"],
        [("A", "ANGLE A", "DEG"), ("U", "SIDE a", ""), ("B", "ANGLE B", "DEG")], ["Usin(B)/sin(A)→V"],
        ["a/SIN A=b/SIN B", "b=a*SIN B/SIN A", "b={U}*SIN {B}/SIN {A}", "b={U}*{sin(B)}/{sin(A)}", "b={V}",
         "3RD ANGLE C=180-A-B={180-A-B}°"], "LS", guard="A≤0 or B≤0 or A+B≥180 or U≤0")
    S += solver("L2", "LAW OF SINES: FIND ANGLE", ["a IS ACROSS FROM ANGLE A", "FINDS B, ACROSS FROM b"],
        [("A", "ANGLE A", "DEG"), ("U", "SIDE a", ""), ("V", "SIDE b", "")],
        ["Vsin(A)/U→S", "0→E", "If S>1", "1→E", "If E=0", "Then", "sin⁻¹(S)→B", "180-B→D", "End"],
        ["SIN B/b=SIN A/a", "SIN B=b*SIN A/a", "SIN B={V}*SIN {A}/{U}", "SIN B={S}"], "LS",
        cond("E=1", ["SIN B>1, SO NO TRIANGLE", "FITS THESE NUMBERS"], ["B=SIN⁻¹({S})={B}°"]) +
        cond("E=0 and A+D<180 and abs(D-B)>1ᴇ⁻9", ["B COULD ALSO BE OBTUSE:", "B'=180-B={D}°", "(CHECK THE PICTURE, OR USE", "2 SIDE+ANGLE OUT)"]) +
        cond("E=0 and not(A+D<180 and abs(D-B)>1ᴇ⁻9)", ["ONLY ONE ANSWER WORKS HERE"]),
        guard="A≤0 or A≥180 or U≤0 or V≤0")
    S += solver("L3", "LAW OF COSINES: FIND SIDE", ["C IS THE ANGLE BETWEEN", "a AND b. FINDS c"],
        [("U", "SIDE a", ""), ("V", "SIDE b", ""), ("C", "ANGLE C", "DEG")], ["√(U²+V²-2UVcos(C))→W"],
        ["c²=a²+b²-2ab COS C", "c²={U}²+{V}²-2*{U}*{V}*COS {C}", "c²={U²}+{V²}-{2UVcos(C)}", "c²={W²}", "c=√({W²})={W}"], "LK",
        guard="U≤0 or V≤0 or C≤0 or C≥180")
    S += solver("L4", "LAW OF COSINES: FIND ANGLE", ["FINDS ANGLE C, THE ONE", "ACROSS FROM SIDE c"],
        [("U", "SIDE a", ""), ("V", "SIDE b", ""), ("W", "SIDE c", "")],
        ["0→E", "If U+V≤W or U+W≤V or V+W≤U", "1→E", "(U²+V²-W²)/(2UV)→S", "If E=0", "cos⁻¹(S)→C"],
        ["COS C=(a²+b²-c²)/(2ab)", "=({U}²+{V}²-{W}²)/(2*{U}*{V})", "=({U²}+{V²}-{W²})/{2UV}", "COS C={S}"], "LK",
        cond("E=1", ["NOT A TRIANGLE: 2 SIDES", "MUST ADD TO MORE THAN 3RD"], ["C=COS⁻¹({S})={C}°"]) +
        cond("E=0 and S<0", ["COS C<0, SO C IS OBTUSE"]),
        guard="U≤0 or V≤0 or W≤0")
    # SSS
    S += solver("T1", "3 SIDES (SSS)", ["LAW OF COSINES TWICE"], [("U", "SIDE a", ""), ("V", "SIDE b", ""), ("W", "SIDE c", "")],
        ["0→E", "If U+V≤W or U+W≤V or V+W≤U or min({U,V,W})≤0", "1→E", "If E=0", "Then",
         "cos⁻¹((U²+V²-W²)/(2UV))→C", "cos⁻¹((V²+W²-U²)/(2VW))→A", "180-A-C→B", ".5UVsin(C)→R", "End"], [], "T0",
        cond("E=1", ["NOT A TRIANGLE", "ANY 2 SIDES MUST ADD UP", "TO MORE THAN THE 3RD"],
             ["LAW OF COSINES FOR C", "COS C=(a²+b²-c²)/(2ab)", "=({U}²+{V}²-{W}²)/(2*{U}*{V})", "={(U²+V²-W²)/(2UV)}",
              "C=COS⁻¹({(U²+V²-W²)/(2UV)})", "C={C}°", "SAME WAY FOR A", "COS A=(b²+c²-a²)/(2bc)", "={(V²+W²-U²)/(2VW)}",
              "A={A}°", "B=180-A-C={B}°", "AREA=1/2 ab SIN C", "AREA={R}"]))
    # SAS
    S += solver("T2", "2 SIDES + ANGLE (SAS)", ["C IS THE ANGLE BETWEEN", "SIDES a AND b"], [("U", "SIDE a", ""), ("V", "SIDE b", ""), ("C", "ANGLE C", "DEG")],
        ["0→E", "If C≤0 or C≥180 or U≤0 or V≤0", "1→E", "If E=0", "Then",
         "√(U²+V²-2UVcos(C))→W", "cos⁻¹((V²+W²-U²)/(2VW))→A", "180-A-C→B", ".5UVsin(C)→R", "End"], [], "T0",
        cond("E=1", ["ANGLE MUST BE 0 TO 180", "AND SIDES MORE THAN 0"],
             ["LAW OF COSINES", "c²=a²+b²-2ab COS C", "c²={U}²+{V}²-2*{U}*{V}*COS {C}", "c²={W²}", "c=√({W²})={W}",
              "NOW ANGLE A (COSINES AGAIN,", "SAFE EVEN IF IT'S OBTUSE)", "COS A=(b²+c²-a²)/(2bc)", "={(V²+W²-U²)/(2VW)}",
              "A={A}°", "B=180-A-C={B}°", "AREA=1/2 ab SIN C={R}"]))
    # ASA / AAS
    S += ["Lbl T3", "ClrHome", 'Disp "2 ANGLES + A SIDE","(ASA OR AAS)"', 'Input "ANGLE A (DEG) ",A', 'Input "ANGLE B (DEG) ",B', "180-A-B→C"]
    S += assign(["GIVEN", "A={A}° B={B}°"])
    S += err_guard("C≤0 or A≤0 or B≤0", ["A+B={A+B}°", "ANGLES ADD TO 180, SO", "A+B MUST BE UNDER 180"], "T0", "TN")
    S += ['Menu("WHICH SIDE?","SIDE a (OPP A)",TD,"SIDE b (OPP B)",TE,"SIDE c (OPP C)",TF',
          "Lbl TD", 'Input "SIDE a ",U', "U/sin(A)→F", "1→E", "Goto TG",
          "Lbl TE", 'Input "SIDE b ",V', "V/sin(B)→F", "2→E", "Goto TG",
          "Lbl TF", 'Input "SIDE c ",W', "W/sin(C)→F", "3→E",
          "Lbl TG", "Fsin(A)→U", "Fsin(B)→V", "Fsin(C)→W", ".5UVsin(C)→R"]
    S += cond("E=1", ["a={U} (ACROSS FROM A)"]) + cond("E=2", ["b={V} (ACROSS FROM B)"]) + cond("E=3", ["c={W} (ACROSS FROM C)"])
    S += assign(["C=180-A-B={C}°", "LAW OF SINES", "a/SIN A=b/SIN B=c/SIN C", "RATIO=GIVEN SIDE/SIN(ITS", "ANGLE)={F}",
                 "a={F}*SIN {A}={U}", "b={F}*SIN {B}={V}", "c={F}*SIN {C}={W}", "AREA=1/2 ab SIN C={R}"], True) + show("T0")
    # SSA
    S += solver("T4", "SSA (AMBIGUOUS CASE)", ["a IS ACROSS FROM ANGLE A", "b IS THE OTHER SIDE"],
        [("A", "ANGLE A", "DEG"), ("U", "SIDE a", ""), ("V", "SIDE b", "")],
        ["Vsin(A)/U→S", "Vsin(A)→H", "0→N", "If A>0 and A<180 and U>0 and V>0", "Then",
         "If A<90 and U<V and S<1", "2→N", "If A<90 and U<V and abs(S-1)<1ᴇ⁻9", "1→N",
         "If A<90 and U≥V", "1→N", "If A≥90 and U>V", "1→N", "End",
         "If N≥1", "Then", "sin⁻¹(min(S,1))→B", "180-A-B→C", "Usin(C)/sin(A)→W", ".5UVsin(C)→R", "End",
         "If N=2", "Then", "180-B→D", "180-A-D→E", "Usin(E)/sin(A)→F", ".5UVsin(E)→G", "End"],
        ["LAW OF SINES", "SIN B/b=SIN A/a", "SIN B={V}*SIN {A}/{U}", "SIN B={S}", "HEIGHT h=b SIN A={H}"], "T0",
        cond("N=0 and A<90", ["NO TRIANGLE", "SIN B CAN'T BE OVER 1:", "a={U} IS SHORTER THAN", "THE HEIGHT h={H}"]) +
        cond("N=0 and A≥90", ["NO TRIANGLE", "A IS 90 OR MORE, SO a", "MUST BE THE LONGEST SIDE"]) +
        cond("N=1", ["ONE TRIANGLE", "B=SIN⁻¹({S})={B}°", "C=180-A-B={C}°", "c=a SIN C/SIN A", "c={U}*SIN {C}/SIN {A}",
                     "c={W}", "AREA=1/2 ab SIN C={R}"]) +
        cond("N=2", ["TWO TRIANGLES (h<a<b)", "TRIANGLE 1 (B ACUTE)", "B=SIN⁻¹({S})={B}°", "C=180-A-B={C}°", "c={W}",
                     "AREA={R}", "TRIANGLE 2 (B OBTUSE)", "B'=180-{B}={D}°", "C'=180-A-B'={E}°", "c'={F}", "AREA'={G}"]), guard="A≤0 or A≥180 or U≤0 or V≤0")
    # right triangles
    S += ["Lbl T5", 'Menu("RIGHT TRIANGLE","2 LEGS",T6,"LEG+HYPOTENUSE",T7,"HYP+ANGLE",T8,"LEG+ANGLE",TH,"BACK",TM']
    S += solver("T6", "RIGHT TRIANGLE: 2 LEGS", ["ANGLE A IS ACROSS FROM a"], [("U", "LEG a", ""), ("V", "LEG b", "")],
        ["√(U²+V²)→W", "tan⁻¹(U/V)→A", "90-A→B", ".5UV→R"],
        ["PYTHAGORAS c²=a²+b²", "c=√({U}²+{V}²)={W}", "TAN A=OPP/ADJ=a/b", "TAN A={U}/{V}={U/V}", "A=TAN⁻¹({U/V})={A}°",
         "B=90-A={B}°", "AREA=1/2 ab={R}"], "T5", guard="U≤0 or V≤0")
    S += solver("T7", "LEG + HYPOTENUSE", ["ANGLE A IS ACROSS FROM a"], [("U", "LEG a", ""), ("W", "HYPOTENUSE", "")],
        ["0→E", "If U≥W or U≤0", "1→E", "If E=0", "Then", "√(W²-U²)→V", "sin⁻¹(U/W)→A", "90-A→B", "End"], [], "T5",
        cond("E=1", ["THE HYPOTENUSE MUST BE", "THE LONGEST SIDE"],
             ["b=√(c²-a²)=√({W}²-{U}²)", "b={V}", "SIN A=OPP/HYP={U}/{W}", "A=SIN⁻¹({U/W})={A}°", "B=90-A={B}°"]))
    S += solver("T8", "HYPOTENUSE + ANGLE", ["A IS ONE OF THE ACUTE", "ANGLES"], [("W", "HYPOTENUSE", ""), ("A", "ANGLE A", "DEG")],
        ["Wsin(A)→U", "Wcos(A)→V", "90-A→B"],
        ["SIN A=OPP/HYP SO", "a=c SIN A={W}*SIN {A}={U}", "COS A=ADJ/HYP SO", "b=c COS A={W}*COS {A}={V}", "B=90-A={B}°"], "T5", guard="W≤0 or A≤0 or A≥90")
    S += ["Lbl TH", "ClrHome", 'Disp "LEG + ANGLE"', 'Input "ANGLE A (DEG) ",A',
          '"T5"→Str7', "If A≤0 or A≥90", "Goto ER",
          'Menu("THE LEG YOU KNOW","ACROSS FROM A",TI,"NEXT TO A",TJ,"BACK",T5',
          "Lbl TI", 'Input "LEG a ",U', "U/sin(A)→W", "U/tan(A)→V", "90-A→B"]
    S += assign(["GIVEN", "A={A}°", "a={U} (ACROSS FROM A)", "SIN A=a/c SO c=a/SIN A", "c={U}/SIN {A}={W}",
                 "TAN A=a/b SO b=a/TAN A", "b={U}/TAN {A}={V}", "B=90-A={B}°"]) + show("T5")
    S += ["Lbl TJ", 'Input "LEG b ",V', "V/cos(A)→W", "Vtan(A)→U", "90-A→B"]
    S += assign(["GIVEN", "A={A}°", "b={V} (NEXT TO A)", "COS A=b/c SO c=b/COS A", "c={V}/COS {A}={W}",
                 "TAN A=a/b SO a=b TAN A", "a={V}*TAN {A}={U}", "B=90-A={B}°"]) + show("T5")
    # area
    S += ["Lbl T9", 'Menu("TRIANGLE AREA","2 SIDES+ANGLE",TA,"3 SIDES (HERON)",TB,"BASE+HEIGHT",TC,"BACK",TM']
    S += solver("TA", "AREA: 2 SIDES + ANGLE", ["C IS THE ANGLE BETWEEN", "SIDES a AND b"], [("U", "SIDE a", ""), ("V", "SIDE b", ""), ("C", "ANGLE C", "DEG")],
        [".5UVsin(C)→R"], ["AREA=1/2 ab SIN C", "=1/2*{U}*{V}*SIN {C}", "={R}"], "T9", guard="U≤0 or V≤0 or C≤0 or C≥180")
    S += solver("TB", "AREA: 3 SIDES (HERON)", [], [("U", "SIDE a", ""), ("V", "SIDE b", ""), ("W", "SIDE c", "")],
        ["0→E", "If U+V≤W or U+W≤V or V+W≤U or min({U,V,W})≤0", "1→E", "(U+V+W)/2→S", "If E=0", "√(S(S-U)(S-V)(S-W))→R"], [], "T9",
        cond("E=1", ["NOT A TRIANGLE"],
             ["s=(a+b+c)/2={S}", "AREA=√(s(s-a)(s-b)(s-c))", "=√({S}*{S-U}*{S-V}*{S-W})", "={R}"]))
    S += solver("TC", "AREA: BASE + HEIGHT", ["HEIGHT IS STRAIGHT UP", "FROM THE BASE"], [("U", "BASE", ""), ("H", "HEIGHT", "")],
        [".5UH→R"], ["AREA=1/2*BASE*HEIGHT", "=1/2*{U}*{H}={R}"], "T9", guard="U≤0 or H≤0")
    S += solver("TK", "2 PATHS: HOW FAR APART", ["LENGTH=SPEED*TIME", "ANGLE BETWEEN THE PATHS"],
        [("U", "PATH 1", ""), ("V", "PATH 2", ""), ("C", "ANGLE", "DEG")],
        ["√(U²+V²-2UVcos(C))→W"],
        ["IT'S SAS: LAW OF COSINES", "d²=a²+b²-2ab COS C", "d²={U}²+{V}²-2*{U}*{V}*COS {C}", "d²={W²}", "d={W}"], "TM", guard="U<0 or V<0")
    return S

# ---------------------------------------------------------------- Unit 1: quadratics, radicals, absolute value
def quadratics():
    S = ["Lbl Q0",
         'Menu("QUADRATICS (U1)","SOLVE AX²+BX+C=0",Q1,"BOTH SIDES FORM",Q2,"FACTOR (AC)",Q4,"VERTEX+GRAPH",Q3,"VERTEX FORM",Q8,"RADICALS+ABS",QR,"BACK",M',
         "Lbl QR",
         'Menu("RADICALS+ABS","SIMPLIFY √(N)",R1,"ADD RADICALS",R2,"MULTIPLY RADICAL",R3,"RATIONALIZE",R4,"ABS(AX+B)+C=D",Q5,"ABS(AX+B)=CX+D",Q7,"BACK",Q0']
    S += ["Lbl Q1", "ClrHome", 'Disp "SOLVE AX²+BX+C=0","GET IT EQUAL TO 0 FIRST"', 'Input "A ",A', 'Input "B ",B', 'Input "C ",C']
    S += poly("A", "B", "C", "Str2") + ['"GIVEN!"+Str2+"=0"→Str0', "Goto QS"]
    S += ["Lbl Q2", "ClrHome", 'Disp "BOTH SIDES","AX²+BX+C=DX²+EX+F","TYPE 0 FOR A MISSING TERM"',
          'Input "LEFT X² ",A', 'Input "LEFT X ",B', 'Input "LEFT NUMBER ",C', 'Input "RIGHT X² ",D', 'Input "RIGHT X ",E', 'Input "RIGHT NUMBER ",F']
    S += poly("A", "B", "C", "Str3") + poly("D", "E", "F", "Str4") + ['"GIVEN!"+Str3+"="+Str4→Str0', "A-D→A", "B-E→B", "C-F→C"] + \
         poly("A", "B", "C", "Str3") + addw('"MOVE EVERYTHING LEFT"') + addw("Str3", '"=0"')
    S += ["Lbl QS"]
    S += err_guard("A=0", ["A=0 SO IT'S NOT QUADRATIC", "IT'S LINEAR"], "Q0", "QT")
    S += ["B²-4AC→D", "-B/(2A)→H", "If D≥0", "Then", "(-B+√(D))/(2A)→X", "(-B-√(D))/(2A)→Y", "Else", "√(-D)/(2abs(A))→Y", "End",
          "0→E", "If fPart(A)=0 and fPart(B)=0 and fPart(C)=0 and D≠0", "1→E",
          "If E=1", "Then", "abs(D)→N"] + rad() + \
         ["-B→P", "2A→M", "If M<0", "Then", "-P→P", "-M→M", "End", "gcd(gcd(abs(P),K),M)→G", "P/G→P", "K/G→K", "M/G→M",
          '"+/-"→Str2', "If P>0", 'toString(P)+Str2→Str2', "If P<0", '"-"+toString(abs(P))+Str2→Str2',
          "If K≠1 or (Z=1 and D>0)", "Str2+toString(K)→Str2", "If D<0", 'Str2+"i"→Str2',
          "If Z≠1", 'Str2+"√("+toString(Z)+")"→Str2', "If M≠1", '"("+Str2+")/"+toString(M)→Str2', "End"]
    S += assign(["DISCRIMINANT D=B²-4AC", "D=({B})²-4({A})({C})", "D={D}"], True)
    S += cond("D>0", ["D>0 SO 2 REAL SOLUTIONS", "X=(-B+/-√(D))/(2A)", "X=({-B}+/-√({D}))/{2A}", "X={X}", "OR X={Y}"])
    S += cond("D=0", ["D=0 SO 1 REAL SOLUTION", "X=-B/(2A)={H}"])
    S += cond("D<0", ["D<0 SO 2 COMPLEX SOLUTIONS", "√({D})=i√({-D})", "X=-B/(2A)+/-i√(-D)/(2A)", "REAL PART={H}",
                      "IMAGINARY PART={Y}", "X={H}+/-{Y}i"])
    S += ["If E=1", "Then"] + addw('"EXACT X="', "Str2") + ["End",
          "If E=1 and D>0 and Z=1", "Then"] + frac("P+K", "M", "Str3") + frac("P-K", "M", "Str4") + \
         addw('"AS FRACTIONS X="', "Str3", '" OR "', "Str4") + ["End"]
    S += assign(["VERTEX ({H},{AH²+BH+C})"], True) + show("Q0")
    # factor
    S += ["Lbl Q4", "ClrHome", 'Disp "FACTOR AX²+BX+C","WHOLE NUMBERS ONLY"', 'Input "A ",A', 'Input "B ",B', 'Input "C ",C']
    S += poly("A", "B", "C", "Str3") + ['"GIVEN!"+Str3→Str0']
    S += err_guard("A=0 or fPart(A)≠0 or fPart(B)≠0 or fPart(C)≠0", ["USE WHOLE NUMBERS AND A≠0", "(OR USE SOLVE AX²+BX+C=0)"], "Q0", "QF")
    S += ["gcd(gcd(abs(A),abs(B)),abs(C))→G", "If A<0", "-G→G", "A/G→D", "B/G→F", "C/G→H", "DH→P", "0→E", "0→I",
          "If H≠0", "Then", "For(J,1,abs(P))", "If fPart(P/J)=0", "Then",
          "If E=0 and J+P/J=F", "Then", "J→I", "1→E", "End",
          "If E=0 and ⁻J-P/J=F", "Then", "-J→I", "1→E", "End",
          "End", "End", "End",
          "If H=0", "Then", "2→E", "End"]
    # build the factors
    S += ['""→Str2', "If G=-1", '"-"→Str2', "If G>1", "toString(G)→Str2", "If G<-1", '"-"+toString(abs(G))→Str2',
          "If E=1", "Then", "P/I→Y", "gcd(D,abs(I))→M", "gcd(abs(Y),abs(H))→N", "If Y<0", "-N→N",
          "If D/M≠Y/N or I/M≠H/N", "Then", "I→X", "Y→I", "X→Y", "gcd(D,abs(I))→M", "gcd(abs(Y),abs(H))→N", "If Y<0", "-N→N", "End"] + \
         binx("M", "N", "Str3") + binx("D/M", "I/M", "Str4") + ["Str2+Str3+Str4→Str2", "End",
          "If E=2", "Then"] + binx("D", "F", "Str4") + ['Str2+"X"+Str4→Str2', "End"]
    S += ["If abs(G)≠1", "Then"] + assign(["PULL OUT THE GCF {G}"], True) + poly("D", "F", "H", "Str3") + addw('"LEFT WITH "', "Str3") + ["End"]
    S += cond("E=1", ["AC METHOD", "A*C={D}*{H}={P}", "FIND 2 NUMBERS THAT", "MULTIPLY TO {P} AND", "ADD TO {F}", "THEY ARE {I} AND {Y}",
                      "SPLIT {F}X INTO {I}X+{Y}X", "GROUP THE PAIRS AND", "FACTOR EACH ONE"])
    S += cond("E=2", ["NO NUMBER TERM", "SO PULL OUT AN X"])
    S += cond("E=0", ["NO WHOLE NUMBERS WORK,", "SO IT DOESN'T FACTOR", "USE SOLVE AX²+BX+C=0"])
    S += ["If E≥1", "Then"] + addw('"FACTORED "', "Str2") + ["End",
          "If E=1", "Then"] + frac("-N", "M", "Str3") + frac("-I", "D", "Str4") + \
         addw('"SET EACH =0 X="', "Str3", '" OR "', "Str4") + ["End",
          "If E=2", "Then"] + frac("-F", "D", "Str4") + addw('"SET EACH =0 X=0 OR "', "Str4") + ["End"] + show("Q0")
    # vertex and graph
    S += solver("Q3", "VERTEX + GRAPH INFO", ["Y=AX²+BX+C"], [("A", "A", ""), ("B", "B", ""), ("C", "C", "")],
        ["0→E", "If A=0", "1→E", "If E=0", "Then", "-B/(2A)→H", "AH²+BH+C→V", "B²-4AC→D", "If D≥0", "Then",
         "(-B+√(D))/(2A)→X", "(-B-√(D))/(2A)→Y", "End", "End"], [], "Q0",
        cond("E=1", ["A=0 SO IT'S A LINE"],
             ["VERTEX X=-B/(2A)={H}", "Y=A({H})²+B({H})+C={V}", "VERTEX ({H},{V})", "AXIS OF SYMMETRY X={H}"]) +
        cond("E=0 and A>0", ["OPENS UP, MINIMUM={V}", "RANGE Y≥{V}"]) +
        cond("E=0 and A<0", ["OPENS DOWN, MAXIMUM={V}", "RANGE Y≤{V}"]) +
        cond("E=0", ["DOMAIN ALL REAL NUMBERS", "Y-INTERCEPT (0,{C})"]) +
        cond("E=0 and D≥0", ["X-INTERCEPTS {X} AND {Y}"]) +
        cond("E=0 and D<0", ["NO X-INTERCEPTS", "(THE ROOTS ARE COMPLEX)"]) +
        ["If E=0", "Then"] + coef("A", "Str2") + shift("H", "X", "Str3") + plusk("V", "Str4") + addw('"VERTEX FORM "', "Str2", "Str3", '"²"', "Str4") + ["End"])
    S += solver("Q8", "VERTEX FORM FROM 2 POINTS", ["THE VERTEX + ONE MORE", "POINT ON THE PARABOLA"],
        [("H", "VERTEX X", ""), ("V", "VERTEX Y", ""), ("X", "POINT X", ""), ("Y", "POINT Y", "")],
        ["0→E", "If X=H", "1→E", "If E=0", "(Y-V)/(X-H)²→A"], [], "Q0",
        cond("E=1", ["THE POINT CAN'T HAVE THE", "SAME X AS THE VERTEX"],
             ["Y=A(X-H)²+K", "{Y}=A({X}-{H})²+{V}", "{Y-V}=A*{(X-H)²}", "A={A}"]) +
        ["If E=0", "Then"] + coef("A", "Str2") + shift("H", "X", "Str3") + plusk("V", "Str4") + addw('"ANSWER "', "Str2", "Str3", '"²"', "Str4") + ["End"])
    # absolute value
    S += solver("Q5", "M*ABS(AX+B)+C=D", ["M=1 IF NOTHING IN FRONT"],
        [("M", "M", ""), ("A", "A", ""), ("B", "B", ""), ("C", "C", ""), ("D", "D", "")],
        ["0→E", "If M=0 or A=0", "1→E", "If E=0", "(D-C)/M→F"], [], "QR",
        cond("E=1", ["M AND A CAN'T BE 0"],
             ["ISOLATE THE ABS VALUE", "ABS({A}X+{B})=({D}-{C})/{M}", "ABS({A}X+{B})={F}"]) +
        cond("E=0 and F<0", ["AN ABSOLUTE VALUE CAN'T", "BE NEGATIVE", "NO SOLUTION"]) +
        cond("E=0 and F=0", ["ONLY ONE CASE", "{A}X+{B}=0 SO X={-B/A}"]) +
        cond("E=0 and F>0", ["SPLIT INTO TWO", "{A}X+{B}={F}", "X={(F-B)/A}", "{A}X+{B}=-{F}", "X={(-F-B)/A}",
                             "CHECK: BOTH WORK BECAUSE", "THE OTHER SIDE IS A NUMBER"]))
    S += solver("Q7", "ABS(AX+B)=CX+D", ["X ON BOTH SIDES: CHECK", "FOR EXTRANEOUS ANSWERS"],
        [("A", "A", ""), ("B", "B", ""), ("C", "C", ""), ("D", "D", "")],
        ["0→E", "0→F", "If A≠C", "Then", "(D-B)/(A-C)→X", "1→E", "If CX+D<0", "2→E", "End",
         "If A≠-C", "Then", "(-D-B)/(A+C)→Y", "1→F", "If CY+D<0", "2→F", "End"],
        ["CASE 1 {A}X+{B}={C}X+{D}"], "QR",
        cond("E=0", ["NO SOLUTION IN CASE 1"]) + cond("E≥1", ["X={X}", "CHECK: CX+D={CX+D}"]) +
        cond("E=1", ["CHECKS OUT, KEEP IT"]) + cond("E=2", ["NEGATIVE, SO EXTRANEOUS"]) +
        assign(["CASE 2 {A}X+{B}=-({C}X+{D})"], True) +
        cond("F=0", ["NO SOLUTION IN CASE 2"]) + cond("F≥1", ["X={Y}", "CHECK: CX+D={CY+D}"]) +
        cond("F=1", ["CHECKS OUT, KEEP IT"]) + cond("F=2", ["NEGATIVE, SO EXTRANEOUS"]))
    # radicals
    S += solver("R1", "SIMPLIFY √(N)", ["PULL OUT THE BIGGEST", "PERFECT SQUARE"], [("N", "N", "")],
        ["N→M", "abs(N)→N"] + rad(), ["√({M})"], "QR",
        cond("M<0", ["NEGATIVE INSIDE: √(-1)=i"]) +
        cond("fPart(N)≠0", ["NOT A WHOLE NUMBER", "DECIMAL {√(N)}"],
             ["BIGGEST PERFECT SQUARE", "FACTOR={K²}", "√({N})=√({K²})*√({Z})"]) +
        cond("fPart(N)=0 and Z=1", ["PERFECT SQUARE={K}"]) +
        cond("fPart(N)=0 and Z≠1 and K=1", ["NO SQUARE FACTORS, SO", "√({Z}) IS SIMPLEST"]) +
        cond("fPart(N)=0 and Z≠1 and K≠1", ["={K}√({Z})"]) +
        cond("M<0 and fPart(N)=0", ["ANSWER: PUT AN i IN FRONT", "OF THE RADICAL"]) +
        cond("M≥0", ["DECIMAL {√(N)}"]))
    S += solver("R2", "ADD A√(B)+C√(D)", ["TYPE C NEGATIVE", "TO SUBTRACT"], [("A", "A", ""), ("B", "B", ""), ("C", "C", ""), ("D", "D", "")],
        ["B→N"] + rad() + ["AK→E", "Z→F", "D→N"] + rad() + ["CK→X", "Z→Y"],
        ["SIMPLIFY EACH FIRST", "{A}√({B})={E}√({F})", "{C}√({D})={X}√({Y})"], "QR",
        cond("F=Y", ["SAME RADICAND, SO ADD", "({E}+{X})√({F})", "ANSWER {E+X}√({F})"],
             ["DIFFERENT RADICANDS", "SO THEY CAN'T COMBINE", "ANSWER {E}√({F})+{X}√({Y})"]) +
        assign(["DECIMAL {A√(B)+C√(D)}"], True), guard="B<0 or D<0")
    S += solver("R3", "MULTIPLY A√(B)*C√(D)", [], [("A", "A", ""), ("B", "B", ""), ("C", "C", ""), ("D", "D", "")],
        ["BD→N"] + rad(),
        ["OUTSIDES {A}*{C}={AC}", "INSIDES {B}*{D}={BD}", "{AC}√({BD})", "√({BD})={K}√({Z})"], "QR",
        cond("Z=1", ["ANSWER {ACK}"], ["ANSWER {ACK}√({Z})"]) + assign(["DECIMAL {ACK√(Z)}"], True), guard="B<0 or D<0")
    S += solver("R4", "RATIONALIZE A/√(B)", ["NO RADICAL ALLOWED IN", "THE BOTTOM"], [("A", "A", ""), ("B", "B", "")],
        ["B→N"] + rad() + frac("A", "KZ", "Str3") + ['If inStr(Str3,"/")>0', '"("+Str3+")"→Str3'],
        ["MULTIPLY TOP AND BOTTOM", "BY √({B})", "{A}√({B})/{B}", "√({B})={K}√({Z})"], "QR",
        ["If Z=1", "Then"] + addw('"ANSWER "', "Str3") + ["Else"] + addw('"ANSWER "', "Str3", '"√("', "toString(Z)", '")"') + ["End"] +
        assign(["DECIMAL {A/√(B)}"], True), guard="B≤0")
    return S

# ---------------------------------------------------------------- Unit 2: circles
def circles():
    S = ["Lbl C0",
         'Menu("CIRCLES (U2)","CENTER+RADIUS",C1,"WRITE EQUATION",CQ,"TANGENT LINE",C3,"AREA+CIRCUMF",C4,"TANGENT LENGTH",C9,"ANGLES+ARCS",CA,"BACK",M',
         "Lbl CQ", 'Menu("WRITE EQUATION","CENTER+A POINT",C2,"CENTER+RADIUS",CF,"DIAMETER ENDS",CE,"BACK",C0']
    S += solver("C1", "CENTER + RADIUS", ["X²+Y²+DX+EY+F=0", "IF X² HAS A NUMBER, DIVIDE", "EVERYTHING BY IT FIRST"],
        [("D", "D", ""), ("E", "E", ""), ("F", "F", "")], ["-D/2→H", "-E/2→V", "H²+V²-F→W"],
        ["COMPLETE THE SQUARE", "(HALF OF D)²={(D/2)²}", "(HALF OF E)²={(E/2)²}", "ADD BOTH TO EACH SIDE",
         "R²={-F}+{(D/2)²}+{(E/2)²}={W}"], "C0",
        circle_eq("H", "V", "W") + assign(["CENTER ({H},{V})"], True) +
        cond("W>0", ["R=√({W})={√(W)}"], ["R²≤0, NOT A REAL CIRCLE"]) + exact_r("W"))
    S += solver("C2", "CENTER + A POINT", ["(X-H)²+(Y-K)²=R²"], [("H", "CENTER X", ""), ("V", "CENTER Y", ""), ("X", "POINT X", ""), ("Y", "POINT Y", "")],
        ["(X-H)²+(Y-V)²→W"],
        ["R²=(X-H)²+(Y-K)²", "R²=({X}-{H})²+({Y}-{V})²", "R²={(X-H)²}+{(Y-V)²}={W}", "LEAVE IT AS R²"], "C0",
        circle_eq("H", "V", "W") + assign(["R=√({W})={√(W)}"], True) + exact_r("W"))
    S += solver("CF", "CENTER + RADIUS GIVEN", ["FOR √( PRESS 2ND X²"], [("H", "CENTER X", ""), ("V", "CENTER Y", ""), ("R", "RADIUS", "")],
        ["R²→W"], ["R²={R}²={W}"], "CQ", circle_eq("H", "V", "W"))
    S += solver("CE", "DIAMETER ENDPOINTS", [], [("X", "X1", ""), ("Y", "Y1", ""), ("S", "X2", ""), ("T", "Y2", "")],
        ["(X+S)/2→H", "(Y+T)/2→V", "((S-X)²+(T-Y)²)/4→W"],
        ["CENTER=MIDPOINT", "=(({X}+{S})/2,({Y}+{T})/2)", "=({H},{V})", "DIAMETER=√({(S-X)²+(T-Y)²})", "={√((S-X)²+(T-Y)²)}",
         "R=HALF={√(W)}, R²={W}"], "CQ", circle_eq("H", "V", "W") + exact_r("W"))
    S += solver("C3", "TANGENT LINE", ["TANGENT IS 90 DEGREES", "TO THE RADIUS"],
        [("H", "CENTER X", ""), ("V", "CENTER Y", ""), ("X", "POINT X", ""), ("Y", "POINT Y", "")],
        ["0→E", "If X=H and Y=V", "1→E", "If X=H and Y≠V", "2→E", "If Y=V and X≠H", "3→E",
         "If E=0", "Then", "-(X-H)/(Y-V)→M", "Y-MX→B"] + frac("-(X-H)", "Y-V", "Str3") + frac("Y(Y-V)+(X-H)X", "Y-V", "Str4") +
        ['"Y="+Str3+"X"→Str2', "If B>0", 'Str2+"+"+Str4→Str2', "If B<0", "Str2+Str4→Str2", "End"],
        [], "C0",
        cond("E=1", ["THE POINT CAN'T BE", "THE CENTER"]) +
        cond("E=2", ["RADIUS IS STRAIGHT UP/DOWN", "SO THE TANGENT IS FLAT", "Y={Y}"]) +
        cond("E=3", ["RADIUS IS FLAT, SO THE", "TANGENT IS STRAIGHT UP", "X={X}"]) +
        cond("E=0", ["RADIUS SLOPE=(Y-K)/(X-H)", "=({Y}-{V})/({X}-{H})={(Y-V)/(X-H)}", "TANGENT SLOPE=-1/THAT"]) +
        ["If E=0", "Then"] + addw('"="', "Str3", '"="', "toString(round(M,4))") +
        assign(["POINT-SLOPE", "Y-{Y}=M(X-{X})", "B=Y-MX={Y}-({M})({X})={B}"], True) + addw('"ANSWER "', "Str2") + ["End"])
    S += ["Lbl C4", 'Menu("YOU KNOW THE...","RADIUS",C5,"DIAMETER",C6,"CIRCUMFERENCE",C7,"AREA",C8,"BACK",C0',
          "Lbl C5", "ClrHome", 'Input "RADIUS ",R', '"GIVEN!R="+toString(R)→Str0', "Goto CR",
          "Lbl C6", "ClrHome", 'Input "DIAMETER ",D', "D/2→R", '"GIVEN!D="+toString(D)+"!R=D/2"→Str0', "Goto CR",
          "Lbl C7", "ClrHome", 'Disp "TYPE π WITH 2ND ^"', 'Input "CIRCUMFERENCE ",C', "C/(2π)→R",
          '"GIVEN!C="+toString(round(C,4))+"!C=2πR SO R=C/(2π)"→Str0', "Goto CR",
          "Lbl C8", "ClrHome", 'Disp "TYPE π WITH 2ND ^"', 'Input "AREA ",A', '"C4"→Str7', "If A<0", "Goto ER", "√(A/π)→R",
          '"GIVEN!A="+toString(round(A,4))+"!A=πR² SO R=√(A/π)"→Str0',
          "Lbl CR"]
    S += assign(["R={R}", "DIAMETER={2R}", "AREA=πR²={R²}π", "AREA={πR²}", "CIRCUMF=2πR={2R}π", "CIRCUMF={2πR}"], True) + show("C4")
    S += solver("C9", "TANGENT LENGTH", ["RADIUS MEETS TANGENT AT", "90 DEGREES: PYTHAGORAS"],
        [("R", "RADIUS", ""), ("D", "TO CENTER", "")],
        ["0→E", "If D≤R", "1→E", "If E=0", "√(D²-R²)→T"], [], "C0",
        cond("E=1", ["THE POINT MUST BE", "OUTSIDE THE CIRCLE"],
             ["R²+T²=D²", "T=√({D}²-{R}²)", "T={T}", "2 TANGENTS FROM ONE", "POINT ARE THE SAME LENGTH"]))
    S += ["Lbl CA", 'Menu("ANGLES+ARCS","KNOW THE ARC",CB,"KNOW INSCRIBED",CC,"INSCRIBED QUAD",CD,"BACK",C0']
    S += solver("CB", "KNOW THE ARC", [], [("X", "ARC", "DEG")], [],
        ["CENTRAL ANGLE=ARC={X}°", "INSCRIBED=1/2 ARC={X/2}°", "REST OF CIRCLE=360-ARC", "={360-X}°"], "CA")
    S += solver("CC", "KNOW INSCRIBED ANGLE", [], [("X", "INSCRIBED", "DEG")], [],
        ["ARC=2*INSCRIBED={2X}°", "CENTRAL ANGLE={2X}°", "SAME ARC=SAME INSCRIBED", "ANGLE={X}°"], "CA")
    S += solver("CD", "INSCRIBED QUADRILATERAL", ["OPPOSITE ANGLES ADD TO 180"], [("X", "ONE ANGLE", "DEG")], [],
        ["OPPOSITE ANGLE=180-{X}", "={180-X}°"], "CA")
    return S

# ---------------------------------------------------------------- Unit 3A: arcs, sectors, polygons, special right triangles, shaded
def area3a():
    S = ["Lbl A0",
         'Menu("AREA+SECTORS(3A)","ARC+SECTOR",A1,"FIND ANGLE OR R",AH,"SEGMENT",A5,"REGULAR POLYGON",A6,"SPECIAL RIGHT",A7,"SHADED AREAS",AD,"BACK",M',
         "Lbl AH", 'Menu("FIND...","ANGLE FROM ARC",A2,"ANGLE FROM AREA",A3,"R FROM ARC",A4,"R FROM AREA",AI,"BACK",A0']
    S += solver("A1", "ARC LENGTH + SECTOR AREA", [], [("R", "RADIUS", ""), ("X", "ANGLE", "DEG")],
        ["X/360*2πR→L", "X/360*πR²→S", "(360-X)/360*2πR→U", "(360-X)/360*πR²→V"] + fracpi("XR", "180", "Str3") + fracpi("XR²", "360", "Str4"),
        ["FRACTION OF THE CIRCLE", "={X}/360={X/360}", "ARC=({X}/360)*2π*{R}"], "A0",
        addw('"="', "Str3", '"="', "toString(round(L,3))") + assign(["SECTOR=({X}/360)*π*{R}²"], True) +
        addw('"="', "Str4", '"="', "toString(round(S,3))") +
        fracpi("(360-X)R", "180", "Str3") + fracpi("(360-X)R²", "360", "Str4") +
        assign(["BIG SLICE (360-{X}={360-X}°)"], True) + addw('"ARC="', "Str3", '"="', "toString(round(U,3))") +
        addw('"AREA="', "Str4", '"="', "toString(round(V,3))"), guard="R<0")
    S += solver("A2", "ANGLE FROM ARC LENGTH", ["TYPE π WITH 2ND ^"], [("R", "RADIUS", ""), ("L", "ARC LENGTH", "")],
        ["360L/(2πR)→X"], ["(θ/360)*2πR=ARC", "θ=360*ARC/(2πR)", "θ=360*{L}/(2π*{R})", "θ={X}°"], "AH", guard="R≤0")
    S += solver("A3", "ANGLE FROM SECTOR AREA", ["TYPE π WITH 2ND ^"], [("R", "RADIUS", ""), ("S", "SECTOR AREA", "")],
        ["360S/(πR²)→X"], ["(θ/360)*πR²=AREA", "θ=360*AREA/(πR²)", "θ=360*{S}/(π*{R}²)", "θ={X}°"], "AH", guard="R≤0")
    S += solver("A4", "RADIUS FROM ARC + ANGLE", ["TYPE π WITH 2ND ^"], [("L", "ARC LENGTH", ""), ("X", "ANGLE", "DEG")],
        ["360L/(2πX)→R"], ["(θ/360)*2πR=ARC", "R=360*ARC/(2πθ)", "R=360*{L}/(2π*{X})", "R={R}"], "AH", guard="X≤0")
    S += solver("AI", "RADIUS FROM AREA + ANGLE", ["TYPE π WITH 2ND ^"], [("S", "SECTOR AREA", ""), ("X", "ANGLE", "DEG")],
        ["√(360S/(πX))→R"], ["(θ/360)*πR²=AREA", "R²=360*AREA/(πθ)", "R²={R²}", "R={R}"], "AH", guard="X≤0 or S<0")
    S += solver("A5", "SEGMENT AREA", ["AREA BETWEEN THE CHORD", "AND THE ARC"], [("R", "RADIUS", ""), ("X", "ANGLE", "DEG")],
        ["X/360*πR²→S", ".5R²sin(X)→T", "S-T→U"],
        ["SEGMENT=SECTOR-TRIANGLE", "SECTOR=({X}/360)π*{R}²={S}", "TRIANGLE=1/2 R² SIN θ", "=1/2*{R}²*SIN {X}={T}",
         "SEGMENT={S}-{T}", "SEGMENT={U}"], "A0", guard="R<0")
    S += solver("A6", "REGULAR POLYGON", ["N SIDES, EACH THE SAME"], [("N", "SIDES N", ""), ("S", "SIDE LENGTH", "")],
        ["0→E", "If N<3 or fPart(N)≠0", "1→E", "If E=0", "Then", "360/N→C", "(S/2)/tan(180/N)→U", "NS→P", ".5UP→R",
         "180(N-2)/N→I", "(S/2)/sin(180/N)→W", "End"], [], "A0",
        cond("E=1", ["N MUST BE A WHOLE NUMBER", "3 OR MORE"],
             ["CENTRAL ANGLE=360/N={C}°", "HALF OF IT={C/2}°", "HALF A SIDE={S/2}", "APOTHEM=(S/2)/TAN({C/2})",
              "APOTHEM={U}", "PERIMETER=N*S={P}", "AREA=1/2*APOTHEM*P", "=1/2*{U}*{P}={R}", "INTERIOR ANGLE={I}°",
              "RADIUS TO A CORNER={W}"]) +
        cond("N=6", ["EXACT APOTHEM={S/2}√(3)", "EXACT AREA={1.5S²}√(3)"]) +
        cond("N=3", ["EXACT AREA={S²/4}√(3)"]) + cond("N=4", ["EXACT AREA={S²}"]))
    S += ["Lbl A7", 'Menu("SPECIAL RIGHT","45-45-90 LEG",A8,"45-45-90 HYP",A9,"30-60-90 SHORT",AA,"30-60-90 LONG",AB,"30-60-90 HYP",AC,"BACK",A0']
    S += solver("A8", "45-45-90: KNOW A LEG", ["SIDES X, X, X√(2)"], [("X", "LEG", "")], [],
        ["OTHER LEG={X}", "HYPOTENUSE=LEG*√(2)", "={X}√(2)={X√(2)}"], "A7")
    S += solver("A9", "45-45-90: KNOW HYP", ["SIDES X, X, X√(2)"], [("H", "HYPOTENUSE", "")], [],
        ["LEG=HYP/√(2)", "={H/2}√(2)", "={H/√(2)} (BOTH LEGS)"], "A7")
    S += solver("AA", "30-60-90: SHORT LEG", ["SIDES X, X√(3), 2X", "SHORT LEG: ACROSS FROM 30"], [("X", "SHORT LEG", "")], [],
        ["LONG LEG=X√(3)={X}√(3)", "={X√(3)}", "HYPOTENUSE=2X={2X}"], "A7")
    S += solver("AB", "30-60-90: LONG LEG", ["SIDES X, X√(3), 2X"], [("L", "LONG LEG", "")], [],
        ["SHORT=LONG/√(3)", "={L/3}√(3)={L/√(3)}", "HYPOTENUSE=2*SHORT", "={2L/3}√(3)={2L/√(3)}"], "A7")
    S += solver("AC", "30-60-90: HYPOTENUSE", ["SIDES X, X√(3), 2X"], [("H", "HYPOTENUSE", "")], [],
        ["SHORT=HYP/2={H/2}", "LONG=SHORT*√(3)", "={H/2}√(3)={H√(3)/2}"], "A7")
    S += ["Lbl AD", 'Menu("SHADED AREAS","SQUARE-CIRCLE IN",AE,"CIRCLE-SQUARE IN",AF,"RING",AG,"RECT+SEMICIRCLE",AJ,"BACK",A0']
    S += solver("AE", "SQUARE MINUS CIRCLE", ["CIRCLE FITS INSIDE", "THE SQUARE"], [("S", "SQUARE SIDE", "")], [],
        ["SQUARE={S}²={S²}", "CIRCLE R=S/2={S/2}", "CIRCLE=π({S/2})²={S²/4}π", "SHADED={S²}-{S²/4}π", "={S²-πS²/4}"], "AD")
    S += solver("AF", "CIRCLE MINUS SQUARE", ["SQUARE FITS INSIDE", "THE CIRCLE"], [("R", "RADIUS", "")], [],
        ["CIRCLE=π{R}²={R²}π", "SQUARE DIAGONAL=2R={2R}", "SQUARE SIDE=2R/√(2)={R√(2)}", "SQUARE AREA=2R²={2R²}",
         "SHADED={R²}π-{2R²}", "={πR²-2R²}"], "AD")
    S += solver("AG", "RING (WASHER)", [], [("R", "BIG RADIUS", ""), ("S", "SMALL RADIUS", "")], [],
        ["RING=πR²-πr²=π(R²-r²)", "=π({R}²-{S}²)", "={R²-S²}π", "={π(R²-S²)}"], "AD")
    S += solver("AJ", "RECTANGLE + SEMICIRCLE", ["SEMICIRCLE SITS ON", "THE SIDE W"], [("L", "LENGTH L", ""), ("W", "SIDE W", "")], [],
        ["RECTANGLE={L}*{W}={LW}", "SEMICIRCLE R=W/2={W/2}", "HALF CIRCLE=1/2π({W/2})²", "={W²/8}π={πW²/8}",
         "TOTAL={LW}+{W²/8}π", "={LW+πW²/8}", "(SUBTRACT INSTEAD IF IT'S", "CUT OUT)"], "AD")
    return S

# ---------------------------------------------------------------- Unit 3B: 3D solids and scaling
def solids():
    S = ["Lbl V0",
         'Menu("3D SOLIDS (3B)","CYLINDER",V1,"CONE",V2,"SPHERE/HEMI",V5,"PRISM/PYRAMID",VP,"FRUSTUM",V8,"SCALE FACTOR",V9,"BACK",M',
         "Lbl V2", 'Menu("CONE: YOU KNOW","RADIUS+HEIGHT",V3,"RADIUS+SLANT",V4,"BACK",V0',
         "Lbl VP", 'Menu("PRISM/PYRAMID","PRISM (B,P,H)",V7,"BOX (L,W,H)",VL,"SQUARE PYRAMID",V6,"BACK",V0',
         "Lbl V9", 'Menu("SCALE: YOU KNOW","2 LENGTHS",VA,"2 AREAS",VB,"2 VOLUMES",VC,"BACK",V0']
    S += solver("V1", "CYLINDER", [], [("R", "RADIUS", ""), ("H", "HEIGHT", "")], [],
        ["VOLUME=πR²H=π*{R}²*{H}", "={R²H}π={πR²H}", "SIDE (LABEL)=2πRH", "={2RH}π={2πRH}", "SURFACE=2πR²+2πRH",
         "={2R²+2RH}π={2πR²+2πRH}"], "V0")
    cone = ["VOLUME=1/3πR²H", "=1/3π*{R}²*{H}", "={R²H/3}π={πR²H/3}", "SURFACE=πR²+πRL", "=π*{R}²+π*{R}*{L}",
            "={R²+RL}π={πR²+πRL}"]
    S += solver("V3", "CONE (KNOW HEIGHT)", [], [("R", "RADIUS", ""), ("H", "HEIGHT", "")], ["√(R²+H²)→L"],
        ["SLANT L=√(R²+H²)", "=√({R}²+{H}²)={L}"] + cone, "V2")
    S += solver("V4", "CONE (KNOW SLANT)", [], [("R", "RADIUS", ""), ("L", "SLANT", "")],
        ["0→E", "If L≤R", "1→E", "If E=0", "√(L²-R²)→H"], [], "V2",
        cond("E=1", ["SLANT MUST BE LONGER", "THAN THE RADIUS"], ["HEIGHT H=√(L²-R²)", "=√({L}²-{R}²)={H}"] + cone))
    S += solver("V5", "SPHERE + HEMISPHERE", [], [("R", "RADIUS", "")], [],
        ["SPHERE VOLUME=4/3πR³", "={4R^3/3}π={4πR^3/3}", "SPHERE SURFACE=4πR²", "={4R²}π={4πR²}",
         "HEMISPHERE VOLUME=HALF", "={2R^3/3}π={2πR^3/3}", "HEMI CURVED SURFACE=2πR²", "={2πR²}", "HEMI WITH FLAT BASE=3πR²",
         "={3R²}π={3πR²}"], "V0")
    S += solver("V7", "PRISM", ["B=BASE AREA", "P=BASE PERIMETER"], [("B", "BASE AREA", ""), ("P", "PERIMETER", ""), ("H", "HEIGHT", "")], [],
        ["VOLUME=BH={B}*{H}={BH}", "SURFACE=2B+PH", "=2*{B}+{P}*{H}={2B+PH}"], "VP")
    S += solver("VL", "BOX", [], [("L", "LENGTH", ""), ("W", "WIDTH", ""), ("H", "HEIGHT", "")], [],
        ["VOLUME=LWH={LWH}", "SURFACE=2(LW+LH+WH)", "=2({LW}+{LH}+{WH})", "={2(LW+LH+WH)}"], "VP")
    S += solver("V6", "SQUARE PYRAMID", [], [("S", "BASE SIDE", ""), ("H", "HEIGHT", "")], ["√(H²+(S/2)²)→L"],
        ["SLANT L=√(H²+(S/2)²)", "=√({H}²+{S/2}²)={L}", "VOLUME=1/3*S²*H", "=1/3*{S²}*{H}={S²H/3}", "SURFACE=S²+4(1/2*S*L)",
         "={S²}+2*{S}*{L}={S²+2SL}"], "VP")
    S += solver("V8", "FRUSTUM", ["A CONE WITH THE TOP CUT", "OFF, H=FRUSTUM HEIGHT"],
        [("R", "BIG RADIUS", ""), ("S", "SMALL RADIUS", ""), ("H", "HEIGHT", "")],
        ["πH/3*(R²+RS+S²)→V", "√(H²+(R-S)²)→L"],
        ["VOLUME=πH/3(R²+Rr+r²)", "=π*{H}/3*({R²}+{RS}+{S²})", "={H(R²+RS+S²)/3}π", "={V}",
         "SAME AS BIG CONE MINUS", "THE SMALL CONE", "SLANT=√(H²+(R-r)²)={L}", "SIDE=π(R+r)*SLANT={π(R+S)L}",
         "SURFACE=SIDE+πR²+πr²", "={π(R+S)L+πR²+πS²}"], "V0")
    scale = ["LENGTHS TIMES K={K}", "AREAS TIMES K²={K²}", "VOLUMES TIMES K³={K^3}", "SMALL:BIG LENGTH 1:{K}",
             "AREA 1:{K²}", "VOLUME 1:{K^3}"]
    S += solver("VA", "SCALE: 2 LENGTHS", ["SMALL FIRST. TYPE 0 TO", "SKIP AREA OR VOLUME"],
        [("X", "SMALL LENGTH", ""), ("Y", "BIG LENGTH", ""), ("A", "SMALL AREA", ""), ("V", "SMALL VOLUME", "")],
        ["Y/X→K"], ["K=BIG/SMALL={Y}/{X}={K}"] + scale, "V9",
        cond("A≠0", ["BIG AREA={A}*{K²}={AK²}"]) + cond("V≠0", ["BIG VOLUME={V}*{K^3}={VK^3}"]), guard="X=0")
    S += solver("VB", "SCALE: 2 AREAS", ["SMALL FIRST"], [("X", "SMALL AREA", ""), ("Y", "BIG AREA", "")],
        ["√(Y/X)→K"], ["K²={Y}/{X}={Y/X}", "K=√({Y/X})={K}"] + scale, "V9", guard="X≤0 or Y<0")
    S += solver("VC", "SCALE: 2 VOLUMES", ["SMALL FIRST"], [("X", "SMALL VOLUME", ""), ("Y", "BIG VOLUME", "")],
        ["(Y/X)^(1/3)→K"], ["K³={Y}/{X}={Y/X}", "K=CUBE ROOT={K}"] + scale, "V9", guard="X=0")
    return S

# ---------------------------------------------------------------- assemble
def notes_code(NOTES, back="M"):
    code, ranges = slides(NOTES)
    titles = [t for t, _ in NOTES]
    labs = {t: "O" + "123456789ABCDEFGHIJK"[i] for i, t in enumerate(titles)}
    pages = [titles[i:i + 5] for i in range(0, len(titles), 5)]
    menu = []
    for p, ts in enumerate(pages):
        lab = "NM" if p == 0 else f"N{p}"
        nxt = f"N{p + 1}" if p + 1 < len(pages) else None
        prev = back if p == 0 else ("NM" if p == 1 else f"N{p - 1}")
        items = ",".join(f'"{t}",{labs[t]}' for t in ts) + (f',"MORE",{nxt}' if nxt else "") + f',"BACK",{prev}'
        menu += [f"Lbl {lab}", f'Menu("NOTES{"" if p == 0 else " " + str(p + 1)}",{items}']
    for t, (a, b) in ranges.items():
        menu += [f"Lbl {labs[t]}", f"{a}→A", f"{b}→B", "Goto S"]
    return code, menu + slide_viewer("NM"), ranges, labs

def program(name, title, sections, NOTES, main_items):
    L = ["ClrHome", 'Disp "LOADING..."']
    code, menu, ranges, labs = notes_code(NOTES)
    L += code + ["Degree"] + FMT + ["Lbl M", f'Menu("{title}",' + ",".join(f'"{t}",{lab}' for t, lab in main_items) + ',"NOTES",NM,"QUIT",Q']
    for s in sections: L += s
    if "TW" in "".join(L):
        a, b = ranges["WHICH LAW?"]
        L += ["Lbl TW", f"{a}→A", f"{b}→B", "Goto S"]
    L += menu
    rets = [l[1:l.index('"', 1)] for l in L if l.endswith('→Str7') and l.startswith('"')]
    L += ERR_BLOCK + viewer(rets, "M")
    L += ["Lbl Q", "ClrHome", 'Disp "GOOD LUCK!"']
    return L

TRIG = program("M3CTRIG", "M3CTRIG UNIT 4", [triangles("M")], TRI_NOTES, [("SOLVE A TRIANGLE", "T0")])
FINAL = program("M3CFINAL", "M3C FINAL REVIEW", [triangles("M"), quadratics(), circles(), area3a(), solids()], TRI_NOTES + FINAL_NOTES,
                [("TRIANGLES (U4)", "T0"), ("QUADRATICS (U1)", "Q0"), ("CIRCLES (U2)", "C0"), ("AREA+SECTORS(3A)", "A0"), ("3D SOLIDS (3B)", "V0")])

if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "../../downloads"
    build("M3CTRIG", TRIG, out)
    build("M3CFINAL", FINAL, out)
