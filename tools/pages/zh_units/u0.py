from lang_common import q, say_btn, Z, zhuyin_chart, tone_svg, attr_json
from kana import ZHUYIN
from zhutil import zhuyin
def Q(*a, **k): return q(*a, lang="zh", **k)
def S(t): return say_btn(t, "zh")

SETS = [["mā má mǎ mà", "媽", "麻", "馬", "罵"], ["bā bá bǎ bà", "八", "拔", "把", "爸"], ["tāng táng tǎng tàng", "湯", "糖", "躺", "燙"],
        ["shī shí shǐ shì", "詩", "十", "使", "是"], ["yī yí yǐ yì", "衣", "姨", "椅", "意"], ["wēn wén wěn wèn", "溫", "文", "吻", "問"],
        ["tōng tóng tǒng tòng", "通", "同", "桶", "痛"], ["fēi féi fěi fèi", "飛", "肥", "匪", "費"], ["jī jí jǐ jì", "雞", "急", "幾", "寄"],
        ["tāo táo tǎo tào", "掏", "桃", "討", "套"]]
ZY_POOL = attr_json([[z, p] for z, p, w, wp, m, g in ZHUYIN])

def mini(rows):
    return '<div class="ph-list">' + "".join(f'<div class="ph">{S(t)}<div class="ph-t">{Z(t)}</div><div class="ph-en">{e}</div></div>' for t, e in rows) + "</div>"

