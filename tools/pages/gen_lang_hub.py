"""Build languages/index.html, reusing the three language cards from the home page."""
import re
home = open("../../index.html").read()
cards = re.search(r'<div class="portals lang-portals">\n(.*?)  </div>\n</section>', home, re.S).group(1)

LEVELS = [("A1", "Kana + JLPT N5 (Units 0–5)", "Zhuyin + TOCFL Novice / Level 1 (Units 0–5)", "French Level 1, Units 1–4"),
          ("A2", "JLPT N4 (Units 6–9)", "TOCFL Level 2 (Units 6–9)", "French Level 1, Units 5–8"),
          ("B1", "JLPT N3 (Units 10–13)", "TOCFL Level 3 (Units 10–12)", "College French, Units 1–5")]
rows = "".join(f"<tr><td><b>{c}</b></td><td>{j}</td><td>{z}</td><td>{f}</td></tr>" for c, j, z, f in LEVELS)

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Languages | Margin</title>
<meta name="description" content="Learn Japanese (kana to JLPT N3), Taiwan Mandarin (zhuyin to TOCFL B1) and French the way people actually speak: real conversations, audio, and Anki-style flashcards.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,600&family=JetBrains+Mono:wght@400;500;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&family=Noto+Sans+JP:wght@400;500;700&family=Noto+Sans+TC:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="icon" href="../assets/img/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/site.css">
</head>
<body class="th-home lang-hub" data-root="../">

<div class="home-hero">
  <span class="kicker">Languages</span>
  <h1>Talk like a <span>local</span>.</h1>
  <p>Three languages, taught through the situations you'll actually be in: the convenience store, the train, the night market, a group chat with friends. Every line has audio, and every word goes into your flashcards.</p>
  <div class="lang-links hub-links"><a class="lang-btn solid" href="#today">Today's plan</a><a class="lang-btn" href="anki.html">Language Anki</a><a class="lang-btn" href="characters.html">漢字 Characters</a></div>
</div>

<section class="home-sec td-sec" id="today">
  <div class="td-head"><h2>Today</h2><p>Each language has a daily goal sized to the pace you pick. Hit it to keep your streak going. Every 7 days in a row earns a shield, and a shield covers a missed day for you.</p></div>
  <div class="td-grid" id="today-grid"><noscript><p>Turn on JavaScript to see your daily plan.</p></noscript></div>
  <div class="td-save" id="td-save"></div>
</section>

<section class="lang-sec hub-sec">
  <div class="portals lang-portals">
{cards}  </div>
</section>

<section class="home-sec hub-how">
  <h3>How the courses work</h3>
  <div class="anki-guide">
    <div><b>Scenes first</b>Each unit opens with real conversations. Press play to hear the whole thing, or tap any line. Turn English, furigana, pinyin or zhuyin on and off at the bottom of the screen.</div>
    <div><b>Textbook vs. real life</b>Every unit puts the textbook phrase next to what people actually say, so you learn correct grammar without sounding like a textbook.</div>
    <div><b>Grammar you'll use</b>Each pattern comes with natural examples and a “sound like a local” tip. Then a practice quiz checks meaning, grammar and what sounds natural.</div>
  </div>
  <h3>Levels</h3>
  <p>Roughly how the units line up with the international CEFR scale and each language's official test.</p>
  <div class="hub-tbl"><table class="vt"><tr><th>CEFR</th><th>Japanese</th><th>Mandarin (Taiwan)</th><th>French</th></tr>{rows}</table></div>
  <h3>How a day works</h3>
  <ol class="hub-plan"><li><b>Flashcards first.</b> Open <i>Today</i> in Language Anki: due reviews, then your new cards for the day in course order (sounds, then real-life phrases mixed in with the most common words).</li><li><b>Characters.</b> A few new kanji or hanzi in sets of four: a short lesson, a quick check, then reviews. Reviews are capped, so a missed day never piles up.</li><li><b>One lesson chapter.</b> Play the scenes, shadow them (repeat right after each line), then press <i>Mark chapter done</i> at the bottom.</li><li><b>The unit quiz</b> when you finish a unit. Passing it with 70% or more counts toward the day.</li></ol>
  <p class="hub-xp">Points toward the daily goal: new word 2, review 1, new character 3, character review 1, lesson chapter 10, quiz passed 15.</p>
</section>

<footer>Margin · Languages · Audio uses your device's built-in voices</footer>
<script src="../assets/js/courses.js"></script>
<script src="../assets/js/site.js"></script>
<script src="../assets/js/lang-plan.js"></script>
<script src="../assets/js/langprog.js"></script>
<script src="../assets/js/lang-hub.js"></script>
<script>
(function () {{
  const C = window.SITE_COURSES || [], esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");
  function units(id, el) {{
    const c = C.find(x => x.id === id), box = document.getElementById(el); if (!c || !box) return;
    const groups = [];
    c.units.forEach(u => {{ const g = u.group || "Units"; let G = groups.find(x => x.name === g); if (!G) groups.push(G = {{ name: g, list: [] }}); G.list.push(u); }});
    box.innerHTML = groups.map(G => {{
      const ready = G.list.filter(u => u.path && u.ready !== false).length;
      const rows = G.list.map(u => u.path && u.ready !== false ? `<a href="../${{u.path}}"><span class="nm">${{esc(u.name)}}</span></a>` : `<span class="soon"><span class="nm">${{esc(u.name)}}</span><em>Soon</em></span>`).join("");
      return `<details class="udd"><summary><span class="udd-t">${{esc(G.name)}}</span><span class="udd-n">${{ready}} ready</span><i class="udd-c" aria-hidden="true"></i></summary><div class="udd-list">${{rows}}</div></details>`;
    }}).join("");
  }}
  units("french-1", "units-fr"); units("japanese", "units-ja"); units("chinese", "units-zh");
  document.querySelectorAll(".lang-portals details.udd").forEach((d, i) => {{ if (i % 1 === 0 && /Start here|Level 1/.test(d.textContent)) d.open = true; }});
}})();
</script>
</body>
</html>
'''
open("../../languages/index.html", "w").write(page)
print("languages/index.html", len(page))
