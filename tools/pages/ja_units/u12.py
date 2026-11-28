from lang_common import q
def Q(*a, **k): return q(*a, lang="ja", **k)

U = dict(n=12, title="Slang and Kansai-ben", stage="JLPT N3",
  h1="[[それな]]: slang, contractions and [[関西弁]]",
  intro="Textbooks stop where real conversations start. This unit covers the slang you'll hear from people your age, how spoken Japanese squashes words together, how speech changes with gender and personality, and the famous Osaka dialect.",
  desc="Japanese Unit 12 (N3): youth slang (やばい, ガチ, それな, エモい, 推し, 草), sentence endings (じゃん, っしょ, っけ, よね), contractions (〜とく, 〜んない, 〜ちゃ), pronouns and speech styles, Kansai-ben.",
  blocks=[
    ("ch", "Slang you'll actually hear", "Slang"),
    ("phrases", "Everyday slang (safe with friends)", [
      ("やばい", "Crazy, awesome, terrible (all of the above)", "Context decides: [[このケーキやばい]] (this cake is insanely good), [[テストやばい]] (I'm in trouble for the test)."),
      ("マジで", "Seriously / for real", "[[マジ？]] = really? [[マジでうまい]] = seriously tasty."),
      ("ガチ", "Seriously, hardcore, legit", "From ガチンコ (a real fight). [[ガチで眠い]] = I'm seriously sleepy. [[ガチ勢]] = the hardcore fans/players."),
      ("それな", "Exactly / so true", "Agreement in two syllables. Originally Kansai, now everywhere."),
      ("ウケる", "That's hilarious", "Sometimes sarcastic. [[ウケる〜]]."),
      ("エモい", "Emotional, nostalgic, moving", "For vibes: old photos, sunsets, a good song in the rain."),
      ("{推|お}し", "Your favorite (idol, character, member)", "[[推し活]] = fan activities. [[推しが尊い]] = my fave is precious."),
      ("{草|くさ}", "lol (online)", "From w (笑) looking like grass. [[{草|くさ}{生|は}える]] = that's hilarious."),
      ("ワンチャン", "Maybe there's a chance", "From \"one chance\". [[ワンチャンいける]] = we might pull it off."),
      ("{詰|つ}んだ", "I'm done for / it's over", "From shogi/chess \"checkmate\". [[レポート終わらない、詰んだ]]."),
      ("ダルい", "Ugh, what a drag", "[[月曜ダルい]] = Mondays are a drag."),
      ("{神|かみ}", "Amazing, godlike", "[[神アプデ]] = a godly update, [[神対応]] = amazing customer service."),
    ], "Slang ages fast. These are widely used right now and safe with friends. Avoid them with teachers, bosses, and customers."),
    ("phrases", "Reactions and fillers", [
      ("えー！", "Whaaat! / no way / aww", "Long and dramatic. The most Japanese sound there is."),
      ("あー、わかる", "Ah, I get you / relatable", "[[わかりみが深い]] is the jokey online version."),
      ("なんか", "Like, kind of, somehow", "The \"like\" of Japanese: [[なんか、眠い]]."),
      ("てか / ていうか", "I mean / anyway / actually", "Changes the subject: [[てか、明日ひま？]]"),
      ("ぶっちゃけ", "To be honest / real talk", "[[ぶっちゃけ、あんまり好きじゃない]]."),
      ("ありえない", "Unbelievable / no way", "For something ridiculous or unacceptable."),
      ("{意味|いみ}わかんない", "That makes no sense / what even", ""),
      ("だよね〜", "Right?? / I know", ""),
    ]),
    ("ch", "How spoken Japanese shrinks", "Contractions"),
    ("gram", "Contractions everyone uses", "[[〜ておく → 〜とく]] · [[〜ている → 〜てる]] · [[〜らない → 〜んない]] · [[では → じゃ]] · [[〜てしまう → 〜ちゃう]]",
     "Spoken Japanese constantly drops and merges sounds. You don't have to use all of them, but you need to recognize them.",
     [("{予約|よやく}しとくね。", "I'll go ahead and book it. (しておく → しとく)"),
      ("{何|なに}{言|い}ってんの？", "What are you even saying? (ているの → てんの)"),
      ("わかんない。", "I dunno. (わからない → わかんない)"),
      ("それじゃ、また。", "Well then, see ya. (では → じゃ)"),
      ("やんなきゃ。", "Gotta do it. (やらなければ → やんなきゃ)")],
     "ら・れ・る・り sounds before な often become ん: [[知らない → 知らん]], [[つまらない → つまんない]], [[分からない → 分かんない]]."),
    ("gram", "Sentence endings with attitude", "[[じゃん]] · [[っしょ]] · [[っけ]] · [[よね]] · [[かな]]",
     "Endings carry most of the feeling in casual Japanese.",
     [("いいじゃん！", "That's nice! / see, it's good! (じゃん = isn't it, Tokyo-style)"),
      ("{明日|あした}も{来|く}るっしょ？", "You're coming tomorrow too, right? (でしょ → っしょ)"),
      ("{集合|しゅうごう}{何時|なんじ}だっけ？", "What time were we meeting again? (っけ = trying to remember)"),
      ("この{曲|きょく}いいよね。", "This song's good, right? (よね = shared feeling)"),
      ("{雨|あめ}やむかな。", "I wonder if the rain will stop.")]),
    ("html", "Pronouns and speech styles", """<p>Japanese has many words for \"I\", and the one you choose paints a picture of you:</p>
<ul><li>[[私]] (watashi): neutral, polite, the safe choice for everyone in formal situations; also the default for many women casually.</li>
<li>[[僕]] (boku): soft, slightly boyish; common for guys in polite-casual settings.</li>
<li>[[俺]] (ore): casual, confident, masculine; most guys use it with friends.</li>
<li>[[うち]] (uchi): casual, used by many girls, especially in western Japan.</li>
<li>[[自分]] (jibun): \"myself\"; some athletes and Kansai speakers use it to mean I (or even you!).</li></ul>
<p>Rough masculine endings like [[〜ぞ]], [[〜ぜ]] and the feminine [[〜わ]], [[〜かしら]] are mostly heard in anime and dramas today. In real life, everyone's casual speech is pretty similar. Learn from real people, not only from anime: anime characters often talk in exaggerated styles nobody uses.</p>"""),
    ("ch", "Kansai-ben (Osaka dialect)", "Kansai"),
    ("html", "Kansai-ben: the dialect everyone knows", """<p>Osaka, Kyoto and Kobe speak <b>関西弁</b> (Kansai-ben). It's the dialect of comedians, so the whole country knows it, and Osaka people use it proudly, even on TV. The main swaps:</p>
<table class="vt"><tr><th>Standard</th><th>Kansai</th><th>Meaning</th></tr>
<tr><td>[[だ]]</td><td>[[や]]</td><td>is: [[そうや]], [[ええ天気やな]]</td></tr>
<tr><td>[[〜ない]]</td><td>[[〜へん]] / [[〜ひん]]</td><td>not: [[知らへん]], [[行かへん]], [[できひん]]</td></tr>
<tr><td>[[本当]]</td><td>[[ほんま]]</td><td>really: [[ほんまに？]]</td></tr>
<tr><td>[[だめ]]</td><td>[[あかん]]</td><td>no good: [[それはあかん]]</td></tr>
<tr><td>[[いい]]</td><td>[[ええ]]</td><td>good: [[ええやん！]]</td></tr>
<tr><td>[[違う]]</td><td>[[ちゃう]]</td><td>no, that's wrong</td></tr>
<tr><td>[[とても]]</td><td>[[めっちゃ]]</td><td>very (now nationwide)</td></tr>
<tr><td>[[ありがとう]]</td><td>[[おおきに]]</td><td>thanks (older, shops)</td></tr>
<tr><td>[[そうだね]]</td><td>[[せやな]]</td><td>yeah, right</td></tr></table>"""),
    ("scene", "Hanging out in Osaka", "Your Osaka friend Shota shows you around Dotonbori.", [
      ("翔", "ここのたこ{焼|や}き、めっちゃうまいねん。", "The takoyaki here is crazy good."),
      ("A", "ほんまに？{食|た}べたい！", "Really? I want some! (trying Kansai-ben)"),
      ("翔", "お、{関西弁|かんさいべん}うまいやん！", "Oh, your Kansai-ben's good!"),
      ("A", "いやいや、まだまだやで。", "Nah, not yet."),
      ("翔", "{熱|あつ}いから{気|き}ぃつけや。", "It's hot, so be careful."),
      ("A", "あつっ！あかん、{口|くち}やけどした…", "Hot! Oh no, I burned my mouth…"),
      ("翔", "せやから{言|い}うたやん！", "That's what I told you!"),
    ], "[[〜ねん]] is the Kansai version of 〜んだ (explaining). [[〜やん]] = 〜じゃん. [[せやから]] = だから. Kansai people love when visitors try the dialect, but expect to be lovingly teased."),
    ("gram", "なんでやねん: the tsukkomi", "[[なんでやねん！]] = why the heck… / what are you talking about!",
     "Osaka comedy works in pairs: the <b>boke</b> (the one who says something dumb) and the <b>tsukkomi</b> (the one who calls it out). Regular Osaka people play these roles in everyday chat, and [[なんでやねん]] is the classic tsukkomi line.",
     [("{俺|おれ}、{実|じつ}は{宇宙人|うちゅうじん}やねん。 ——なんでやねん！", "Actually, I'm an alien. — Oh come ON!"),
      ("{知|し}らんけど。", "But what do I know. (said after confidently explaining anything)"),
      ("それ、ちゃうやろ！", "That's not right!")],
     "[[知らんけど]] (\"but I dunno\") tacked onto the end of a confident statement is an Osaka habit that's spread nationally as a joke."),
    ("local", "Standard Tokyo vs. Osaka", [
      ("{本当|ほんとう}に？", "ほんまに？", "\"Really?\""),
      ("だめだよ。", "あかんで。", "\"That's no good.\""),
      ("{知|し}らない。", "{知|し}らんわ。", "\"Dunno.\" Also 知らへん."),
      ("いいじゃん！", "ええやん！", "\"Nice!\""),
      ("{違|ちが}うよ。", "ちゃうちゃう。", "\"Nope, that's wrong.\" Usually doubled."),
    ]),
    ("culture", "When (not) to use slang", """Slang and dialect build closeness, so use them with friends who use them with you. Mirroring is the safest rule: speak the way the other person speaks to you. With teachers, bosses, customers and strangers, stick to standard polite Japanese. Learners who suddenly drop [[ガチ]] or [[草]] in a job interview get the same reaction a Japanese person would get saying \"no cap, fr fr\" in an English interview. Kansai-ben from a non-Kansai person is fun among friends but can sound fake if overdone, so sprinkle, don't pour."""),
  ],
  quiz=[
    Q("A friend says [[このケーキやばい]] while smiling. They mean…", ["This cake is amazing", "This cake is dangerous", "This cake is bad", "This cake is old"], 0, "", "c"),
    Q("Your friend says something you totally agree with. Two-syllable reply:", ["[[それな]]", "[[草]]", "[[詰んだ]]", "[[ダルい]]"], 0, "", "l"),
    Q("[[集合何時だっけ？]] — what does っけ add?", ["\"…again?\" (trying to remember)", "a command", "past tense", "a polite request"], 0, "", "g"),
    Q("[[わかんない]] is a contraction of…", ["[[わからない]]", "[[わかりません]]", "[[わかってない]]", "[[わかるない]]"], 0, "", "g"),
    Q("[[予約しとく]] means…", ["I'll book it in advance", "I booked it already", "Don't book it", "I can't book it"], 0, "〜ておく → 〜とく.", "g"),
    Q("Kansai version of [[だめ]]:", ["[[あかん]]", "[[ほんま]]", "[[ちゃう]]", "[[おおきに]]"], 0, "", "c"),
    Q("Kansai [[知らへん]] means…", ["I don't know", "I know", "Do you know?", "I want to know"], 0, "〜へん = 〜ない.", "c"),
    Q("[[なんでやねん！]] is used to…", ["call out something ridiculous (tsukkomi)", "say thank you", "apologize", "say goodbye"], 0, "", "c"),
    Q("Which \"I\" is the safe choice in a job interview?", ["[[私]]", "[[俺]]", "[[うち]]", "[[自分]]"], 0, "", "l"),
    Q("[[推し]] means…", ["your favorite idol, character, or member", "a push notification", "a sale", "a rival"], 0, "", "c"),
    Q("Your report isn't done and it's due in an hour. You mutter…", ["[[詰んだ…]]", "[[エモい…]]", "[[それな…]]", "[[神…]]"], 0, "", "l"),
    Q("[[いいじゃん！]] most closely means…", ["Nice! / That's good!", "Is it good?", "It's not good.", "Good morning."], 0, "", "c"),
    Q("Best rule for using slang and dialect:", ["Mirror the people you're talking to", "Use it with everyone to sound fluent", "Never use it", "Only use it in writing"], 0, "", "l"),
    Q("[[てか、明日ひま？]] — what does てか do?", ["Changes the subject (\"anyway\")", "Makes it polite", "Makes it past tense", "Means \"because\""], 0, "", "g"),
  ])
