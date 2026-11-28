from lang_common import q
def Q(*a, **k): return q(*a, lang="zh", **k)

U = dict(n=11, title="Sound Taiwanese", stage="TOCFL B1",
  h1="[[真的假的？]] Sound Taiwanese: particles, slang and Hokkien",
  intro="What makes Taiwan Mandarin sound like Taiwan: sentence-final particles in every line, slang from TV and the internet, words borrowed from Taiwanese Hokkien, and vocabulary that's different from mainland China. Learn to recognize all of it; use what feels natural.",
  desc="Mandarin (Taiwan) Unit 11 (B1): particles 啦, 喔, 耶, 欸, 齁, 吼, 嘛, 咧, 蛤; slang (機車, 很瞎, 傻眼, 真假, 小確幸, 佛系); Taiwanese Hokkien loanwords (歹勢, 母湯, 夭壽, 古錐, 撇步); Taiwan vs mainland vocabulary.",
  blocks=[
    ("ch", "Particles", "Particles"),
    ("html", "Why particles matter so much", """<p>Taiwan Mandarin is soft and expressive, and much of that comes from the little sounds at the end of sentences. They don't change the meaning; they change the <b>feeling</b>. A bare [[好]] can sound curt; [[好喔]] sounds friendly; [[好啦]] sounds like \"fine, fine\". Getting these right is the fastest way to sound local.</p>"""),
    ("phrases", "The particles you'll hear every day", [
      ("好啦好啦", "OK, OK (fine)", "[[啦]]: casual, softens or adds \"come on\". Very Taiwan."),
      ("好喔", "Okie", "[[喔]]: friendly, gentle; also a light warning: [[小心喔]] (careful, OK?)."),
      ("你很厲害耶", "You're so good!", "[[耶]] (ye): enthusiasm or surprise."),
      ("欸，你看！", "Hey, look!", "[[欸]] at the start: \"hey\" to get attention."),
      ("對不對，齁？", "Right? Huh?", "[[齁]] (hō): Taiwan's \"right?\" / \"y'know\", from Hokkien."),
      ("吼，很煩欸！", "Ugh, so annoying!", "[[吼]] (hǒu): annoyed sigh, \"ugh\"."),
      ("我就說嘛", "I told you so", "[[嘛]]: \"obviously / come on\"."),
      ("你在哪咧？", "Where you at?", "[[咧]] (lei): casual question particle."),
      ("蛤？", "Huh? What?", "[[蛤]] (há): \"what did you say?\" Super common, a bit casual."),
      ("真的嗎？", "Really?", "[[嗎]] is the neutral question particle."),
    ]),
    ("scene", "Gossip at a café", "Two friends catching up.", [
      ("婷", "欸，你知道嗎？小美跟阿傑在一起了耶！", "Hey, did you know? Xiaomei and A-Jie are together now!"),
      ("A", "蛤？真的假的？", "What?! For real?"),
      ("婷", "真的啦，我昨天看到他們一起吃飯。", "It's true, I saw them eating together yesterday."),
      ("A", "我就說嘛！他們上次就怪怪的。", "I knew it! They were acting weird last time."),
      ("婷", "對啊，齁，大家都看出來了。", "Right, everyone saw it coming, y'know."),
      ("A", "好啦，祝福他們囉～", "Well, best wishes to them~"),
    ], "Listen to how many particles are in there: 欸, 耶, 蛤, 啦, 嘛, 齁, 啦, 囉. [[真的假的]] (\"real or fake?\") is Taiwan's \"no way, seriously?\""),
    ("ch", "Slang", "Slang"),
    ("phrases", "Everyday Taiwan slang", [
      ("真的假的？", "No way! / Seriously?", "Shortened to [[真假]]."),
      ("他很機車", "He's so annoying", "[[機車]] = scooter, but also \"annoying, difficult\". Safe-ish, very common."),
      ("好瞎喔", "That's so ridiculous", "[[瞎]] = blind → absurd, lame."),
      ("我傻眼", "I'm speechless", "Lit. \"my eyes went dumb\"."),
      ("超扯！", "That's crazy / unbelievable", ""),
      ("小確幸", "A small, certain happiness", "A perfect latte, a cool breeze. Borrowed from a Japanese author, now a Taiwan way of life."),
      ("佛系", "Chill, go-with-the-flow", "Lit. \"Buddha-style\": [[佛系讀書]] = studying without stress."),
      ("厭世", "World-weary, \"over it\"", "Mostly jokingly: [[禮拜一好厭世]]."),
      ("宅", "Homebody, nerdy", "[[宅在家]] = stay home all day."),
      ("他好盧", "He keeps pestering", "[[盧]] = to nag, keep asking. From Hokkien."),
      ("吃土", "Broke (lit. eating dirt)", "[[這個月要吃土了]] = I'll be broke this month."),
      ("很 chill", "Really relaxed", "Taiwan mixes English in casually: [[很 high]] (excited), [[check 一下]]."),
    ], "Slang changes fast. These are widely understood across ages right now."),
    ("ch", "Taiwanese Hokkien in Mandarin", "Hokkien"),
    ("html", "Taiwan's other language", """<p>Most Taiwanese families (roughly 70%) have Hokkien-speaking roots. <b>Taiwanese Hokkien</b> ([[台語]]) is a separate language, not a dialect of Mandarin, and many words from it have moved into everyday Mandarin. They're often written with characters chosen for sound, so the Mandarin reading shown here isn't how they're said: listen for the Hokkien.</p>"""),
    ("phrases", "Hokkien words everyone uses", [
      ("歹勢", "Sorry / excuse me (pháiⁿ-sè)", "Very common, warmer than 不好意思. Also written [[拍謝]]."),
      ("母湯", "Don't / no way (m̄-thang)", "[[這樣母湯喔]] = you can't do that. Playful."),
      ("夭壽", "Holy cow / damn (iáu-siū)", "Surprise, good or bad: [[夭壽好吃]] = insanely good."),
      ("古錐", "Cute (kó͘-chui)", "Said about babies, pets, little things."),
      ("好康", "A good deal (hó-khang)", "[[有什麼好康的？]] = any good deals?"),
      ("撇步", "A trick, tip (phiat-pō͘)", "[[教我一個撇步]] = teach me a trick."),
      ("阿嬤", "Grandma (a-má)", "Also [[阿公]] (grandpa)."),
      ("凍蒜", "Elected! (tòng-suán)", "The chant at election rallies."),
      ("呷飽未？", "Have you eaten? (tsia̍h-pá-buē)", "The Hokkien greeting. Reply: [[呷飽了]]."),
      ("衰", "Unlucky (sue)", "[[今天好衰]] = today's so unlucky."),
    ], "Taiwanese Hokkien has its own romanization (Tâi-lô / POJ), shown in parentheses. On this site, audio for these plays in Mandarin, so check a native speaker for the real sound."),
    ("ch", "Taiwan vs mainland words", "Vocabulary"),
    ("html", "Same language, different words", """<p>Taiwan and mainland China share Mandarin grammar, but everyday vocabulary differs, a bit like British vs American English. Use the Taiwan word in Taiwan:</p>
<table class="vt"><tr><th>Meaning</th><th>Taiwan</th><th>Mainland</th></tr>
<tr><td>MRT / metro</td><td>[[捷運]]</td><td>地铁</td></tr>
<tr><td>taxi</td><td>[[計程車]]</td><td>出租车</td></tr>
<tr><td>bicycle</td><td>[[腳踏車]]</td><td>自行车</td></tr>
<tr><td>scooter</td><td>[[機車]]</td><td>摩托车</td></tr>
<tr><td>pineapple</td><td>[[鳳梨]]</td><td>菠萝</td></tr>
<tr><td>potato</td><td>[[馬鈴薯]]</td><td>土豆</td></tr>
<tr><td>video</td><td>[[影片]]</td><td>视频</td></tr>
<tr><td>software</td><td>[[軟體]]</td><td>软件</td></tr>
<tr><td>internet</td><td>[[網路]]</td><td>网络</td></tr>
<tr><td>quality</td><td>[[品質]]</td><td>质量</td></tr>
<tr><td>instant noodles</td><td>[[泡麵]]</td><td>方便面</td></tr>
<tr><td>lunch box</td><td>[[便當]]</td><td>盒饭</td></tr>
<tr><td>to cook (at home)</td><td>[[煮飯]]</td><td>做饭</td></tr>
<tr><td>garbage</td><td>[[垃圾]] lè sè</td><td>垃圾 lā jī</td></tr></table>"""),
    ("local", "Textbook vs. Taiwan", [
      ("真的嗎？", "真的假的？", "\"No way, really?\""),
      ("對不起。", "歹勢歹勢！", "\"Sorry, sorry!\" Hokkien, warm and casual."),
      ("非常好吃。", "夭壽好吃！", "\"Insanely good!\""),
      ("他很討厭。", "他很機車欸。", "\"He's so annoying.\""),
      ("什麼？", "蛤？", "\"Huh?\" Casual; use 不好意思，可以再說一次嗎？ with strangers."),
      ("不可以。", "母湯喔！", "\"Nope, can't do that!\" Playful."),
    ]),
    ("culture", "Languages of Taiwan", """Taiwan is multilingual: Mandarin is the common language, Taiwanese Hokkien is widely spoken (especially in the south and among older people), plus Hakka and 16 recognized Indigenous languages. MRT announcements come in Mandarin, Hokkien, Hakka and English. Mixing languages in one sentence is normal, and young people sprinkle in English and Japanese words too ([[卡哇伊]], kawaii). A few words of Hokkien ([[歹勢]], [[呷飽未]]) will delight older Taiwanese people."""),
  ],
  quiz=[
    Q("A friend tells you shocking news. Taiwanese reaction:", ["[[真的假的？]]", "[[真的是嗎的？]]", "[[假的真的。]]", "[[是真的嗎好？]]"], 0, "", "l"),
    Q("[[好啦好啦]] sounds…", ["like \"OK, OK, fine\"", "angry", "very formal", "like a question"], 0, "", "c"),
    Q("[[他很機車]] means…", ["He's annoying", "He has a scooter", "He drives fast", "He's a mechanic"], 0, "", "c"),
    Q("[[歹勢]] comes from Taiwanese Hokkien and means…", ["sorry / excuse me", "delicious", "cheap", "goodbye"], 0, "", "c"),
    Q("[[夭壽好吃]] means…", ["insanely delicious", "a bit gross", "too expensive", "spicy"], 0, "", "c"),
    Q("[[母湯]] means…", ["don't / no way", "mom's soup", "very good", "hurry up"], 0, "", "c"),
    Q("What's the Taiwan word for \"video\"?", ["[[影片]]", "视频", "[[電影]]", "[[錄像]]"], 0, "", "c"),
    Q("What's the Taiwan word for \"pineapple\"?", ["[[鳳梨]]", "菠萝", "[[芒果]]", "[[蘋果]]"], 0, "", "c"),
    Q("You didn't hear what your friend said. Casual:", ["[[蛤？]]", "[[齁！]]", "[[耶！]]", "[[囉！]]"], 0, "", "l"),
    Q("[[小確幸]] is…", ["a small, certain happiness", "a little bit of bad luck", "a tiny apartment", "a short nap"], 0, "", "c"),
    Q("[[這個月要吃土了]] means…", ["I'll be broke this month", "I'm gardening this month", "I'm on a diet", "I'm eating outside"], 0, "", "c"),
    Q("Which particle means \"right? / y'know\" in Taiwan?", ["齁", "蛤", "吼", "咧"], 0, "", "c"),
    Q("An older Taiwanese neighbor says [[呷飽未？]] You reply:", ["[[呷飽了！]]", "[[不客氣！]]", "[[歹勢！]]", "[[母湯！]]"], 0, "Have you eaten? → I've eaten!", "l"),
    Q("Taiwanese Hokkien is…", ["a separate language spoken by many Taiwanese families", "Taiwan's word for Mandarin", "a kind of slang", "written only in zhuyin"], 0, "", "c"),
  ])
