"""AP CSA "My class" Unit 3: Class Creation, built around the class's Unit 3 Review Packet.
How the unit works, every topic in plain words, the small things people miss, MCQ speed tactics,
FRQ 2 (Class Design) strategy, the whole packet worked out, and more practice in the same style.
Every code answer is compiled and run in Java before the page is written."""
from gen_unit import topic, chapter, worked, box, detailed, quiz_section, page
from cs_common import *

NL = chr(10)
def O(*xs): return [esc(x) for x in xs]
def Oc(*xs): return [ic(x) for x in xs]
def ans(title, body, tag="Answer"):
    return f'<details class="deep"><summary><span class="tag">{tag}</span>{title}<span class="chev" aria-hidden="true">▾</span></summary><div class="deep-body">{body}</div></details>'
def pq(n, text):
    """packet question heading"""
    return f'<p class="pk-q"><b>Packet #{n}.</b> {text}</p>'
def write(s): return box("plain", "What to write on the packet", s)
def L(href, text): return f'<a href="#{href}">{text}</a>'
TAGS = {"e": "Concepts", "m": "Code tracing"}

# ======================================================================= classes used all over the page
CIRCLE = '''public class Circle
{
    private int radius;

    public Circle()
    {
        radius = 1;
    }

    public Circle(int r)
    {
        radius = r;
    }

    // returns the area of the circle
    public double getArea()
    {
        return Math.PI * radius * radius;
    }

    // returns the circumference of the circle
    public double getCircumference()
    {
        return 2 * Math.PI * radius;
    }

    public int getRadius()
    {
        return radius;
    }

    public void setRadius(int r)
    {
        radius = r;
    }
}'''
CIRCLE_NP = CIRCLE.replace("public class Circle", "class Circle")
jcheck('Circle c = new Circle(3);\nSystem.out.println(c.getArea());\nc.setRadius(4);\nSystem.out.println(c.getRadius());\nSystem.out.println(new Circle().getCircumference());',
       "28.274333882308138 4 6.283185307179586", cls=CIRCLE_NP)

MOVIE = '''public class Movie
{
    private String title;
    private String director;
    private int releaseYear;

    public Movie(String t, String d, int y)
    {
        title = t;
        director = d;
        setReleaseYear(y);
    }

    public String toString()
    {
        return title + "\\n\\t" + director + "\\n\\t" + releaseYear;
    }

    public int getReleaseYear()
    {
        return releaseYear;
    }

    public void setReleaseYear(int y)
    {
        // Movies started being made in the 1890s
        if (y >= 1890)
        {
            releaseYear = y;
        }
        else
        {
            releaseYear = 1890;
        }
    }

    public boolean equals(Movie other)
    {
        if (this.title.equals(other.title) && this.director.equals(other.director)
            && this.releaseYear == other.releaseYear)
        {
            return true;
        }
        return false;
    }
}'''
MOVIE_NP = MOVIE.replace("public class Movie", "class Movie")
jcheck('Movie m = new Movie("Old", "X", 1500);\nSystem.out.println(m.getReleaseYear());', "1890", cls=MOVIE_NP)

RATIONAL = '''class Rational
{
    private int numerator;
    private int denominator;

    public Rational()
    {
        numerator = 0;
        denominator = 1;
    }

    public Rational(int n)
    {
        numerator = n;
        denominator = 1;
    }

    public Rational(int num, int den)
    {
        numerator = num;
        denominator = den;
    }

    public String toString() { return numerator + "/" + denominator; }
}'''
jcheck('System.out.println(new Rational() + " " + new Rational(5) + " " + new Rational(3, 4));', "0/1 5/1 3/4", cls=RATIONAL)

EXAMPLE19 = '''public class Example
{
    private static int x = 80;

    public static void doSomething()
    {
        x = x + 10;
        System.out.print(x + " ");
    }

    public static void doSomething(int y)
    {
        x = x + y;
        System.out.print(x);
    }
}'''
GAME = '''class Game
{
    private int score;
    public Game(int s) { score = s; }
    public int getScore() { return score; }
    public boolean equalsI(Game G) { return this.score == G.score; }
    public boolean equalsII(Game G) { return this.score == G.getScore(); }
    public boolean equalsIV(Game G) { return this.score == this.getScore(); }
}'''
jcheck('Game a = new Game(5), b = new Game(5), c = new Game(9);\nSystem.out.println(a.equalsI(b) + " " + a.equalsI(c) + " " + a.equalsII(b) + " " + a.equalsII(c) + " " + a.equalsIV(c));',
       "true false true false true", cls=GAME)

# ======================================================================= labeled diagrams (every part of a class)
from anatomy import labeled, strip as astrip
G1, G2, G3, G4 = "Class header", "Instance variables", "Constructors", "Methods"
CIRCLE_L = '''[[public|pubc]] [[class|classkw]] [[Circle|cname]]
[[{|body]]
    [[private|priv]] [[int|ivtype]] [[radius|ivar]][[;|semi]]

    [[public|pubk]] [[Circle|ctorname]][[()|noparams]]
    {
        [[radius = 1;|setdef]]
    }

    public Circle([[int|ptype]] [[r|pname]])
    {
        [[radius|ivleft]] [[=|assign]] [[r|pright]];
    }

    [[// returns the area of the circle|comment]]
    [[public|pubm]] [[double|rettype]] [[getArea|mname]]()
    [[{|mbody]]
        [[return|ret]] [[Math.PI|mathpi]] * [[radius|ivuse]] * radius;
    [[}|mbody]]

    // returns the circumference of the circle
    public double getCircumference()
    {
        return [[2 * Math.PI * radius|expr]];
    }

    [[public int getRadius()|getter]]
    {
        return radius;
    }

    public [[void|void]] [[setRadius|setter]](int r)
    {
        radius = r;
    }
[[}|body]]'''
assert astrip(CIRCLE_L) == CIRCLE, "labeled Circle must match the tested Circle"
CIRCLE_LB = {
 "pubc": ("access modifier", "<code>public</code> means any other class can use Circle.", "mod", G1),
 "classkw": ("class keyword", "Tells Java you're defining a brand new type.", "mod", G1),
 "cname": ("class name", "The new type's name. Capitalized, no parentheses after it, and the file has to be named <code>Circle.java</code>.", "name", G1),
 "body": ("class body", "Everything in the class goes between this opening brace and the very last closing brace.", "struct", G1, "{ }"),
 "priv": ("private", "Only code inside Circle can see or change this variable. Every instance variable should be private. That's encapsulation.", "mod", G2),
 "ivtype": ("data type", "What kind of value the variable holds: <code>int</code>, <code>double</code>, <code>boolean</code>, <code>String</code>, or another class.", "type", G2),
 "ivar": ("instance variable", "Declared inside the class but outside every method. Every Circle object gets its own radius, and it lasts as long as the object does. Any method in the class can use it.", "name", G2),
 "semi": ("semicolon", "Ends every declaration and statement. Headers and braces don't get one.", "struct", G2),
 "pubk": ("public constructor", "public so other classes can make Circles with <code>new</code>.", "mod", G3),
 "ctorname": ("constructor name", "Exactly the class name and <b>no return type</b>, not even void. That's how Java knows it's a constructor and not a method.", "name", G3),
 "noparams": ("empty parameter list", "Nothing has to be passed in. A constructor like this is the no-argument (default) constructor, used by <code>new Circle()</code>.", "struct", G3),
 "setdef": ("default value", "With no information given, the constructor picks a sensible starting value itself.", "stmt", G3),
 "ptype": ("parameter type", "The type of value the caller has to pass in. <code>new Circle(3)</code> matches because 3 is an int.", "type", G3),
 "pname": ("parameter", "A temporary name for the value that was passed in. It only exists inside this constructor.", "param", G3),
 "ivleft": ("instance variable (left side)", "The left side of <code>=</code> is what changes. Here it's this object's radius.", "name", G3),
 "assign": ("assignment", "Copies the value on the right into the variable on the left. Right to left, always.", "struct", G3),
 "pright": ("parameter (right side)", "The value that was passed in. After this line the object remembers it, even though r disappears when the constructor ends.", "param", G3),
 "comment": ("comment", "Starts with <code>//</code>. Java ignores it. It's a note for people reading the code.", "struct", G4),
 "pubm": ("public method", "Other classes can call this method.", "mod", G4),
 "rettype": ("return type", "The type of value the method gives back. The <code>return</code> statement has to give back that type.", "type", G4),
 "mname": ("method name", "Starts lowercase and is usually a verb. Called like <code>c.getArea()</code>.", "name", G4),
 "mbody": ("method body", "The braces holding the method's statements. Variables declared in here only exist in here.", "struct", G4, "{ }"),
 "ret": ("return statement", "Ends the method and hands the value back to whoever called it. Printing is not the same as returning.", "mod", G4),
 "mathpi": ("Math.PI", "A constant in the Math class, 3.14159…. Use it instead of typing 3.14.", "name", G4),
 "ivuse": ("using an instance variable", "Methods use radius directly. It reads the radius of whichever object the method was called on.", "name", G4),
 "expr": ("expression", "Any calculation that makes a value. The method returns the value it works out to (2πr).", "stmt", G4),
 "getter": ("accessor (getter)", "public, returns an instance variable's type, takes nothing, and changes nothing. Named get + the variable.", "stmt", G4),
 "void": ("void", "This method gives nothing back. Mutators are usually void.", "type", G4),
 "setter": ("mutator (setter)", "Changes an instance variable to the value passed in. Named set + the variable.", "name", G4),
}
CIRCLE_ANA = labeled(CIRCLE_L, CIRCLE_LB, "Circle, every part labeled")

