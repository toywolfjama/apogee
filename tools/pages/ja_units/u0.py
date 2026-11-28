import json
from lang_common import say_btn, kana_chart, J, q, attr_json
from kana import GOJUON, DAKUTEN, YOON, KATA_EXTRA, to_kata

def Q(*a, **k): return q(*a, lang="ja", **k)
def S(t): return say_btn(t, "ja")
def pool(rows, kata=False):
    p = [(to_kata(k) if kata else k, r) for _, row in rows for c in row if c for k, r in [c]]
    return attr_json(p)
def drill(rows, kata=False): return f"<div class='kdrill' data-pool='{pool(rows, kata)}'></div>"

def pair(a, b, ea, eb, hum=None):
    h = (lambda k: f'<button type="button" class="hum" data-hum="{hum[k]}" aria-label="Hum the melody">♪</button>') if hum else (lambda k: "")
    return f'<div class="ph pair"><div class="ph-t">{S(a)}{J(a)}{h(0)}<span class="vs">vs</span>{S(b)}{J(b)}{h(1)}</div><div class="ph-en"><b>{ea}</b> vs <b>{eb}</b></div></div>'

U = dict(n=0, title="Sounds and kana", stage="Start here",
  h1="Read [[ひらがな]] and [[カタカナ]] in a week",
  intro="Japanese has only five vowels and about a hundred sounds. Learn the two kana scripts first, and you can sound out anything, read menus and signs, and stop depending on romaji.",
  desc="Japanese for beginners: the sound system, hiragana, katakana, long vowels, small tsu, pitch accent and your first real phrases, with audio and typing drills.",
  blocks=[
    ("ch", "How Japanese sounds", "Sounds"),
    ("html", "Five vowels, and that's it", f"""
<p>Every Japanese sound is built from five short, clean vowels. They never glide the way English vowels do. <b>a</b> is the a in <i>father</i>, <b>i</b> is the ee in <i>meet</i> (but short), <b>u</b> is like the oo in <i>food</i> with relaxed, unrounded lips, <b>e</b> is the e in <i>bed</i>, and <b>o</b> is the o in <i>coat</i> without the w at the end.</p>
<div class="ph-list">
<div class="ph">{S("あいうえお")}<div class="ph-t">{J("あ い う え お")}</div><div class="ph-en">a · i · u · e · o<small>Tap to hear. Say them short and crisp, like a drumbeat.</small></div></div>
</div>
<p>Japanese is timed in <b>beats</b> (called <i>mora</i>). Each kana is one beat, and every beat gets the same length. That's why [[ありがとう]] is a-ri-ga-to-o, five even beats, and why Japanese can sound fast and rhythmic. Clap along once and the rhythm clicks.</p>
"""),
    ("html", "The three sound tricks that change meaning", f"""
<p><b>1. Long vowels.</b> Holding a vowel for two beats makes a different word. In hiragana you add a vowel; in katakana you add a dash ー.</p>
<div class="ph-list">{pair("おばさん", "おばあさん", "aunt / middle-aged woman", "grandma / old woman")}{pair("ここ", "こうこう", "here", "high school")}{pair("ゆき", "ゆうき", "snow", "courage")}</div>
<p><b>2. Small っ (a pause).</b> A small っ means "hold the next consonant for one silent beat", like the gap in <i>bookcase</i>.</p>
<div class="ph-list">{pair("きて", "きって", "come (and…)", "stamp; cut it")}{pair("まて", "まって", "wait! (rough)", "wait (normal)")}</div>
<p><b>3. ん is its own beat.</b> [[ほん]] (book) is two beats: ho-n. Before b, p, m it sounds like m: [[さんぽ]] sounds like <i>sampo</i> (a walk).</p>
<p>Two sounds trip up English speakers. <b>r</b> is a quick tap of the tongue, halfway between r, l and d (like the tt in American <i>butter</i>). <b>ふ</b> is blown softly through the lips, not with the teeth: closer to "hu" than "foo".</p>
"""),
    ("html", "Pitch: the melody of words", f"""
<p>Japanese doesn't stress syllables like English; it uses <b>high and low pitch</b>. You don't need to master it now, but listen for it, because a few pairs differ only in melody:</p>
<div class="ph-list">{pair("箸", "橋", "chopsticks (HA-shi, high-low)", "bridge (ha-SHI, low-high)", ("HL", "LH"))}{pair("雨", "飴", "rain (A-me, high-low)", "candy (a-ME, low-high)", ("HL", "LH"))}</div>
<p>Tap <b>♪</b> to hear just the melody, hummed with no consonants, so you can hear exactly which beat is high. Then tap 🔊 and listen for the same shape in the word.</p>
<p>Context almost always makes it clear, so don't panic. The best habit is to copy the audio of every phrase you learn, melody and all. Natives will understand flat pitch, but the melody is what makes you sound local.</p>
"""),
    ("ch", "Hiragana", "Hiragana"),
    ("html", "The hiragana chart", f"""
<p>Hiragana is the everyday script: grammar endings, particles, and any word you'd rather not write in kanji. 46 basic shapes, read in rows: a-row, k-row, s-row… Tap any kana to hear it.</p>
{kana_chart(False)}
<p><b>Spelling quirks to know:</b> the particle は is read <b>wa</b>, the particle へ is read <b>e</b>, and を is read <b>o</b>. So [[こんにちは]] is <i>konnichiwa</i>, even though it ends in は.</p>
"""),
    ("html", "Drill: the 46 basic hiragana", f"""
<p>Type how each kana is read. Ones you miss come back more often, like a mini Anki. Aim for a streak of 30 before moving on.</p>
{drill(GOJUON)}
"""),
    ("html", "Drill: voiced and combined sounds", f"""
<p>The two little marks ゛ and ゜ change the consonant: か ka → が ga, は ha → ば ba → ぱ pa. Small ゃゅょ squash two sounds into one beat: き + ゃ = きゃ kya (one beat, not ki-ya).</p>
{drill(DAKUTEN + YOON)}
"""),
    ("vocab", "Read these real words", [("すし", "sushi"), ("ねこ", "cat"), ("いぬ", "dog"), ("やま", "mountain"), ("さくら", "cherry blossom"), ("ありがとう", "thanks"),
      ("おいしい", "delicious"), ("ちょっと", "a little; um… (polite no)"), ("きっぷ", "ticket"), ("がっこう", "school"), ("しゅくだい", "homework"), ("でんしゃ", "train"),
      ("きょう", "today"), ("りょうり", "cooking, cuisine"), ("ぎゅうにゅう", "milk")]),
    ("ch", "Katakana", "Katakana"),
    ("html", "The katakana chart", f"""
<p>Katakana spells the same sounds in a sharper style. You'll see it for foreign words (a <i>lot</i> of them), brand names, sound effects, and for emphasis, like italics. Long vowels use a dash: コーヒー <i>kōhī</i>, coffee.</p>
{kana_chart(True)}
"""),
    ("html", "Drill: katakana", f"""
<p>The tricky look-alikes: シ shi vs ツ tsu (shi's strokes go up from the left, tsu's come down from the top), and ソ so vs ン n. Watch the stroke direction.</p>
{drill(GOJUON + DAKUTEN, kata=True)}
"""),
    ("vocab", "Katakana you'll read on day one", [("コンビニ", "convenience store"), ("スマホ", "smartphone"), ("コーヒー", "coffee"), ("アイス", "ice cream; iced"), ("パン", "bread"),
      ("トイレ", "toilet, restroom"), ("レシート", "receipt"), ("カード", "card"), ("バイト", "part-time job"), ("テレビ", "TV"), ("パソコン", "computer (PC)"),
      ("マック", "McDonald's (Tokyo)"), ("マクド", "McDonald's (Osaka)"), ("ファミレス", "family restaurant (Denny's-style)"), ("エアコン", "air conditioner"), ("ラーメン", "ramen")]),
    ("culture", "Why three scripts?", """A normal sentence mixes all three: [[私はコンビニでコーヒーを買った]] (I bought coffee at the konbini). <b>Kanji</b> (Chinese characters) carry the meaning of nouns and verb stems, <b>hiragana</b> handles grammar, and <b>katakana</b> marks foreign words. It looks scary, but the mix is actually helpful: kanji show you where words start, so Japanese doesn't need spaces. On this site every kanji has its reading above it in small kana (that's called <i>furigana</i>), and you can turn it off with the toggle at the bottom of the screen when you're ready."""),
    ("ch", "First real phrases", "Phrases"),
    ("phrases", "Ten phrases that get you through a day", [
      ("すみません", "Excuse me / sorry / thanks (for the trouble)", "The most useful word in Japan. Use it to get a waiter's attention, squeeze past someone, or thank someone who held a door."),
      ("ありがとうございます", "Thank you (polite)", "To friends, just [[ありがとう]]. To shop staff, many people just say [[どうも]]."),
      ("お願いします", "Please (when asking for something)", "Point at something and say this. It works for almost any request."),
      ("大丈夫です", "I'm OK / no thanks", "The polite way to turn something down: a bag, a receipt, more water."),
      ("はい", "Yes / I'm listening", "[[はい]] often just means \"I hear you\", not \"I agree\"."),
      ("いいえ", "No (formal)", "Sounds stiff in conversation. People soften no with [[いや]], [[ううん]], or a polite [[ちょっと…]]."),
      ("これください", "This one, please", "Point and say it. Shopping solved."),
      ("いくらですか", "How much is it?", ""),
      ("トイレはどこですか", "Where's the restroom?", ""),
      ("わかりません", "I don't understand / I don't know", "Add [[もう一回お願いします]] (one more time, please) and people will happily repeat."),
    ], "Tap 🔊, then say it out loud right after. Copy the melody, not just the sounds."),
    ("local", "Textbook vs. real life", [
      ("こんにちは", "どうも", "\"Hi / thanks\": a quick all-purpose greeting with people you half know. こんにちは is real, but you don't say it to friends or shop staff."),
      ("ありがとうございます", "あざっす", "\"Thanks!\": very casual, mostly young guys and sports teams. Fun to recognize; don't say it to your boss."),
      ("いいえ", "いえいえ", "\"No, no (not at all)\": the natural reply when someone thanks or compliments you."),
      ("さようなら", "じゃあね", "\"See you\": さようなら sounds final, like a goodbye for a long time. Friends say じゃあね or またね."),
    ]),
  ],
  quiz=[
    Q("How many beats (mora) is [[がっこう]] (school)?", ["4: ga-k-ko-o", "2: gak-kou", "3: ga-k-kou", "5"], 0, "が + っ (a held beat) + こ + う (long vowel) = 4 equal beats.", "r"),
    Q("The particle は in [[こんにちは]] is read…", ["wa", "ha", "ba", "a"], 0, "As a particle, は is always read wa.", "r"),
    Q("Which is the katakana for <b>tsu</b>?", ["ツ", "シ", "ソ", "ン"], 0, "ツ tsu: strokes come down from the top. シ shi: strokes go up from the left.", "r"),
    Q("[[おばあさん]] vs [[おばさん]]: what does the long vowel change?", ["grandma vs aunt", "nothing, it's just slower", "polite vs casual", "plural vs singular"], 0, "Vowel length changes the word in Japanese.", "r"),
    Q("What does the small っ in [[きって]] do?", ["adds a short silent beat before t", "makes the word a question", "makes it plural", "is silent and changes nothing"], 0, "きて (come) vs きって (stamp): the small っ adds a held beat.", "r"),
    Q("A shop clerk offers you a bag and you don't need one. The most natural reply?", ["[[大丈夫です]]", "[[いいえ]]", "[[わかりません]]", "[[さようなら]]"], 0, "大丈夫です is the polite \"I'm fine without it\".", "l"),
    Q("You need a waiter's attention. You say…", ["[[すみません！]]", "[[こんにちは！]]", "[[ありがとう！]]", "[[お願いします！]] first"], 0, "すみません is how you call staff over in Japan.", "l"),
    Q("Why is コーヒー written in katakana?", ["It's a foreign loanword", "It's a verb", "It's very polite", "It's a name"], 0, "Katakana is mainly for words borrowed from other languages.", "c"),
    Q("Which romaji matches [[しゅくだい]] (homework)?", ["shukudai", "shiyukudai", "sukudai", "shukutai"], 0, "しゅ is one beat (shu), then く ku, だ da, い i: shu-ku-da-i.", "r"),
    Q("Your friend says thanks for helping. Natural casual reply?", ["[[いえいえ]]", "[[いいえ、ありがとうございます]]", "[[はい]]", "[[ごめんなさい]]"], 0, "いえいえ = no no, not at all.", "l"),
    Q("Which reads <i>rāmen</i>?", ["ラーメン", "ラメン", "ランメン", "ラーメソ"], 0, "Long vowel ー, and ン (n) not ソ (so).", "r"),
    Q("[[箸]] and [[橋]] are both <i>hashi</i>. What tells them apart when spoken?", ["pitch (high-low vs low-high)", "vowel length", "the small っ", "nothing at all"], 0, "Japanese uses pitch accent: HA-shi chopsticks, ha-SHI bridge.", "r"),
  ])