U = dict(n=0, title="Tones and zhuyin", stage="Start here",
  h1="Tones, [[注音]] and Taiwan Mandarin",
  intro="Mandarin has four tones that change meaning, and Taiwan has its own phonetic alphabet, zhuyin (ㄅㄆㄇㄈ), that every kid learns before characters. Get these two right in week one and everything after is easier.",
  desc="Mandarin (Taiwan) for beginners: the four tones and neutral tone, tone sandhi, zhuyin (bopomofo), pinyin, the Taiwan accent, Traditional characters, and first phrases. With audio and a tone trainer.",
  blocks=[
    ("ch", "The four tones", "Tones"),
    ("html", "One syllable, four meanings", f"""<p>Every Mandarin syllable has a <b>tone</b>, a pitch shape, and changing it changes the word. The classic example: <i>ma</i>.</p>
{tone_svg()}
{mini([("媽", "<b>mā</b> (1st, high and flat): mom"), ("麻", "<b>má</b> (2nd, rising like a question: \"huh?\"): hemp, numb"), ("馬", "<b>mǎ</b> (3rd, dips low): horse"), ("罵", "<b>mà</b> (4th, sharp fall, like a command: \"No!\"): to scold"), ("嗎", "<b>ma</b> (neutral, light and quick): question particle")])}
<p>So [[媽媽罵馬嗎？]] (mā ma mà mǎ ma?) means \"Is mom scolding the horse?\" Tap and listen until the four shapes feel different.</p>
<p><b>Real recordings:</b> single syllables on this site play a native speaker, not a computer voice, so the tones are exactly right. On any lesson page you can also <b>tap any character</b> to hear its syllable on its own. Whole sentences use your device's Chinese voice.</p>"""),
    ("html", "Tone trainer", f"""<p>Hear a syllable, pick its tone. Most learners mix up 2 and 3 at first; in real speech the 3rd tone usually just stays <b>low</b> without rising back up, which makes it easier to tell apart.</p>
<div class="tonegame" data-sets='{attr_json(SETS)}'></div>"""),
    ("html", "Tone changes (sandhi) you'll hear everywhere", f"""<p>Tones shift a little in connected speech. Three rules cover nearly everything, and on this site the pinyin and zhuyin already show the changed tone:</p>
<ul><li><b>3 + 3 → 2 + 3.</b> Two third tones in a row: the first rises. [[你好]] is said <i>ní hǎo</i>, [[很好]] <i>hén hǎo</i>.</li>
<li><b>不 bù → bú</b> before a 4th tone: [[不是]] bú shì, [[不要]] bú yào. Otherwise it stays bù: [[不好]] bù hǎo.</li>
<li><b>一 yī</b> → <b>yí</b> before a 4th tone ([[一個]] yí ge, [[一樣]] yí yàng) and <b>yì</b> before the others ([[一起]] yì qǐ, [[一杯]] yì bēi). It stays yī when counting or at the end: [[第一]] dì yī, [[十一]] shí yī.</li></ul>"""),
    ("html", "The Taiwan accent", f"""<p>Taiwan Mandarin (國語 or 華語) sounds softer and gentler than Beijing Mandarin. Things you'll notice:</p>
<ul><li><b>Lighter retroflex sounds.</b> zh, ch, sh are often pronounced close to z, c, s in casual speech: [[是]] shì can sound like sì, [[老師]] lǎoshī like lǎosī. Understand it; you don't have to copy it.</li>
<li><b>Almost no \"r\" endings.</b> Beijing says <i>nǎr</i> (where) and <i>yìdiǎnr</i>; Taiwan says [[哪裡]] nǎ lǐ and [[一點]] yì diǎn.</li>
<li><b>Fewer neutral tones.</b> Taiwan often keeps full tones where Beijing goes light: [[朋友]] péng yǒu, [[時候]] shí hòu, [[認識]] rèn shì.</li>
<li><b>Different readings for some words:</b> [[垃圾]] is lè sè (not lā jī), [[星期]] xīng qí, [[頭髮]] tóu fǎ, [[誰]] shéi, [[和]] often hàn in casual speech. This site always uses the Taiwan reading.</li>
<li><b>Sentence-final particles</b> like 啦, 喔, 耶, 齁 everywhere (Unit 11 covers them).</li></ul>"""),
    ("ch", "Zhuyin (ㄅㄆㄇㄈ)", "Zhuyin"),
    ("html", "The zhuyin chart", f"""<p><b>Zhuyin</b> (注音符號, also called bopomofo after its first four letters) is Taiwan's phonetic alphabet: 37 symbols that spell every sound in Mandarin, plus tone marks. Kids learn it in first grade, children's books print it next to characters, and most Taiwanese type on their phones with a zhuyin keyboard. Tap any symbol to hear its example word.</p>
{zhuyin_chart()}
<p><b>Tone marks in zhuyin:</b> 1st tone has no mark, 2nd ˊ, 3rd ˇ, 4th ˋ, and neutral is a dot ˙ written <i>before</i> the syllable. So [[媽]] is ㄇㄚ, [[麻]] ㄇㄚˊ, [[馬]] ㄇㄚˇ, [[罵]] ㄇㄚˋ, [[嗎]] ˙ㄇㄚ.</p>"""),
    ("html", "Drill: zhuyin symbols", f"""<p>Type the pinyin value of each symbol (for example ㄅ → b, ㄤ → ang). Missed ones come back more often.</p>
<div class="kdrill" data-lang="zh-TW" data-say="0" data-ph="e.g. b" data-prompt="Type the pinyin, then press Enter" data-pool='{ZY_POOL}'></div>"""),
    ("html", "Zhuyin or pinyin? Use both.", f"""<p>Pinyin is easier for English speakers because it uses letters, but its spelling has traps. Zhuyin has no traps, and it's what Taiwanese people actually use. Turn on either one (or both) with the reading-aid toggle at the bottom of the screen.</p>
<table class="vt"><tr><th>Pinyin</th><th>Zhuyin</th><th>Sounds like</th><th>Example</th></tr>
<tr><td>x</td><td>ㄒ</td><td>between s and sh, smiling</td><td>[[謝謝]] xiè xie</td></tr>
<tr><td>q</td><td>ㄑ</td><td>ch with a smile (not kw!)</td><td>[[去]] qù</td></tr>
<tr><td>j</td><td>ㄐ</td><td>j with a smile</td><td>[[雞]] jī</td></tr>
<tr><td>zh / ch / sh / r</td><td>ㄓ ㄔ ㄕ ㄖ</td><td>tongue curled back</td><td>[[知道]] zhī dào</td></tr>
<tr><td>z / c</td><td>ㄗ ㄘ</td><td>dz / ts as in \"cats\"</td><td>[[菜]] cài</td></tr>
<tr><td>ü (yu, ju, qu, xu)</td><td>ㄩ</td><td>say ee with rounded lips</td><td>[[魚]] yú</td></tr>
<tr><td>-ian</td><td>ㄧㄢ</td><td>\"yen\"</td><td>[[錢]] qián</td></tr>
<tr><td>-ui / -iu</td><td>ㄨㄟ / ㄧㄡ</td><td>\"way\" / \"yo\"</td><td>[[對]] duì, [[六]] liù</td></tr></table>"""),
    ("ch", "Traditional characters", "Characters"),
    ("html", "Why Traditional?", f"""<p>Taiwan (and Hong Kong) write <b>Traditional characters</b> (正體字 / 繁體字), the full forms that mainland China simplified in the 1950s. They have more strokes, but they're also more logical: the parts usually hint at meaning or sound.</p>
<table class="vt"><tr><th>Traditional (Taiwan)</th><th>Simplified (China)</th><th>Meaning</th></tr>
<tr><td>[[說]]</td><td>说</td><td>to speak (言 \"speech\" + 兌)</td></tr>
<tr><td>[[國]]</td><td>国</td><td>country</td></tr>
<tr><td>[[學]]</td><td>学</td><td>to study</td></tr>
<tr><td>[[愛]]</td><td>爱</td><td>love (with a 心, heart, in the middle)</td></tr>
<tr><td>[[車]]</td><td>车</td><td>car (a cart seen from above)</td></tr>
<tr><td>[[聽]]</td><td>听</td><td>to listen (耳 ear, 十 目 心: ten eyes, one heart)</td></tr>
<tr><td>[[臺灣]] / [[台灣]]</td><td>台湾</td><td>Taiwan (both 臺 and 台 are used)</td></tr></table>
<p>You don't need to write by hand much: people type. Learn to <b>recognize</b> characters, and write a few by hand for fun. The flashcard decks here are all in Traditional, with zhuyin and pinyin.</p>"""),
    ("vocab", "Characters that are pictures", [("人", "person"), ("口", "mouth"), ("山", "mountain"), ("水", "water"), ("火", "fire"), ("木", "tree, wood"),
      ("日", "sun, day"), ("月", "moon, month"), ("大", "big (a person with arms out)"), ("小", "small"), ("中", "middle"), ("上", "up, on"), ("下", "down, below"), ("門", "door, gate")]),
    ("ch", "First phrases", "Phrases"),
    ("phrases", "Phrases you'll use on day one", [
      ("你好", "Hi / hello", "Real Taiwanese people often say [[哈囉]] or [[嗨]], or just smile and start talking."),
      ("謝謝", "Thank you", "Casual: [[謝啦]]. Extra grateful: [[感謝]]."),
      ("不好意思", "Excuse me / sorry (small things)", "The most useful phrase in Taiwan: getting attention, squeezing past, interrupting."),
      ("對不起", "I'm sorry (real apology)", "For when you actually did something wrong."),
      ("沒關係", "It's OK / no problem", ""),
      ("好", "OK", "In Taiwan, often [[好喔]] or [[好啊]], softer and friendlier."),
      ("對啊", "Yeah / right", ""),
      ("這個", "This one", "Point and say it. Shopping solved."),
      ("多少錢？", "How much?", ""),
      ("我聽不懂", "I don't understand (what I hear)", "Add [[可以再說一次嗎？]] (could you say it again?)."),
      ("廁所在哪裡？", "Where's the restroom?", ""),
      ("掰掰", "Bye-bye", "What everyone actually says. 再見 is fine but stiffer."),
    ], "Tap 🔊 and repeat out loud. Copy the tone shapes, even if it feels like singing."),
    ("local", "Textbook vs. Taiwan", [
      ("不客氣", "不會", "\"No problem\" (reply to thanks). Taiwanese people say 不會 (lit. \"it won't [trouble me]\") all the time."),
      ("再見", "掰掰", "\"Bye!\" From English. Even grandparents say it."),
      ("你好嗎？", "最近好嗎？", "\"How've you been?\" 你好嗎 sounds like a textbook. Friends just ask about recent life or say [[吃飽了嗎？]] (have you eaten?)."),
      ("對不起", "不好意思", "\"Sorry / excuse me.\" For bumping someone or interrupting, 不好意思 is the natural choice."),
    ]),
  ],
  quiz=[
    Q("Which tone is <b>mǎ</b>?", ["3rd (dips low)", "1st (high, flat)", "2nd (rising)", "4th (falling)"], 0, "ˇ = 3rd tone.", "r"),
    Q("[[你好]] is actually pronounced…", ["ní hǎo", "nǐ hǎo", "nǐ háo", "nì hǎo"], 0, "3 + 3 → 2 + 3.", "r"),
    Q("[[不是]] is pronounced…", ["bú shì", "bù shì", "bū shì", "bǔ shì"], 0, "不 → bú before a 4th tone.", "r"),
    Q("In zhuyin, how is the neutral tone marked?", ["A dot ˙ before the syllable", "No mark", "ˇ", "A dot after the syllable"], 0, "", "r"),
    Q("ㄅㄆㄇㄈ is…", ["zhuyin, Taiwan's phonetic alphabet", "simplified Chinese", "Japanese kana", "Cantonese"], 0, "", "c"),
    Q("Pinyin <b>q</b> sounds like…", ["ch with a smile", "k + w", "the English q", "g"], 0, "去 qù.", "r"),
    Q("How do Taiwanese people usually read [[垃圾]] (trash)?", ["lè sè", "lā jī", "lā sè", "lè jī"], 0, "", "r"),
    Q("Someone thanks you. Very Taiwanese reply:", ["[[不會]]", "[[不客氣嗎]]", "[[對不起]]", "[[掰掰]]"], 0, "不會 = no problem.", "l"),
    Q("You need to squeeze past someone on the MRT. Say:", ["[[不好意思]]", "[[對不起]]", "[[沒關係]]", "[[謝謝]]"], 0, "", "l"),
    Q("Which is Traditional?", ["說", "说", "Both", "Neither"], 0, "", "c"),
    Q("The 3rd tone in natural speech usually…", ["stays low without rising much", "rises sharply", "is high and flat", "falls from high to low"], 0, "", "r"),
    Q("[[一起]] is pronounced…", ["yì qǐ", "yī qǐ", "yí qǐ", "yǐ qǐ"], 0, "一 → yì before a non-4th tone.", "r"),
    Q("What does Taiwan say instead of Beijing's <i>nǎr</i> (where)?", ["[[哪裡]] nǎ lǐ", "[[哪兒]] nǎr", "[[那裡]] nà lǐ", "[[什麼]] shén me"], 0, "", "c"),
    Q("[[我聽不懂]] means…", ["I don't understand (what I hear)", "I can't hear you", "I don't want to listen", "I understand"], 0, "", "c"),
  ])