HEADER_L = '''[[public|h1]] [[static|h2]] [[double|h3]] [[average|h4]][[(|h5]][[int|h6]] [[a|h7]][[,|h8]] int b[[)|h5]]'''
HEADER_ANA = labeled(HEADER_L, {
 "h1": ("access modifier", "<code>public</code>: other classes can call it. <code>private</code>: only this class can.", "mod", "A method header"),
 "h2": ("static (optional)", "Only when the method belongs to the class instead of one object. It's called with the class name, like <code>Math.sqrt</code>. Normal getters and setters don't have it.", "mod", "A method header"),
 "h3": ("return type", "What comes back: <code>int</code>, <code>double</code>, <code>boolean</code>, <code>String</code>, a class, or <code>void</code> for nothing.", "type", "A method header"),
 "h4": ("method name", "Lowercase, usually a verb.", "name", "A method header"),
 "h5": ("parameter list", "Everything the caller has to pass in, in order. Empty <code>()</code> if nothing is needed.", "struct", "A method header", "( )"),
 "h6": ("parameter type", "Each parameter needs its own type, even if they match: <code>int a, int b</code>, not <code>int a, b</code>.", "type", "A method header"),
 "h7": ("parameter name", "Used inside the method only.", "param", "A method header"),
 "h8": ("comma", "Separates parameters. The name plus the parameter types is the method's <b>signature</b>. Overloaded methods have the same name and different signatures.", "struct", "A method header"),
}, "A method header, labeled")
USE_L = '''[[Circle|o1]] [[c|o2]] [[=|o3]] [[new|o4]] [[Circle(3)|o5]];

[[c|c1]][[.|c2]][[setRadius|c3]]([[4|c4]]);
[[double area =|c5]] c.getArea();
[[Circle|c6]] d = [[c|c7]];
int sold = [[Ticket|c8]].getSold();'''
USE_ANA = labeled(USE_L, {
 "o1": ("declared type", "The variable can hold a reference to a Circle.", "type", "Making an object"),
 "o2": ("reference variable", "Holds an arrow to the object, not the object itself. That's why == compares arrows.", "name", "Making an object"),
 "o3": ("assignment", "Stores the new object's reference in c.", "struct", "Making an object"),
 "o4": ("new", "Builds a brand new object in memory. Every new is a separate object.", "mod", "Making an object"),
 "o5": ("constructor call", "Runs the constructor whose parameters match the arguments. One int, so <code>Circle(int r)</code>.", "name", "Making an object"),
 "c1": ("object reference", "Which object to use. The method works on c's data.", "name", "Calling methods"),
 "c2": ("dot operator", "Reach into that object to call one of its public methods. You can't use it on private variables from another class.", "struct", "Calling methods"),
 "c3": ("method name", "A setter, which returns nothing, so the call is a statement on its own line.", "name", "Calling methods"),
 "c4": ("argument", "The value sent in. It's copied into the parameter r.", "param", "Calling methods"),
 "c5": ("using a return value", "A getter returns something, so store it, print it, or use it in math. Calling it on its own line wastes the result.", "stmt", "Calling methods"),
 "c6": ("alias", "<code>d = c</code> copies the arrow, not the object. Now d and c are the same Circle, so changing one changes \"both\".", "type", "Calling methods"),
 "c7": ("copied reference", "No new here, so no new object.", "name", "Calling methods"),
 "c8": ("static call", "A static method is called with the class name. No object needed.", "type", "Calling methods"),
}, "Using a class from another class, labeled")

MOVIE_L = r'''public class Movie
{
    [[private String title;|ivars]]
    [[private String director;|ivars]]
    [[private int releaseYear;|ivars]]

    [[public Movie(String t, String d, int y)|ctorh]]
    {
        [[title = t;|ctorset]]
        [[director = d;|ctorset]]
        [[setReleaseYear(y);|callown]]
    }

    [[public String toString()|tos]]
    {
        return title + [["\n\t"|escs]] + director + "\n\t" + releaseYear;
    }

    [[public int getReleaseYear()|acc]]
    {
        return releaseYear;
    }

    [[public void setReleaseYear(int y)|mut]]
    {
        // Movies started being made in the 1890s
        [[if (y >= 1890)|valid]]
        {
            releaseYear = y;
        }
        else
        {
            [[releaseYear = 1890;|fallback]]
        }
    }

    [[public boolean equals(Movie other)|eqh]]
    {
        if ([[this.title|thisf]][[.equals|streq]]([[other.title|otherf]]) && this.director.equals(other.director)
            [[&&|andop]] this.releaseYear [[==|inteq]] other.releaseYear)
        {
            [[return true;|rets]]
        }
        [[return false;|rets]]
    }
}'''
assert astrip(MOVIE_L) == MOVIE, "labeled Movie must match the tested Movie"
GM = "Packet Movie class"
MOVIE_ANA = labeled(MOVIE_L, {
 "ivars": ("private instance variables", "Every Movie remembers its own title, director and year. Two Strings and an int.", "name", GM),
 "ctorh": ("constructor header (#12)", "The part missing from the packet: public, the class name, no return type, then the three parameters in order.", "mod", GM),
 "ctorset": ("instance variable = parameter", "Stores what was passed in. The instance variable is on the left.", "stmt", GM),
 "callown": ("calling its own method", "A constructor can call the class's own methods. Sending the year through the setter means the 1890 rule applies to new Movies too.", "stmt", GM),
 "tos": ("toString (#14)", "<code>System.out.println(m)</code> and <code>\"text\" + m</code> call this automatically. Without it you'd see <code>Movie@1b6d3586</code>.", "name", GM),
 "escs": ("escape sequences", "Inside a String, <code>\\n</code> starts a new line and <code>\\t</code> adds a tab. That's why #14 prints on three lines with the last two indented.", "type", GM),
 "acc": ("accessor (#13)", "Returns the private year so other classes can read it: <code>m.getReleaseYear()</code>.", "stmt", GM),
 "mut": ("mutator", "void, and takes the new year as its parameter.", "stmt", GM),
 "valid": ("validation", "The setter checks the value before saving it. This is the whole reason instance variables are private (#2): outside code can't skip the check.", "stmt", GM),
 "fallback": ("fallback value", "A bad year is replaced with 1890, so a Movie can never hold an impossible year.", "stmt", GM),
 "eqh": ("equals header (#15)", "Takes another Movie as its parameter so it can compare two objects' data. Returns boolean.", "mod", GM),
 "thisf": ("this.title", "This object's title: the Movie that equals was called on (m1 in <code>m1.equals(m2)</code>).", "name", GM),
 "streq": (".equals for Strings", "Strings are objects, so their text is compared with .equals, not ==.", "name", GM),
 "otherf": ("other.title", "The other Movie's title. Reading another object's private variable is allowed because this code is inside Movie (#20).", "param", GM),
 "andop": ("&& (and)", "All three comparisons have to be true.", "struct", GM),
 "inteq": ("== for ints", "Right for primitives like int: it compares the numbers.", "struct", GM),
 "rets": ("return true / false", "Returns true only if everything matched. Otherwise it skips the if and reaches return false.", "mod", GM),
}, "Packet Movie class (#12–15), labeled")

RAT_L = '''class Rational
{
    [[private int numerator;|rv]]
    [[private int denominator;|rv]]

    [[public Rational()|r0]]
    {
        numerator = 0;
        denominator = 1;
    }

    [[public Rational(int n)|r1]]
    {
        numerator = n;
        [[denominator = 1;|rd]]
    }

    [[public Rational(int num, int den)|r2]]
    {
        [[numerator = num;|rb]]
        denominator = den;
    }
}'''
GR = "Packet Rational class"
RAT_ANA = labeled(RAT_L, {
 "rv": ("instance variables", "Every fraction has its own top and bottom.", "name", GR),
 "r0": ("no-argument constructor", "<code>new Rational()</code> makes 0/1.", "mod", GR),
 "r1": ("one-int constructor", "<code>new Rational(5)</code> makes 5/1: a whole number.", "mod", GR),
 "rd": ("filling in the rest", "Every constructor must set every instance variable, even the ones the caller didn't give.", "stmt", GR),
 "r2": ("two-int constructor (#16)", "<code>new Rational(3, 4)</code> makes 3/4. Three constructors with different parameter lists is overloading (#4). None take doubles, so <code>new Rational(3.0, 4.0)</code> is a compile error (#17).", "mod", GR),
 "rb": ("the #16 answer", "Instance variable on the left, parameter on the right.", "stmt", GR),
}, "Packet Rational class (#16–17), labeled")


# ======================================================================= chapter 1: how the unit works
mem_obj = {"type": "memory", "frames": [
  {"note": "Circle c = new Circle(3);  new builds an object, the constructor sets radius to 3, and c holds an arrow (reference) to it.", "vars": [["c", "Circle", "@a"]], "objs": [["a", "Circle", [["radius", 3]]]]},
  {"note": "Circle d = new Circle();  a second, separate object. The no-parameter constructor sets its radius to 1.", "vars": [["c", "Circle", "@a"], ["d", "Circle", "@b"]], "objs": [["a", "Circle", [["radius", 3]]], ["b", "Circle", [["radius", 1]]]]},
  {"note": "c.setRadius(4);  only c's object changes. Each object has its own copy of every instance variable.", "vars": [["c", "Circle", "@a"], ["d", "Circle", "@b"]], "objs": [["a", "Circle", [["radius", 4]]], ["b", "Circle", [["radius", 1]]]]}]}
MAP = f'''<div class="tblwrap"><table><tr><th>Packet questions</th><th>Topic</th><th>Where it's explained</th></tr>
<tr><td>1, 4, 12, 16, 17</td><td>Constructors and overloading</td><td>{L("ctor-cc3", "Constructors")}</td></tr>
<tr><td>2, 3, 10, 11</td><td>private, encapsulation and scope</td><td>{L("encap-cc3", "Encapsulation")}</td></tr>
<tr><td>13, 14, 21, 22</td><td>Accessors, mutators and toString</td><td>{L("methods-cc3", "Writing methods")}</td></tr>
<tr><td>15, 20</td><td>== vs equals</td><td>{L("equals-cc3", "== vs equals")}</td></tr>
<tr><td>9a–e, 19</td><td>static vs instance</td><td>{L("static-cc3", "static")}</td></tr>
<tr><td>9f–h, 18</td><td>private, pass by value</td><td>{L("pass-cc3", "Passing parameters")}</td></tr>
<tr><td>5, 6, 7, 8</td><td>Program design and its impact</td><td>{L("design-cc3", "Design and impact")}</td></tr>
<tr><td>23, 24</td><td>Writing a whole class (like FRQ 2)</td><td>{L("frq-how-cc3", "FRQ 2: Class Design")}</td></tr></table></div>'''
BIG = f'''<p>Units 1 and 2 had you <b>use</b> classes someone else wrote, like <code>String</code> and <code>Math</code>. Unit 3 is about <b>writing</b> your own. A class is a blueprint. Each object you make from it with <code>new</code> is one separate thing built from that blueprint, with its own data.</p>
<p>Every underlined part of this class has a number and a label. Point at it (or tap it on a phone) to see what it's called and what it does. The colors match the key at the top: blue for keywords, cyan for types, yellow for names, purple for parameters, green for statements.</p>
{CIRCLE_ANA}
<h3>The parts in one table</h3>
<div class="tblwrap"><table><tr><th>Part</th><th>In Circle</th><th>Its job</th></tr>
<tr><td>Class header</td><td><code>public class Circle</code></td><td>Names the new type. No parentheses.</td></tr>
<tr><td>Instance variables</td><td><code>private int radius;</code></td><td>What every object remembers. Always private.</td></tr>
<tr><td>Constructors</td><td><code>public Circle()</code> and <code>public Circle(int r)</code></td><td>Run once, when <code>new</code> makes the object. They set the instance variables. Same name as the class, no return type.</td></tr>
<tr><td>Accessors (getters)</td><td><code>getRadius()</code>, <code>getArea()</code></td><td>Hand back information. They have a return type and a <code>return</code>.</td></tr>
<tr><td>Mutators (setters)</td><td><code>setRadius(int r)</code></td><td>Change an instance variable. Usually <code>void</code>.</td></tr></table></div>
{anim(mem_obj, "Two Circle objects in memory: one blueprint, separate data")}
{lab(type="object", cls="Circle", var="c", ctor="new Circle(3)", dbl=True, fields={"radius": 3},
  methods=[{"sig": "getArea()", "ret": "double", "params": [], "body": "return Math.PI * f.radius * f.radius;"},
           {"sig": "getCircumference()", "ret": "double", "params": [], "body": "return 2 * Math.PI * f.radius;"},
           {"sig": "getRadius()", "ret": "int", "params": [], "body": "return f.radius;"},
           {"sig": "setRadius(int r)", "ret": "void", "params": ["r"], "defaults": {"r": 4}, "body": "f.radius = Math.trunc(r);"}])}
{box("plain", "In plain words", "The class is the cookie cutter. Objects are the cookies. Instance variables are what's different about each cookie, and methods are what you can do with one.")}'''
EXAM = '''<div class="grid2"><div class="mini"><h4>Multiple choice</h4><p>42 questions in 90 minutes, 55% of your score. That's a bit over 2 minutes each. Unit 3 is about 10–18% of them.</p></div>
<div class="mini"><h4>Free response</h4><p>4 questions in 90 minutes, 45% of your score. Question 2 is always <b>Class Design</b>: you write a whole class, which is exactly what this unit teaches. On the 2026 exam it was worth 7 points.</p></div></div>
<p>The rest of this page goes topic by topic, then covers the small mistakes that cost points, how to move faster on multiple choice, how FRQ 2 is graded, and your whole review packet worked out.</p>'''
CH = [chapter("how-ch-cc3", "How This Unit Works", "Overview", [
    topic("big-cc3", "The big picture: what a class is", BIG, sub="Every class you'll write has the same few parts."),
    topic("anatomy-cc3", "Headers, objects and method calls, labeled", f"""<p>The same labeling for the lines you write <b>outside</b> a class: a method header broken into pieces, making an object, and calling its methods. Most "which header" and "which call" questions (#10, #12, #13, #22) are just these pieces in the right order.</p>{HEADER_ANA}{USE_ANA}""", sub="Every piece of a header and a call, named."),
    topic("map-cc3", "Your packet, mapped to topics", MAP + EXAM, sub="Which packet questions test which idea, and how the AP exam uses this unit.")])]

# ======================================================================= chapter 2: every topic
CTOR = topic("ctor-cc3", "Constructors and overloading", f'''
<p>A <b>constructor</b> runs once, at the moment <code>new</code> makes an object. Its only job is to give every instance variable a starting value. <i>(Packet #1)</i></p>
<div class="grid3"><div class="mini"><h4>Same name</h4><p>The constructor's name is exactly the class name: <code>Movie</code>, <code>Rational</code>.</p></div>
<div class="mini"><h4>No return type</h4><p>Not even <code>void</code>. Add one and it stops being a constructor.</p></div>
<div class="mini"><h4>Usually public</h4><p>Other classes need to be able to make objects, so constructors are <code>public</code>. <i>(#12)</i></p></div></div>
<h3>Assignment goes right to left</h3>
<p>Inside a constructor the instance variable goes on the <b>left</b> and the parameter on the <b>right</b>: <code>numerator = num;</code> means "store the value I was given." Writing it backwards (<code>num = numerator;</code>) copies the default 0 into the parameter, which then disappears. <i>(#16)</i></p>
<h3>Several constructors = overloading</h3>
<p>A class can have many constructors as long as their <b>parameter lists</b> are different (number, types or order). That lets people make objects with as much or as little information as they have. <i>(#4)</i></p>
{code(RATIONAL)}
{code('Rational a = new Rational();       // 0/1   no-parameter constructor\nRational b = new Rational(5);      // 5/1   one int\nRational c = new Rational(3, 4);   // 3/4   two ints\nRational d = new Rational(3.0, 4.0);  // compile error: no constructor takes doubles')}
<p>Java picks the constructor whose parameters match the arguments you pass. A <code>double</code> can't be squeezed into an <code>int</code> parameter automatically, so <code>new Rational(3.0, 4.0)</code> doesn't compile. <i>(#17)</i> The other direction is fine: an int argument can go into a double parameter.</p>
{box("trap", "The free constructor disappears", "If you write no constructors at all, Java gives you a no-parameter one that leaves everything at 0, 0.0, false or null. As soon as you write any constructor, that free one is gone. So if a class only has <code>Dog(String name)</code>, then <code>new Dog()</code> is a compile error.")}''',
 pill=("e", "Packet 1, 4, 12, 16, 17"), sub="How objects get their starting values.")

ENCAP = topic("encap-cc3", "private, encapsulation and scope", f'''
<p>Instance variables are declared <code>private</code> so only the class's own code can touch them. Everyone else has to go through the public methods. That's called <b>encapsulation</b>. <i>(#2)</i></p>
<h3>Why bother?</h3>
<ul><li><b>The class can protect its own data.</b> <code>Movie</code> forces every year through <code>setReleaseYear</code>, which turns anything before 1890 into 1890. If <code>releaseYear</code> were public, anyone could set it to −5.</li>
<li><b>You can change how it works later</b> without breaking every class that uses it, because they only ever call the methods.</li></ul>
<h3>What happens if another class tries? <i>(#3)</i></h3>
<p>A <b>compile error</b>. The program won't even run. Java's message is <code>releaseYear has private access in Movie</code>. The fix is to call a public method like <code>m.getReleaseYear()</code>.</p>
<h3>Reading a header <i>(#10)</i></h3>
{code('public    int    getX   ()\n//  |       |       |     |\n// who can  what it  name  parameters\n// call it  returns')}
<p>"Used in a class other than Example" means <code>public</code>. "Return the value of x" means the return type is x's type, <code>int</code>. A <code>void</code> method returns nothing, so it can't be a getter.</p>
<h3>Scope: where a variable exists <i>(#11)</i></h3>
<p>A variable only exists inside the curly braces where it was declared.</p>
<ul><li><b>Instance variables</b> (declared in the class, outside every method) work in every method of the class.</li>
<li><b>Parameters and local variables</b> only exist inside their own method, and vanish when it ends.</li></ul>
<p>In the <code>Cat</code> class, <code>a</code> is the constructor's parameter. Once the constructor finishes, <code>a</code> is gone, so <code>getAge</code> can't <code>return a;</code>. It has to return the instance variable <code>age</code>.</p>''',
 pill=("e", "Packet 2, 3, 10, 11"), sub="Keeping data safe, and where variables live.")

METHODS = topic("methods-cc3", "Accessors, mutators and toString", f'''
<div class="grid2"><div class="mini"><h4>Accessor (getter)</h4><p>Returns information and doesn't change anything. Has a real return type and a <code>return</code> statement.<br><code>public int getReleaseYear()</code></p></div>
<div class="mini"><h4>Mutator (setter)</h4><p>Changes an instance variable, usually from a parameter. Usually <code>void</code>.<br><code>public void setReleaseYear(int y)</code></p></div></div>
<h3>Calling them from another class <i>(#13, #22)</i></h3>
{code('Circle c = new Circle(3);         // make the object\nSystem.out.println(c.getArea());  // accessor: use or print what it returns\nc.setRadius(4);                   // mutator: a statement by itself\nSystem.out.println(c.getRadius());')}
<p>Getters don't take arguments (<code>m.getReleaseYear(2024)</code> doesn't compile). A setter <i>changes</i> the year and returns nothing, so <code>m.setReleaseYear(2024)</code> can't give you 2024 back. And <code>m.releaseYear</code> is private, so that's a compile error outside the class.</p>
<h3>toString <i>(#14)</i></h3>
<p>When you print an object or join it to a String, Java calls its <code>toString()</code> automatically and uses whatever it returns. If a class has no toString, you get something like <code>Movie@1b6d3586</code> (class name, @, a hash code).</p>
<p>Movie's toString is <code>title + "\\n\\t" + director + "\\n\\t" + releaseYear</code>. <code>\\n</code> starts a new line and <code>\\t</code> is a tab, so it prints:</p>
{outbox("Wicked" + NL + "    Jon Chu" + NL + "    2024")}
{box("trap", "Print vs return", "A method that's supposed to <i>return</i> something must use <code>return</code>. Printing the value inside the method instead is a different thing: the caller gets nothing back, and on the FRQ you lose the return point.")}''',
 pill=("e", "Packet 13, 14, 21, 22"), sub="Getting information out and changing it, the encapsulated way.")

mem_eq = {"type": "memory", "frames": [
  {"note": "Movie m1 = new Movie(\"Fellowship…\", \"Peter Jackson\", 2001);", "vars": [["m1", "Movie", "@a"]], "objs": [["a", "Movie", [["title", '"Fellowship…"'], ["director", '"Peter Jackson"'], ["releaseYear", 2001]]]]},
  {"note": "Movie m2 = new Movie(…same values…);  a second new means a second object. Same data, different place in memory.", "vars": [["m1", "Movie", "@a"], ["m2", "Movie", "@b"]], "objs": [["a", "Movie", [["title", '"Fellowship…"'], ["director", '"Peter Jackson"'], ["releaseYear", 2001]]], ["b", "Movie", [["title", '"Fellowship…"'], ["director", '"Peter Jackson"'], ["releaseYear", 2001]]]]},
  {"note": "m1 == m2 compares the arrows: they point to different objects, so false. m1.equals(m2) compares the data inside, so true.", "vars": [["m1", "Movie", "@a"], ["m2", "Movie", "@b"], ["m1 == m2", "boolean", "false"], ["m1.equals(m2)", "boolean", "true"]], "objs": [["a", "Movie", [["title", '"Fellowship…"'], ["director", '"Peter Jackson"'], ["releaseYear", 2001]]], ["b", "Movie", [["title", '"Fellowship…"'], ["director", '"Peter Jackson"'], ["releaseYear", 2001]]]]}]}
EQUALS = topic("equals-cc3", "== vs equals", f'''
<p>A variable that holds an object doesn't hold the object itself. It holds a <b>reference</b>, an arrow to where the object lives.</p>
<div class="grid2"><div class="mini"><h4>==</h4><p>Asks "are these the <b>same object</b>?" It compares the arrows.</p></div>
<div class="mini"><h4>.equals(…)</h4><p>Asks "do these have the <b>same data</b>?" It runs the class's own equals method.</p></div></div>
{anim(mem_eq, "Packet #15: two objects with identical data")}
<p>Every <code>new</code> makes a brand new object, so two <code>new</code> calls are never <code>==</code>, even with identical data. That's why #15 prints <code>not equal, equal</code>.</p>
<h3>Writing an equals method <i>(#20)</i></h3>
<p>Inside the class, you're allowed to read <b>another object's</b> private variables, as long as it's the same class. <code>private</code> means "private to this class," not "private to this one object." So both of these work in <code>Game</code>:</p>
{code('return this.score == G.score;        // I: reads G\'s private score directly. Legal inside Game.\nreturn this.score == G.getScore();   // II: uses the accessor. Also fine.')}
<p><code>this.G</code> doesn't exist (G is a parameter, not an instance variable), and <code>this.score == this.getScore()</code> compares the object with itself, so it's always true.</p>
{box("tip", "Strings are objects too", "The same rule is why you compare Strings with <code>.equals</code>, never <code>==</code>. Movie's equals does <code>this.title.equals(other.title)</code> for that reason, but <code>this.releaseYear == other.releaseYear</code> for the int.")}''',
 pill=("m", "Packet 15, 20"), sub="Same object or same data?")

T19 = Tr("""private static int x = 80;
public static void doSomething()
{
    x = x + 10;
    System.out.print(x + " ");
}
public static void doSomething(int y)
{
    x = x + y;
    System.out.print(x);
}

Example.doSomething();
Example.doSomething(8);""", title="Packet #19: one shared static x")
T19.s(1, **{"Example.x": 80}).s(13).s(2).s(4, **{"Example.x": 90}).s(5, out="90 ").s(6).s(14).s(7, y=8).s(9, **{"Example.x": 98}).s(10, out="98").s(11)
T19.drop("y"); T19.s(14)
jcheck("Example.doSomething();\nExample.doSomething(8);", "90 98", cls=EXAMPLE19.replace("public class", "class"))
COUNT = '''class Ticket
{
    private static int sold = 0;   // one copy, shared by every Ticket
    private int seat;              // every Ticket has its own

    public Ticket()
    {
        sold++;
        seat = sold;
    }

    public int getSeat() { return seat; }
    public static int getSold() { return sold; }
}'''
jcheck('Ticket a = new Ticket();\nTicket b = new Ticket();\nTicket c = new Ticket();\nSystem.out.println(a.getSeat() + " " + c.getSeat() + " " + Ticket.getSold());', "1 3 3", cls=COUNT)
TICKET_L = '''class Ticket
{
    [[private static int sold = 0;|tsv]]
    [[private int seat;|tiv]]

    public Ticket()
    {
        [[sold++;|tct]]
        [[seat = sold;|tst]]
    }

    [[public int getSeat()|tgs]] { return seat; }
    [[public static int getSold()|tsm]] { return sold; }
}'''
jcheck('Ticket a = new Ticket();\nTicket b = new Ticket();\nTicket c = new Ticket();\nSystem.out.println(a.getSeat() + " " + c.getSeat() + " " + Ticket.getSold());', "1 3 3", cls=astrip(TICKET_L))
GT = "static vs instance"
TICKET_ANA = labeled(TICKET_L, {
 "tsv": ("static variable", "One copy shared by every Ticket, stored with the class. It can start with a value right where it's declared.", "mod", GT),
 "tiv": ("instance variable", "Every Ticket gets its own seat.", "name", GT),
 "tct": ("counting objects", "The constructor runs once per new Ticket, so the shared counter goes up every time one is made.", "stmt", GT),
 "tst": ("instance = static", "Each ticket copies the current count, so the 1st gets seat 1, the 3rd gets seat 3.", "stmt", GT),
 "tgs": ("instance method", "Needs an object: <code>a.getSeat()</code>. It can use both seat and sold.", "name", GT),
 "tsm": ("static method", "No object needed: <code>Ticket.getSold()</code>. It can use sold but not seat or this, because there's no particular ticket.", "mod", GT),
}, "Ticket: static and instance side by side, labeled")
STATIC = topic("static-cc3", "static vs instance", f'''
<div class="grid2"><div class="mini"><h4>Instance variable</h4><p>Every object gets <b>its own copy</b>. Changing one object's doesn't touch the others. <i>(#9a, #9b)</i></p></div>
<div class="mini"><h4>static (class) variable</h4><p>There's <b>one copy for the whole class</b>, stored in one shared place. If any object changes it, everyone sees the new value. <i>(#9c, #9d)</i></p></div></div>
{TICKET_ANA}
{code('Ticket a = new Ticket();\nTicket b = new Ticket();\nTicket c = new Ticket();\nSystem.out.println(a.getSeat() + " " + c.getSeat() + " " + Ticket.getSold());')}
{outbox("1 3 3")}
<p>The classic use of a static variable is a counter of how many objects have been made: the constructor adds 1 to it every time.</p>
<h3>static methods <i>(#9e)</i></h3>
<ul><li>Called with the <b>class name</b>: <code>Ticket.getSold()</code>, <code>Math.sqrt(9)</code>. No object needed.</li>
<li>They <b>can't</b> use instance variables or <code>this</code>, because there's no particular object to read them from. Using one is a compile error.</li>
<li>They <b>can</b> use static variables and call other static methods.</li></ul>
<h3>Tracing #19</h3>
{anim(T19.spec(), "Step through: both calls change the same x")}
<p>Both methods change the same shared <code>x</code>. The first adds 10 and prints <code>90 </code> (with a space). The second adds 8 to the new value, 90, and prints <code>98</code>. Answer: <code>90 98</code>. The two methods have the same name but different parameters, so that's overloading too.</p>''',
 pill=("m", "Packet 9a–e, 19"), sub="One shared copy vs one copy per object.")

T18 = Tr("""public static void modify(int a, int b)
{
    a++;
    b++;
    System.out.println(a + " " + b);
}

int x = 7;
int y = 5;
modify(x, y);
System.out.println(x + " " + y);""", title="Packet #18: a and b are copies")
T18.s(8, x=7).s(9, y=5).s(10).s(1, a=7, b=5).s(3, a=8).s(4, b=6).s(5, out="8 6\n").s(6)
T18.drop("a", "b"); T18.s(11, out="7 5")
jcheck("int x = 7;\nint y = 5;\nmodify(x, y);\nSystem.out.println(x + \" \" + y);", "8 6 7 5", pre="public static void modify(int a, int b) { a++; b++; System.out.println(a + \" \" + b); }")
GROW = '''public static void grow(Circle c, int r)
{
    c.setRadius(c.getRadius() + 1);   // changes the shared object
    r = 100;                          // changes only the copy
    c = new Circle(50);               // points the copy somewhere else
}'''
jcheck("Circle k = new Circle(2);\nint n = 7;\ngrow(k, n);\nSystem.out.println(k.getRadius() + \" \" + n);", "3 7", cls=CIRCLE_NP, pre=GROW)
mem_pass = {"type": "memory", "frames": [
  {"note": "Before the call: k refers to a Circle with radius 2, and n is 7.", "vars": [["k", "Circle", "@a"], ["n", "int", 7]], "objs": [["a", "Circle", [["radius", 2]]]]},
  {"note": "grow(k, n): c gets a copy of the arrow (same object), r gets a copy of 7.", "vars": [["k", "Circle", "@a"], ["n", "int", 7], ["c", "Circle", "@a"], ["r", "int", 7]], "objs": [["a", "Circle", [["radius", 2]]]]},
  {"note": "c.setRadius(…) changes the shared object. k will see radius 3.", "vars": [["k", "Circle", "@a"], ["n", "int", 7], ["c", "Circle", "@a"], ["r", "int", 7]], "objs": [["a", "Circle", [["radius", 3]]]]},
  {"note": "r = 100 changes only the copy. n is still 7.", "vars": [["k", "Circle", "@a"], ["n", "int", 7], ["c", "Circle", "@a"], ["r", "int", 100]], "objs": [["a", "Circle", [["radius", 3]]]]},
  {"note": "c = new Circle(50) only moves the copy's arrow. k still points at the first object.", "vars": [["k", "Circle", "@a"], ["n", "int", 7], ["c", "Circle", "@b"], ["r", "int", 100]], "objs": [["a", "Circle", [["radius", 3]]], ["b", "Circle", [["radius", 50]]]]},
  {"note": "The method ends: c and r disappear. Printing k.getRadius() + \" \" + n gives 3 7.", "vars": [["k", "Circle", "@a"], ["n", "int", 7]], "objs": [["a", "Circle", [["radius", 3]]]]}]}
PASS = topic("pass-cc3", "Passing parameters: always a copy", f'''
<p>Java always passes a <b>copy</b> of whatever is in the variable. What that copy means depends on the type:</p>
<div class="grid2"><div class="mini"><h4>Primitive (int, double, boolean)</h4><p>The method gets a copy of the <b>value</b>. Changing it inside the method does nothing to the caller's variable. <i>(#9g, #18)</i></p></div>
<div class="mini"><h4>Reference (any object)</h4><p>The method gets a copy of the <b>reference</b>, an arrow to the same object. It can change that object's data through methods, but pointing its copy at a new object doesn't affect the caller. <i>(#9h)</i></p></div></div>
{anim(T18.spec(), "Step through Packet #18")}
{outbox("8 6" + NL + "7 5")}
<p>Inside <code>modify</code>, <code>a</code> and <code>b</code> are copies of 7 and 5. They go up to 8 and 6 and get printed, then disappear. <code>x</code> and <code>y</code> were never touched, so the second line is <code>7 5</code>.</p>
<h3>With an object</h3>
{code(GROW)}
{anim(mem_pass, "What a method can and can't change about an object it's given")}
{box("trap", "Packet #9g and #9h are both false", "They swap the two ideas on purpose. Primitives pass a copy of the value. Objects pass a copy of the reference. Neither passes \"the actual\" thing.")}''',
 pill=("m", "Packet 9f–h, 18"), sub="What a method can and can't change.")

SHADOWC = '''public class Dog
{
    private String name;

    public Dog(String name)
    {
        name = name;          // does nothing: both mean the parameter
    }
}'''
FIXED = '''public Dog(String name)
{
    this.name = name;         // this.name = the instance variable
}'''
THIS = topic("this-cc3", "this and shadowing", f'''
<p><code>this</code> means "the object this code is running on." You mostly need it when a parameter has the <b>same name</b> as an instance variable.</p>
{code(SHADOWC)}
<p>When two variables share a name, the closer one (the parameter) wins. That's called <b>shadowing</b>. <code>name = name;</code> stores the parameter into itself, and the instance variable stays <code>null</code>.</p>
{code(FIXED)}
<p>Two fixes: write <code>this.name = name;</code>, or give the parameter a different name (<code>n</code>) like the packet's classes do. Both are fine on the AP exam.</p>
<p>You'll also see <code>this</code> in equals methods: <code>this.title.equals(other.title)</code> just makes it clear which object's title is which.</p>''',
 pill=("e", "Scope"), sub="Which variable a name refers to.")

DESIGN = topic("design-cc3", "Program design and its impact", f'''
<p>Packet #5–8 aren't about code. They test vocabulary from topics 3.1 and 3.2. Each one has a keyword that points to its answer.</p>
<div class="tblwrap"><table><tr><th>If the question says…</th><th>The answer is about…</th><th>Packet</th></tr>
<tr><td>"most appropriate design"</td><td>One class for one kind of thing. Instance variables with sensible types, plus the methods the description asks for.</td><td>#5</td></tr>
<tr><td>"system reliability"</td><td><b>Testing</b> before release, with lots of inputs including edge cases (leap years, invalid dates, 0, negatives).</td><td>#6</td></tr>
<tr><td>"impact", "consequences"</td><td>It helps its users <b>and</b> causes unintended harm to other people.</td><td>#7</td></tr>
<tr><td>"intellectual property", "library", "open source"</td><td>Reusing existing code legally, following its license.</td><td>#8</td></tr>
<tr><td>"privacy", "personal data"</td><td>Collecting only what's needed and protecting it.</td><td></td></tr></table></div>
<h3>How to design a class from a description <i>(#5)</i></h3>
<ol class="steps"><li><b>Nouns</b> that each object has become instance variables, with a type that fits: description → <code>String</code>, priority 1–5 → <code>int</code>, completed or not → <code>boolean</code>.</li>
<li><b>Verbs</b> become methods: view details, mark completed.</li>
<li>Don't split one thing into a class per field (B) or per action (D). Don't cram numbers and true/false values into one String (C), because you can't do math or comparisons on it.</li></ol>
{box("tip", "Throw out the extreme answers", "Wrong choices on these questions usually promise something no program can do, like \"eliminates the need to test\" or \"guarantees no runtime errors,\" or they break encapsulation (\"make all variables public\"). Cross those out first.")}''',
 pill=("e", "Packet 5–8"), sub="The non-code questions.")
CH.append(chapter("topics-ch-cc3", "Every Topic, Explained", "Topics", [CTOR, ENCAP, METHODS, EQUALS, STATIC, PASS, THIS, DESIGN]))

# ======================================================================= chapter 3: small things
TR = [
 ("A constructor with a return type isn't a constructor", "<code>public void Circle(int r)</code> is now an ordinary method that happens to be named Circle. <code>new Circle(5)</code> won't find a constructor that takes an int."),
 ("Re-declaring the variable in the constructor", "<code>int radius = r;</code> makes a new local variable that disappears when the constructor ends. The instance variable stays 0. Write <code>radius = r;</code>"),
 ("Shadowing", "<code>name = name;</code> does nothing when the parameter has the same name. Use <code>this.name = name;</code>"),
 ("Assignment backwards", "<code>r = radius;</code> in a constructor or setter copies the old value into the parameter. The instance variable is on the left."),
 ("private on a local variable", "<code>private int x = 5;</code> inside a method doesn't compile. Access modifiers only go on instance variables, methods, constructors and classes."),
 ("Scope", "Parameters and local variables vanish when their method ends. A getter can't return the constructor's parameter."),
 ("Default values", "Instance variables start at 0, 0.0, false or null if the constructor doesn't set them. Local variables have no default, and using one before you set it is a compile error."),
 ("Getters take no arguments", "<code>m.getReleaseYear(2024)</code> is a compile error, because the method has no parameter."),
 ("Return, don't print", "If the header has a return type, the method needs a <code>return</code> on every path. Printing isn't returning."),
 ("== on objects", "Compares references, not data. Two <code>new</code> objects are never <code>==</code>. Use equals for data (and always for Strings)."),
 ("Private is per class, not per object", "Inside Game's own code, <code>G.score</code> is legal even though score is private."),
 ("static can't see instance variables", "A static method has no object, so <code>this</code> and instance variables are off limits there."),
 ("Overloading is only about parameters", "Two methods with the same name and parameters but different return types won't compile."),
 ("Integer division", "<code>return (a + b) / 2;</code> with ints drops the decimal, even if the method returns double. Use <code>/ 2.0</code>."),
 ("No free constructor once you write one", "Write any constructor and Java stops giving you the empty one. Packet #23 and #24 ask for both a default and a parameter constructor for that reason."),
 ("print vs println", "In #19 the first method uses <code>print(x + \" \")</code>, so both numbers end up on one line with a space. In #18 <code>println</code> puts them on separate lines. Answer choices often differ only in that.")]
TRAPS = '<ol class="trap-list">' + "".join(f"<li><b>{t}.</b> {d}</li>" for t, d in TR) + "</ol>"
CH.append(chapter("traps-ch-cc3", "The Small Things That Get Missed", "Traps", [
    topic("traps-cc3", "16 details that cost points", TRAPS + box("tip", "Use this as a checklist", "Before you hand in any class you wrote (packet, test or FRQ), run down this list. Most lost points come from the first six."),
          sub="Each of these shows up on tests and FRQs.")]))

# ======================================================================= chapter 4: MCQ faster
MCQ = f'''<p>You get 90 minutes for 42 questions, about 2 minutes each. The fastest students aren't faster at tracing. They spend the first few seconds deciding <b>what kind</b> of question it is, then use the recipe for that kind.</p>
<div class="tblwrap"><table><tr><th>Question type</th><th>Recipe</th><th>Packet</th></tr>
<tr><td>"Which header…"</td><td>Check 3 things in order: <b>public or private</b> (who calls it?), <b>return type</b> (what comes back? void if nothing), <b>parameters</b> (what does it need?). Usually only one choice gets all three.</td><td>#10, #12</td></tr>
<tr><td>"What is printed…"</td><td>Make a mini trace table: one column per variable, one row per line. Track static variables as a single box. Watch <code>print</code> vs <code>println</code>.</td><td>#18, #19</td></tr>
<tr><td>"Why doesn't it work…" / "which causes an error"</td><td>Look for these in order: a private variable used outside its class, a variable out of scope, a return type that doesn't match, a constructor call with the wrong number or types of arguments.</td><td>#11, #17</td></tr>
<tr><td>"Which code could replace /* missing code */"</td><td>Plug each choice in mentally and ask: does it compile? Does it do what the comment says?</td><td>#16</td></tr>
<tr><td>I / II / III</td><td>Judge one statement at a time and cross out answer choices as you go. You often know the answer after two statements.</td><td>#20</td></tr>
<tr><td>Design and ethics</td><td>Find the keyword (reliability, impact, intellectual property) and match it. Cross out absolutes.</td><td>#5–8</td></tr></table></div>
<h3>Read the answers before you trace</h3>
<p>The choices tell you what to look at. In #19 the choices are <code>90 98</code>, <code>90 88</code>, <code>90 8</code> and <code>80 98</code>. Three start with 90, so the first call clearly adds 10. The only real question is whether the second call adds 8 to 90 or to 80, and that's the whole trick: <code>x</code> is static, so it's 90.</p>
<h3>Spot the trap in the choices</h3>
<ul><li>If one choice is a weird-looking <b>Movie@…</b> or a <b>compile error</b>, ask whether the code really has a problem. It's either the answer or a planted distractor.</li>
<li>If two choices differ only by <b>line breaks</b> (#18 A vs D), check <code>print</code> vs <code>println</code> and whether the original variables changed.</li>
<li>For pass-by-value questions, the choice where the caller's primitive <b>didn't change</b> is almost always right.</li></ul>
{box("tip", "Don't trace what you don't need", "If every choice agrees on part of the output, skip tracing that part. If a question is taking over 3 minutes, mark it, guess, and come back. There's no penalty for guessing.")}'''
CH.append(chapter("mcq-ch-cc3", "How to Do the MCQ Faster", "MCQ speed", [topic("mcq-cc3", "A recipe for each kind of question", MCQ, sub="Recognize the type, then run its recipe.")]))

# ======================================================================= chapter 5: FRQ 2
ARC = '''public class ArcadeCard
{
    private int credits;
    private int gamesPlayed;

    public ArcadeCard(int startCredits)
    {
        credits = startCredits;
        gamesPlayed = 0;
    }

    public boolean play(int cost)
    {
        if (cost <= credits)
        {
            credits -= cost;
            gamesPlayed++;
            if (gamesPlayed % 5 == 0)
            {
                credits++;
            }
            return true;
        }
        return false;
    }

    public int getCredits()
    {
        return credits;
    }
}'''
jcheck('ArcadeCard card = new ArcadeCard(12);\nSystem.out.println(card.play(3) + " " + card.play(10) + " " + card.play(3) + " " + card.getCredits());\ncard.play(1); card.play(1); card.play(1);\nSystem.out.println(card.getCredits());',
       "true false true 6 4", cls=ARC.replace("public class", "class"))
ROWS = [("ArcadeCard card = new ArcadeCard(12);", "", "The card starts with 12 credits."),
        ("card.play(3)", "true", "A game costs 3. 9 credits left, 1 game played."),
        ("card.play(10)", "false", "Not enough credits. Nothing changes."),
        ("card.play(3)", "true", "6 credits left, 2 games played."),
        ("card.getCredits()", "6", ""),
        ("card.play(1)", "true", "5 left, 3 games."),
        ("card.play(1)", "true", "4 left, 4 games."),
        ("card.play(1)", "true", "3 left, 5 games. Every 5th game earns 1 bonus credit, so 4."),
        ("card.getCredits()", "4", "")]
TABLE = '<div class="tblwrap"><table><tr><th>Statement</th><th>Value returned (blank if none)</th><th>Explanation</th></tr>' + "".join(f"<tr><td><code>{esc(a)}</code></td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in ROWS) + "</table></div>"
SKEL = '''public class ________                  // from the  new ____(...)  row
{
    private ____ ____;                  // everything it must remember between calls
    private ____ ____;

    public ________(____ ____)          // same parameters as the  new  row
    {
        ____ = ____;                    // set EVERY instance variable
        ____ = ____;
    }

    public ____ methodName(____ ____)   // return type from the "value returned" column
    {
        // the logic from the explanation column
        return ____;                    // return, don't print
    }
}'''
FRQ_HOW = f'''<p>FRQ 2 gives you a short scenario and a <b>table of example calls</b>, then asks you to write the complete class. There's no starter code. Budget about 20–22 minutes.</p>
<h3>How it's graded</h3>
<p>The 2026 question was a <code>Bottle</code> class worth <b>7 points</b>, and the points lined up like this:</p>
<ol class="steps"><li><b>Class header</b>: <code>public class Bottle</code>. No <code>()</code> after the name.</li>
<li><b>Private instance variables</b> for everything it has to remember. None of them static, none declared inside the constructor.</li>
<li><b>Constructor header</b>: right name and parameter type, no return type.</li>
<li><b>Constructor sets the instance variables</b> from the parameter.</li>
<li><b>Method header</b>: public, right name, right return and parameter types.</li>
<li><b>The algorithm</b>: the method updates the instance variables correctly, handling every case (Bottle had a "refill when it drops below 25%" case).</li>
<li><b>Returns</b> the result instead of printing it.</li></ol>
<p>Notice that 5 of the 7 points are just <b>structure</b>. You can earn most of the question even if the logic gets messy.</p>
<h3>Turn the table into code</h3>
<ul><li>The row with <code>new ____(…)</code> gives you the <b>class name</b> and the <b>constructor's parameters</b>.</li>
<li>Every other row is a <b>method call</b>. Its "value returned" column gives the return type: blank means <code>void</code>, true/false means <code>boolean</code>, whole numbers mean <code>int</code>, decimals mean <code>double</code>, text means <code>String</code>.</li>
<li>Anything the class must <b>remember between calls</b> becomes a private instance variable, <b>even if it never appears as a parameter</b>. This is the part people miss.</li></ul>
{code(SKEL)}
<h3>Worked example</h3>
<p>An <code>ArcadeCard</code> holds credits. <code>play(cost)</code> spends credits on a game if there are enough, and returns whether the game was played. Every fifth game played earns one bonus credit. <code>getCredits()</code> returns the credits left.</p>
{TABLE}
<ol class="steps"><li><b>Header.</b> <code>new ArcadeCard(12)</code> → <code>public class ArcadeCard</code>, and the constructor takes one int.</li>
<li><b>What does it remember?</b> The credits, obviously. But "every fifth game" means it also has to <b>count games</b>, so it needs <code>gamesPlayed</code>, even though no method takes it as a parameter.</li>
<li><b>Constructor.</b> Set <i>both</i> variables: credits from the parameter, gamesPlayed to 0.</li>
<li><b>Method headers.</b> <code>play</code> returns true/false and takes a cost: <code>public boolean play(int cost)</code>. <code>getCredits</code> returns 6: <code>public int getCredits()</code>.</li>
<li><b>Logic.</b> If there's enough: subtract, count the game, check for the bonus, return true. Otherwise return false and change nothing.</li></ol>
{ans("The finished class", code(ARC) + "<p>Check it against the table: 12 → 9 → (rejected) → 6 → 5 → 4 → 3, plus the bonus on game 5 → 4. ✓</p>", tag="Solution")}
<h3>What does and doesn't cost points</h3>
<div class="grid2"><div class="mini"><h4>Loses points</h4><p><code>public class ArcadeCard()</code> with parentheses · instance variables missing <code>private</code> or marked static · declaring them inside the constructor · <code>void</code> on the constructor · printing instead of returning · not updating the instance variable · skipping a case from the table.</p></div>
<div class="mini"><h4>Usually forgiven</h4><p>A missing semicolon or brace when the meaning is clear · small spelling or capitalization slips that aren't ambiguous · <code>length</code> vs <code>size()</code> mixups · extra code that doesn't change the result. Still write <code>public</code> on the class and constructor. It costs nothing.</p></div></div>
{box("tip", "Check your class against the table", "When you finish, run every row of the table through your code by hand. If your numbers match theirs, you have the logic point.")}'''
CH.append(chapter("frq-ch-cc3", "FRQ 2: Class Design", "FRQ", [topic("frq-how-cc3", "How to write a class for the free response", FRQ_HOW, sub="Read the table, build the skeleton, then fill in the logic.")]))

# ======================================================================= chapter 6: the packet
SA = f'''
{pq(1, "What is the purpose of a constructor in a class?")}
{ans("#1", "<p>A constructor runs when an object is made with <code>new</code>. It sets up the new object by giving its instance variables their starting values.</p>" + write("It sets up a new object when you use new by giving the instance variables their starting values."))}
{pq(2, "Why are instance variables typically declared as private?")}
{ans("#2", "<p>Encapsulation. Other classes can't change the data directly, so they have to use the class's methods, and those methods can check the values first (like setReleaseYear not allowing years before 1890). It also lets you change how the class stores things later without breaking other code.</p>" + write("So other classes can't mess with the data directly. They have to go through methods that can check the values first (encapsulation)."))}
{pq(3, "What happens if you try to access a private variable from outside the class?")}
{ans("#3", "<p>You get a compile error (\"has private access\"), so the program won't run. You have to use a public accessor or mutator instead.</p>" + write("It's a compile error, so the program won't run. You have to use a getter or setter instead."))}
{pq(4, "Why do we create multiple constructors for the same class?")}
{ans("#4", "<p>So objects can be made with different starting information. That's overloading: same name, different parameter lists. Rational has one for no info (0/1), one for a whole number (n/1), and one for a full fraction.</p>" + write("So you can make objects different ways, with more or less starting info. Like Rational(), Rational(n) and Rational(num, den)."))}'''

P = []
def pk(n, text, opts, a, x, t="e", **kw): P.append(q(f"<b>Packet #{n}.</b> {text}", opts, a, x, t=t, **kw))
pk(5, "A Task class needs a description, a priority from 1 to 5, and whether it's completed. Users view a task and mark it completed. Most appropriate design?",
   O("A Task class with a String description, an int priority and a boolean completion status, plus methods to display the details and update the status",
     "Description, Priority and Status classes, each with one attribute and a display method",
     "A TaskList class with one String combining the description, priority and status",
     "DisplayTask and CompleteTask classes, where DisplayTask stores the attributes and CompleteTask changes them"), 0,
   "(A). One class per kind of thing, with types that fit the data and methods for the actions. B splits one task into three classes, C stuffs numbers and true/false into a String you can't compute with, and D splits the data from the actions that change it.")
pk(6, "A developer wants to maximize the reliability of a date/time library before others use it. Best action?",
   O("Publish an API specification listing all method headers and return types first",
     "Test the methods thoroughly on a wide range of inputs, including edge cases like leap years and invalid dates, before release",
     "Make all instance variables public so others can inspect and debug them",
     "Provide a forum for feature requests after publishing"), 1,
   "(B). Reliability means it works correctly, and you get that by testing, especially edge cases. A is documentation, C breaks encapsulation, and D happens after release.")
pk(7, "An app sends drivers down quiet residential streets to dodge highway traffic. Neighborhoods end up with heavy traffic, noise and danger for pedestrians. Best description of the impact?",
   O("Poor system reliability because it fails to find the fastest route", "Runtime errors caused by insufficient encapsulation",
     "Intellectual property concerns because its routing algorithm is proprietary",
     "It provides a useful service to users while creating unintended negative consequences for local communities"), 3,
   "(D). The app works as designed (so not A or B), and nothing about ownership is involved (not C). It helps users and harms people who aren't using it: an unintended consequence.")
pk(8, "An engineer uses an open-source sorting library in a commercial app instead of writing one. Primary advantage?",
   O("It eliminates the need to test the app before release", "It reuses an already implemented solution while minimizing intellectual property concerns",
     "It removes the need for abstraction or encapsulation elsewhere", "It guarantees the app never has runtime errors"), 1,
   "(B). Reusing tested code saves time, and an open-source license spells out how you're allowed to use it. Every other choice claims something absolute that no library can promise.")
pk(10, "In class Example with <code>private int x;</code>, which header correctly returns x so it can be used in a class other than Example?",
   Oc("private int getX()", "private void getX()", "public int getX()", "public void getX()"), 2,
   "(C). Another class has to call it, so it's public. It hands back an int, so the return type is int. A void method can't return a value.")
CAT = '''class Cat
{
    private int age;

    public Cat(int a)
    {
        age = a;
    }

    public int getAge()
    {
        return a;
    }
}'''
pk(11, "The getAge method doesn't work as intended. Why?" + code(CAT),
   O("The return type of getAge should be void", "getAge should have at least one parameter", "getAge should be declared private",
     "The instance variable age should be returned instead of a"), 3,
   "(D). <code>a</code> is the constructor's parameter, and it stops existing when the constructor ends, so <code>return a;</code> is a compile error (cannot find symbol). The method should return the instance variable <code>age</code>.",
   run="", cls=CAT, err="compile")
pk(12, "Movie's constructor header is missing (the body sets title, director and calls setReleaseYear(y)). Best header?",
   Oc("private Movie newMovie(String t, String d, int y)", "private Movie(String t, String d, int y)", "Movie(String t, String d, int y)", "public Movie(String t, String d, int y)"), 3,
   "(D). A constructor has the class's exact name, no return type, and is public so other classes can create Movies. A has a return type and the wrong name. B is private, so no other class could make a Movie. C compiles but is missing public, so D is the best header.",
   run='Movie m = new Movie("A", "B", 2000);\nSystem.out.println(m.getReleaseYear());', cls=MOVIE_NP, exp="2000")
pk(13, "A Movie with releaseYear 2024 is referenced by m in another class. Which call returns 2024?",
   Oc("m.getReleaseYear()", "m.getReleaseYear(2024)", "m.releaseYear", "m.setReleaseYear(2024)"), 0,
   "(A). The getter takes no arguments, so B doesn't compile. C is private, so it's a compile error outside Movie. D is a void setter, so it changes the year and returns nothing.",
   run='Movie m = new Movie("W", "J", 2024);\nSystem.out.println(m.getReleaseYear());', cls=MOVIE_NP, exp="2024")
pk(14, "What appears when this runs?" + code('Movie m = new Movie("Wicked", "Jon Chu", 2024);\nSystem.out.println(m);'),
   O('"Wicked", "Jon Chu" and "2024", each on a new line, with the second two indented', '"Movie@" followed by a memory address', 'All three values on the same line', 'The letter "m" only'), 0,
   "(A). Printing an object calls its toString. Movie's toString puts <code>\\n</code> (new line) and <code>\\t</code> (tab) before the director and the year. You'd only see Movie@… if there were no toString.",
   t="m", run='Movie m = new Movie("Wicked", "Jon Chu", 2024);\nSystem.out.println(m);', cls=MOVIE_NP, exp="Wicked\n\tJon Chu\n\t2024")
pk(15, "What is printed?" + code('Movie m1 = new Movie("Fellowship of the Ring", "Peter Jackson", 2001);\nMovie m2 = new Movie("Fellowship of the Ring", "Peter Jackson", 2001);\n\nif (m1 == m2)\n    System.out.print("equal, ");\nelse\n    System.out.print("not equal, ");\n\nif (m1.equals(m2))\n    System.out.print("equal");\nelse\n    System.out.print("not equal");'),
   O("equal, not equal", "equal, equal", "not equal, not equal", "not equal, equal"), 3,
   "(D). Two <code>new</code> calls make two different objects, so <code>==</code> (same object?) is false. Movie's equals compares the title, director and year, which all match, so it's true.",
   t="m", run='Movie m1 = new Movie("Fellowship of the Ring", "Peter Jackson", 2001);\nMovie m2 = new Movie("Fellowship of the Ring", "Peter Jackson", 2001);\nif (m1 == m2) System.out.print("equal, "); else System.out.print("not equal, ");\nif (m1.equals(m2)) System.out.print("equal"); else System.out.print("not equal");', cls=MOVIE_NP)
pk(16, "Which body correctly implements <code>public Rational(int num, int den)</code>?",
   [code("num = numerator;\nden = denominator;"), code("private num = numerator;\nprivate den = denominator;"), code("numerator = num;\ndenominator = den;"), code("private numerator = num;\nprivate denominator = den;")], 2,
   "(C). The instance variable goes on the left and gets the parameter's value. A is backwards: it overwrites the parameters and leaves the fraction at 0/0. B and D put <code>private</code> on statements inside a method, which doesn't compile.",
   run='System.out.println(new Rational(3, 4));', cls=RATIONAL, exp="3/4")
pk(17, "Using the Rational class, which statement causes an error?",
   Oc("Rational r1 = new Rational();", "Rational r3 = new Rational(0);", "Rational r4 = new Rational(3, 4);", "Rational r5 = new Rational(3.0, 4.0);"), 3,
   "(D). Every constructor takes ints. A double can't go into an int parameter without a cast, so no constructor matches and it's a compile error.",
   run="Rational r5 = new Rational(3.0, 4.0);", cls=RATIONAL, err="compile")
pk(18, "What is the output?" + code("public static void modify(int a, int b)\n{\n    a++;\n    b++;\n    System.out.println(a + \" \" + b);\n}") + code('int x = 7;\nint y = 5;\nmodify(x, y);\nSystem.out.println(x + " " + y);'),
   ["8 6<br>7 5", "6 8<br>5 7", "7 5<br>8 6", "8 6<br>8 6"], 0,
   "(A). a and b are copies of 7 and 5, so the method prints 8 6. x and y never change, so the next line prints 7 5. The Passing parameters section has a step-by-step animation of it.",
   t="m", run="int x = 7;\nint y = 5;\nmodify(x, y);\nSystem.out.println(x + \" \" + y);", pre="public static void modify(int a, int b) { a++; b++; System.out.println(a + \" \" + b); }", exp="8 6 7 5")
pk(19, "What is displayed?" + code(EXAMPLE19) + code("Example.doSomething();\nExample.doSomething(8);"),
   O("90 98", "90 88", "90 8", "80 98"), 0,
   "(A). x is static, so both methods change the same x. 80 + 10 = 90, printed with a space. Then 90 + 8 = 98. The static section has a step-by-step animation.",
   t="m", run="Example.doSomething();\nExample.doSomething(8);", cls=EXAMPLE19.replace("public class", "class"))
pk(20, "Game has <code>private int score;</code> and accessors (not shown). Which can replace the missing code in <code>public boolean equals(Game G)</code>?" +
   code("I.   return this.score == G.score;\nII.  return this.score == G.getScore();\nIII. return this.score == this.G;\nIV.  return this.score == this.getScore();"),
   O("II only", "I and II only", "II and IV only", "I and IV only"), 1,
   "(B). I works because code inside Game can read another Game's private score. II uses the accessor. III doesn't compile: G is a parameter, not an instance variable. IV compares the object's score with itself, so it's always true.", t="m")

TF = []
def tf(letter, text, truth, x): TF.append(q(f"<b>Packet #9{letter}.</b> {text}", ["True", "False"], 0 if truth else 1, x, t="e" if letter in "abcdef" else "m"))
tf("a", "An instance variable is tied to a specific instance of the class.", True, "True. Each object has its own copy.")
tf("b", "An instance variable is shared among objects of the same class.", False, "False. <b>Fix:</b> \"A <i>static</i> variable is shared among objects of the same class.\" Or: \"An instance variable is <i>not</i> shared; each object has its own.\"")
tf("c", "Static variables store values for class variables in a common memory location.", True, "True. Static variables are also called class variables. There's one copy, in one shared place.")
tf("d", "If one object changes the value of a static variable, it is just that object's static variable that is affected.", False, "False. <b>Fix:</b> \"If one object changes a static variable, the change is seen by <i>all</i> objects of the class.\"")
tf("e", "Static methods need an instance of the class to be called.", False, "False. <b>Fix:</b> \"Static methods do <i>not</i> need an instance. They're called with the class name, like Math.sqrt(4).\"")
tf("f", "The private visibility modifier makes methods and instance variables accessible only from within its own class.", True, "True.")
tf("g", "When passing a parameter of a primitive data type, the reference for the object is passed.", False, "False. <b>Fix:</b> \"When passing a primitive, a <i>copy of the value</i> is passed.\" Primitives aren't objects, so there's no reference.")
tf("h", "When passing a parameter of a reference data type, the actual value is passed.", False, "False. <b>Fix:</b> \"When passing a reference type, a <i>copy of the reference</i> (the object's address) is passed.\"")

BOOK = '''public class Book
{
    private String title;
    private int pages;
    private boolean checkedOut;

    // default constructor
    public Book()
    {
        title = "";
        pages = 0;
        checkedOut = false;
    }

    // parameter constructor
    public Book(String t, int p)
    {
        title = t;
        pages = p;
        checkedOut = false;
    }

    public String getTitle()
    {
        return title;
    }

    public int getPages()
    {
        return pages;
    }

    public void checkOut()
    {
        checkedOut = true;
    }

    public void returnBook()
    {
        checkedOut = false;
    }
}'''
RECT = '''public class Rectangle
{
    private int length;
    private int width;

    // default constructor
    public Rectangle()
    {
        length = 1;
        width = 1;
    }

    // parameter constructor
    public Rectangle(int l, int w)
    {
        length = l;
        width = w;
    }

    public int getLength()
    {
        return length;
    }

    public int getWidth()
    {
        return width;
    }

    public void setLength(int l)
    {
        length = l;
    }

    public void setWidth(int w)
    {
        width = w;
    }

    public boolean isSquare()
    {
        return length == width;
    }
}'''
jcheck('Book b = new Book("Dune", 412);\nb.checkOut(); b.returnBook();\nSystem.out.println(b.getTitle() + " " + b.getPages() + " " + new Book().getPages());', "Dune 412 0", cls=BOOK.replace("public class", "class"))
jcheck('Rectangle r = new Rectangle(4, 6);\nSystem.out.println(r.isSquare());\nr.setWidth(4);\nSystem.out.println(r.isSquare() + " " + new Rectangle().isSquare());', "false true true", cls=RECT.replace("public class", "class"))
BOOK_L = '''public class Book
{
    [[private String title;|b1]]
    [[private int pages;|b2]]
    [[private boolean checkedOut;|b3]]

    [[// default constructor|bc]]
    [[public Book()|b4]]
    {
        [[title = "";|b5]]
        pages = 0;
        checkedOut = false;
    }

    // parameter constructor
    [[public Book(String t, int p)|b6]]
    {
        title = t;
        pages = p;
        [[checkedOut = false;|b7]]
    }

    [[public String getTitle()|b8]]
    {
        return title;
    }

    [[public int getPages()|b9]]
    {
        return pages;
    }

    [[public void checkOut()|b10]]
    {
        [[checkedOut = true;|b11]]
    }

    [[public void returnBook()|b12]]
    {
        checkedOut = false;
    }
}'''
assert astrip(BOOK_L) == BOOK
GB = "UML to Java"
BOOK_ANA = labeled(BOOK_L, {
 "b1": ("from − title: String", "Minus means private. UML writes name: Type, and Java flips it to <code>private Type name;</code>", "name", GB),
 "b2": ("from − pages: int", "Same pattern: private, then the type, then the name.", "name", GB),
 "b3": ("from − checkedOut: boolean", "Whether the book is out right now. It's a boolean because it's yes or no.", "name", GB),
 "bc": ("comment", "Optional, but it makes it obvious to the grader which constructor is which.", "struct", GB),
 "b4": ("default constructor", "No parameters. It still has to set every instance variable to something sensible.", "mod", GB),
 "b5": ("empty String", "<code>\"\"</code> is a String with no letters. <code>\"Unknown\"</code> would be fine too.", "stmt", GB),
 "b6": ("parameter constructor", "Takes the information a new book needs: its title and page count.", "mod", GB),
 "b7": ("starting state", "A brand new book isn't checked out yet, so checkedOut starts false in both constructors.", "stmt", GB),
 "b8": ("from + getTitle(): String", "Plus means public. In UML the return type comes after the colon, so it becomes <code>public String getTitle()</code>.", "type", GB),
 "b9": ("from + getPages(): int", "Accessor: returns pages, changes nothing.", "type", GB),
 "b10": ("from + checkOut(): void", "void, so it returns nothing. The name says what it does.", "type", GB),
 "b11": ("the change", "Checking a book out sets checkedOut to true. returnBook sets it back to false.", "stmt", GB),
 "b12": ("from + returnBook(): void", "Not named return(), because <code>return</code> is a Java keyword.", "type", GB),
}, "#23 Book, every part matched to the UML")
RECT_L = '''public class Rectangle
{
    [[private int length;|r1]]
    private int width;

    // default constructor
    [[public Rectangle()|r2]]
    {
        length = 1;
        width = 1;
    }

    // parameter constructor
    [[public Rectangle(int l, int w)|r3]]
    {
        length = l;
        width = w;
    }

    [[public int getLength()|r4]]
    {
        return length;
    }

    public int getWidth()
    {
        return width;
    }

    [[public void setLength(int l)|r5]]
    {
        length = l;
    }

    public void setWidth(int w)
    {
        width = w;
    }

    [[public boolean isSquare()|r6]]
    {
        [[return length == width;|r7]]
    }
}'''
assert astrip(RECT_L) == RECT
GRc = "Rectangle"
RECT_ANA = labeled(RECT_L, {
 "r1": ("instance variables", "Two private ints. Doubles would also work.", "name", GRc),
 "r2": ("default constructor", "Picks a starting size. It just has to set both variables.", "mod", GRc),
 "r3": ("parameter constructor", "Takes a length and a width, in that order, and stores them.", "mod", GRc),
 "r4": ("accessors", "One getter per variable: getLength and getWidth.", "type", GRc),
 "r5": ("mutators", "One setter per variable: setLength and setWidth. void, with the new value as a parameter.", "type", GRc),
 "r6": ("isSquare header", "Returns true or false, so the return type is boolean. It needs no parameters because the rectangle already knows its own size.", "mod", GRc),
 "r7": ("returning a comparison", "<code>length == width</code> is already true or false, so return it directly. No if needed.", "stmt", GRc),
}, "#24 Rectangle, labeled")

CIRCLE_BLANKS = '''public class Circle
{
    private int radius;

    public Circle()          // blank 1: the class name
    {
        radius = 1;
    }

    public Circle(int r)     // blank 2: the class name again
    {
        radius = r;
    }

    public double getArea()
    {
        return Math.PI * radius * radius;   // πr²
    }

    public double getCircumference()
    {
        return 2 * Math.PI * radius;        // 2πr
    }

    // Accessor
    public int getRadius()
    {
        return radius;
    }

    // Mutator
    public void setRadius(int r)
    {
        radius = r;
    }
}'''
CODEQ = f'''
{pq(21, "Fill in the blanks for the Circle class, then complete the accessor and mutator.")}
<ul><li>Both constructor blanks are just <b>Circle</b>. No return type, because they're constructors.</li>
<li>Area is πr², so <code>return Math.PI * radius * radius;</code>. Use <code>Math.PI</code>, not 3.14. You need the word <code>return</code>, because the method's header says double.</li>
<li>Circumference is 2πr: <code>return 2 * Math.PI * radius;</code></li>
<li>The getter returns radius's type (int). The setter is void and takes an int.</li></ul>
{ans("#21 filled in", code(CIRCLE_BLANKS))}
{pq(22, "Using Circle from #21, write a statement for each task, in a class outside Circle.")}
{ans("#22 a–d", code('Circle c = new Circle(3);           // a) new + constructor with 3\nSystem.out.println(c.getArea());    // b) call the getter and print what it returns\nc.setRadius(4);                     // c) setter, on its own line\nSystem.out.println(c.getRadius());  // d) prints 4') +
     "<p>Common mistakes: <code>c.radius = 4;</code> (radius is private), <code>Circle c = Circle(3);</code> (missing <code>new</code>), and <code>c.getArea;</code> (missing the parentheses).</p>")}
{pq(23, "Write a full Book class from the UML: − title: String, − pages: int, − checkedOut: boolean; + getTitle(): String, + getPages(): int, + checkOut(): void, + returnBook(): void. Include a default constructor and a parameter constructor.")}
<ul><li><b>−</b> means private and <b>+</b> means public. <code>name: Type</code> becomes <code>private Type name;</code></li>
<li><code>getTitle(): String</code> means <code>public String getTitle()</code>. In UML the return type comes last.</li>
<li>The method names tell you what they do: checkOut sets checkedOut to true, returnBook sets it back to false.</li>
<li>A new book usually isn't checked out, so both constructors set checkedOut to false. The parameter constructor takes the title and pages.</li></ul>
{ans("#23 Book", BOOK_ANA + "<p>Taking checkedOut as a third constructor parameter is also fine, as long as every instance variable gets set. The UML doesn't list a getter for checkedOut, so you don't need one.</p>")}
{pq(24, "Create a Rectangle class with length and width, a method isSquare() that returns true or false, a default constructor, a parameter constructor, and accessors and mutators.")}
<ul><li>Two private instance variables. <code>int</code> is fine, and <code>double</code> also works.</li>
<li>A rectangle is a square when its length equals its width, so <code>isSquare</code> is just <code>return length == width;</code>. The comparison is already true or false, so you don't need an if.</li>
<li>"Appropriate accessors and mutators" means a getter and a setter for <b>each</b> variable.</li></ul>
{ans("#24 Rectangle", RECT_ANA + "<p>The default constructor can use any reasonable starting size (1 by 1 or 0 by 0). What matters is that it sets both variables.</p>")}'''

# ======================================================================= more practice
M = []
def mq(text, opts, a, x, t="e", **kw): M.append(q(text, opts, a, x, t=t, **kw))
mq("A class has <code>private double price;</code>. Which is the best header for a mutator that changes it?", Oc("public void setPrice(double p)", "public double setPrice(double p)", "private void setPrice(double p)", "public void setPrice()"), 0,
   "Mutators are public, usually void, and take the new value as a parameter.")
BOX = '''class Box
{
    private int size;

    public void Box(int s)
    {
        size = s;
    }

    public int getSize() { return size; }
}'''
mq("What happens when another class runs <code>Box b = new Box(5);</code>?" + code(BOX), O("Compile error: there's no constructor that takes an int", "b.getSize() returns 5", "b.getSize() returns 0", "Runtime error"), 0,
   "<code>void</code> turns Box(int) into an ordinary method. The only constructor left is Java's free no-parameter one, so <code>new Box(5)</code> doesn't compile.", run="Box b = new Box(5);", cls=BOX, err="compile")
PET = '''class Pet
{
    private String name;

    public Pet(String name)
    {
        name = name;
    }

    public String getName() { return name; }
}'''
mq("What is printed?" + code(PET) + code('Pet p = new Pet("Rex");\nSystem.out.println(p.getName());'), O("null", "Rex", "name", "Compile error"), 0,
   "Shadowing. Both <code>name</code>s mean the parameter, so the instance variable is never set and keeps its default, null.", t="m", run='Pet p = new Pet("Rex");\nSystem.out.println(p.getName());', cls=PET)
mq("Given the Ticket class (static <code>sold</code> counter) from this page, what is printed?" + code('Ticket a = new Ticket();\nTicket b = new Ticket();\nSystem.out.println(a.getSeat() + Ticket.getSold());'), O("3", "12", "2", "4"), 0,
   "a's seat is 1, and after two tickets sold is 2. Both are ints, so 1 + 2 = 3, not \"12\".", t="m", run='Ticket a = new Ticket();\nTicket b = new Ticket();\nSystem.out.println(a.getSeat() + Ticket.getSold());', cls=COUNT)
mq("Given the Circle class, what is printed?" + code("public static void shrink(Circle c)\n{\n    c.setRadius(1);\n}") + code("Circle k = new Circle(9);\nshrink(k);\nSystem.out.println(k.getRadius());"), O("1", "9", "0", "Compile error"), 0,
   "The method got a copy of the reference, an arrow to the same object, so setRadius changes k's circle.", t="m", run="Circle k = new Circle(9);\nshrink(k);\nSystem.out.println(k.getRadius());", cls=CIRCLE_NP, pre="public static void shrink(Circle c) { c.setRadius(1); }")
mq("Given the Circle class, what is printed?" + code("public static void replace(Circle c)\n{\n    c = new Circle(1);\n}") + code("Circle k = new Circle(9);\nreplace(k);\nSystem.out.println(k.getRadius());"), O("9", "1", "0", "Compile error"), 0,
   "Pointing the copy at a new object doesn't move k's arrow. k still refers to the radius-9 circle.", t="m", run="Circle k = new Circle(9);\nreplace(k);\nSystem.out.println(k.getRadius());", cls=CIRCLE_NP, pre="public static void replace(Circle c) { c = new Circle(1); }")
mq("Given the Circle class, what is printed?" + code("Circle a = new Circle(2);\nCircle b = a;\nb.setRadius(7);\nSystem.out.println(a.getRadius() + \" \" + (a == b));"), O("7 true", "2 false", "7 false", "2 true"), 0,
   "<code>b = a</code> copies the arrow, not the object, so there's only one circle. a and b are aliases, and == is true.", t="m", run="Circle a = new Circle(2);\nCircle b = a;\nb.setRadius(7);\nSystem.out.println(a.getRadius() + \" \" + (a == b));", cls=CIRCLE_NP)
ITEM = '''class Item
{
    private double price;
    private static int count = 0;

    public static void report()
    {
        System.out.println(price);    // line 1
        System.out.println(count);    // line 2
    }
}'''
mq("Which line doesn't compile?" + code(ITEM), O("Line 1", "Line 2", "Both", "Neither"), 0,
   "A static method has no object, so it can't use the instance variable price. The static count is fine.", run="", cls="class Item { private double price; private static int count = 0; public static void report() { System.out.println(price); } }", err="compile")
AVG = '''class Pair
{
    private int a, b;
    public Pair(int x, int y) { a = x; b = y; }
    public double average() { return (a + b) / 2; }
}'''
mq("What is printed?" + code(AVG) + code("System.out.println(new Pair(7, 8).average());"), O("7.0", "7.5", "7", "8.0"), 0,
   "(7 + 8) / 2 is int division: 15 / 2 = 7. That's converted to 7.0 only after the decimal is already gone. Use / 2.0.", t="m", run="System.out.println(new Pair(7, 8).average());", cls=AVG)
mq("Which pair of methods can't both be in the same class?", Oc("int f(int x) and double f(int x)", "int f(int x) and int f(double x)", "int f(int x) and int f(int x, int y)", "int f() and int f(String s)"), 0,
   "Overloading needs different parameter lists. The first pair has the same parameters and differs only in return type, so it won't compile.")
mq("A class only has the constructor <code>public Dog(String name, int age)</code>. Which compiles?", Oc('new Dog("Rex", 3)', 'new Dog(3, "Rex")', "new Dog()", 'new Dog("Rex")'), 0,
   "Arguments have to match the parameters in number, type <b>and order</b>. Java doesn't add a free no-parameter constructor once you've written one.",
   run='Dog d = new Dog();', cls='class Dog { private String n; private int a; public Dog(String name, int age) { n = name; a = age; } }', err="compile")
mq("A method's header is <code>public int getTotal()</code> and its body is just <code>System.out.println(total);</code>. What happens?", O("Compile error: missing return statement", "It returns total", "It returns 0", "It prints total and returns it"), 0,
   "A method with a return type must return a value. Printing isn't returning.", run="", cls="", pre="int total; public int getTotal() { System.out.println(total); }", err="compile")
mq("A fitness app stores users' exact running routes and sells them to advertisers without telling users. Which concern is this mainly about?", O("Privacy and ethical use of personal data", "System reliability", "Encapsulation", "Overloading"), 0,
   "Collecting personal data creates a responsibility to protect it and use it only the way users expect.")
mq("Inside class Point, a method is <code>public boolean sameAs(Point other)</code>. Can it use <code>other.x</code> if x is private?", O("Yes, private means private to the class, so any Point method can read any Point's x", "No, it must call other.getX()", "Only if the method is static", "Only if other == this"), 0,
   "Private access is checked per class, not per object. (Using other.getX() works too, but it isn't required.)")

if __name__ == "__main__":
    assert verify({"packet": P, "tf": TF, "more": M}), "fix questions"
    import re as _re
    for it in P: it["x"] = _re.sub(r"^\([A-D]\)\. ", "", it["x"])
    balance(M, 61)
    PK_SECS = [topic("pk-classes-cc3", "The packet's classes, labeled", "<p>The Movie and Rational classes that #12–17 are about, with every important line labeled and tied to its question number.</p>" + MOVIE_ANA + RAT_ANA, sub="Read these first, then do the questions."),
               topic("pk-short-cc3", "#1–4: short answers", SA, sub="Try each one yourself, then open the answer. Each has a short version you can write on the packet."),
               quiz_section("pk-mcq-cc3", "#5–8, #10–20: multiple choice", f"{len(P)} questions in the packet's own order, so the letters match your paper. Every code answer was checked by running it in Java.", "quiz-pk-cc3", TAGS),
               quiz_section("pk-tf-cc3", "#9: true or false", "For each false one, the explanation shows how to fix the sentence so it's true.", "quiz-tf-cc3", TAGS),
               topic("pk-code-cc3", "#21–24: write the code", CODEQ, sub="How to think about each one, then the full answer. All four were compiled and tested.")]
    CH.append(chapter("packet-ch-cc3", "Your Review Packet, Worked", "Packet", PK_SECS))
    CH.append(chapter("more-ch-cc3", "More Practice Like Your Packet", "Practice", [quiz_section("more-quiz-cc3", "Same skills, new questions", f"{len(M)} questions on the same skills, including the traps from this page. Checked in Java.", "quiz-more-cc3", TAGS)]))
    HTML = page("class-3", "AP CSA My Class Unit 3: Class Creation", "AP Computer Science A · My class · Unit 3",
                'Writing<br><span class="hl">Classes</span>',
                f"Your Unit 3 review packet, explained: constructors, private and encapsulation, getters and setters, toString, == vs equals, static, pass by value and program design. All 24 packet questions are worked out, plus the small mistakes that cost points, faster multiple choice, how FRQ 2 is graded, and {len(M)} more practice questions.",
                "AP CSA Unit 3 (Class Creation) review packet worked out, with FRQ 2 class design strategy and multiple-choice tactics.",
                CH, {"quiz-pk-cc3": strip_private(P), "quiz-tf-cc3": strip_private(TF), "quiz-more-cc3": strip_private(M)},
                course="ap-csa", footer="Margin · AP Computer Science A · Java", extra_js=("cs-sims.js", "anatomy.js"))
    open("/home/claude/ap-physics-study/courses/ap-csa/class-3.html", "w").write(HTML)
    print("CSA class 3 written:", len(P), len(TF), len(M))
