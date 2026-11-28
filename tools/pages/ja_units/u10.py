from lang_common import q
def Q(*a, **k): return q(*a, lang="ja", **k)

U = dict(n=10, title="Part-time job keigo", stage="JLPT N3",
  h1="[[かしこまりました]]: keigo at your [[バイト]]",
  intro="Keigo (敬語, respectful language) scares learners, but you only need a few dozen set phrases to work a café counter, call a shop, or email a teacher. Learn the real workplace version, including the \"part-time job keigo\" that purists complain about and everyone uses.",
  desc="Japanese Unit 10 (N3): 尊敬語 and 謙譲語, お〜になる / お〜する, special keigo verbs, set phrases for work, phone calls and emails, バイト敬語, 報連相, senpai and kohai.",
  blocks=[
    ("ch", "How keigo works", "Keigo"),
    ("html", "Three layers of politeness", """<p>You already know the base layer, <b>丁寧語</b> (teineigo): です and ます. Keigo adds two more, and the trick is <i>direction</i>:</p>
<ul><li><b>尊敬語</b> (sonkeigo, respectful): raises the <i>other</i> person's actions. The customer [[いらっしゃる]] (comes), the boss [[召し上がる]] (eats).</li>
<li><b>謙譲語</b> (kenjōgo, humble): lowers <i>your own</i> actions toward them. I [[伺う]] (visit / ask), I [[申す]] (say).</li></ul>
<p>Never use respectful verbs about yourself, and never use humble verbs about a customer. And when talking to outsiders (customers, other companies), even your own boss counts as \"your side\" and gets humble forms: [[田中は席を外しております]] (Tanaka is away from his desk), with no さん.</p>"""),
    ("gram", "お〜になる (respectful) / お〜する (humble)", "[[お + stem + になる]] · [[お + stem + する]]",
     "Most verbs make keigo with a formula. Respectful: <b>お + stem + になる</b>. Humble: <b>お + stem + する</b> (いたす is even humbler). Sino-Japanese する-verbs take <b>ご</b>: [[ご説明します]].",
     [("{先生|せんせい}はもうお{帰|かえ}りになりました。", "The teacher has already gone home."),
      ("こちらでお{待|ま}ちになりますか？", "Will you wait here?"),
      ("お{荷物|にもつ}、お{持|も}ちします。", "Let me carry your bags."),
      ("{後|のち}ほどご{連絡|れんらく}いたします。", "I'll contact you later.")]),
    ("html", "The special keigo verbs (learn these as words)", """<p>The most common verbs have their own keigo forms instead of the formula:</p>
<table class="vt"><tr><th>Plain</th><th>Respectful (them)</th><th>Humble (me)</th></tr>
<tr><td>[[いる]] be</td><td>[[いらっしゃる]]</td><td>[[おる]]</td></tr>
<tr><td>[[行く・来る]] go, come</td><td>[[いらっしゃる]]</td><td>[[参る]] · [[伺う]] (visit)</td></tr>
<tr><td>[[言う]] say</td><td>[[おっしゃる]]</td><td>[[申す]] · [[申し上げる]]</td></tr>
<tr><td>[[食べる・飲む]] eat, drink</td><td>[[召し上がる]]</td><td>[[いただく]]</td></tr>
<tr><td>[[する]] do</td><td>[[なさる]]</td><td>[[いたす]]</td></tr>
<tr><td>[[見る]] see</td><td>[[ご覧になる]]</td><td>[[拝見する]]</td></tr>
<tr><td>[[知っている]] know</td><td>[[ご存知だ]]</td><td>[[存じている]]</td></tr>
<tr><td>[[ある]] there is</td><td colspan="2">[[ござる]] (polite: [[ございます]])</td></tr></table>
<p>Start with five: [[いらっしゃいませ]], [[おっしゃる]], [[申します]] (my name is), [[いただきます]], [[ございます]]. They cover most of daily life.</p>"""),
    ("ch", "At work", "Work"),
    ("scene", "First shift at a café", "Your trainer, Ms. Kimura (your senpai), walks you through the counter.", [
      ("木", "おはようございます！{今日|きょう}からよろしくね。", "Morning! Glad to have you starting today."),
      ("A", "よろしくお{願|ねが}いします！", "Thank you, I'll do my best!"),
      ("木", "お{客様|きゃくさま}が{来|き}たら、まず「いらっしゃいませ、こちらでお{召|め}し{上|あ}がりですか？」って{聞|き}いてね。", "When a customer comes, first ask \"Welcome, will you be eating here?\""),
      ("A", "はい。「お{持|も}ち{帰|かえ}りですか？」も{使|つか}えますか？", "OK. Can I also use \"Is it to go?\""),
      ("木", "うん、{大丈夫|だいじょうぶ}。{注文|ちゅうもん}を{受|う}けたら、{必|かなら}ず{繰|く}り{返|かえ}して{確認|かくにん}してね。", "Yep. After you take an order, always repeat it back to confirm."),
      ("A", "かしこまりました。わからないことがあったら、{聞|き}いてもいいですか？", "Understood. If there's something I don't know, may I ask you?"),
      ("木", "もちろん！{報連相|ほうれんそう}が{一番|いちばん}{大事|だいじ}だからね。", "Of course! Reporting, keeping people posted, and asking is the most important thing."),
    ], "Ms. Kimura talks to <i>you</i> casually (she's your senpai) but trains you in keigo for <i>customers</i>. That's normal: politeness depends on who you're talking to."),
    ("phrases", "Counter phrases you'll say all day", [
      ("いらっしゃいませ、こんにちは！", "Hello, welcome!", "Many chains add こんにちは to sound friendlier."),
      ("{店内|てんない}でお{召|め}し{上|あ}がりですか？", "Will you be eating in?", "Answer from customers: [[店内で]] or [[持ち帰りで]]."),
      ("かしこまりました", "Certainly / understood", "The keigo version of わかりました. You'll say it 100 times a shift."),
      ("{少々|しょうしょう}お{待|ま}ちください", "Please wait a moment", ""),
      ("お{待|ま}たせいたしました", "Sorry to keep you waiting", "Said when you bring anything, even if the wait was 10 seconds."),
      ("{申|もう}し{訳|わけ}ございません", "I'm very sorry", "The serious apology. Casual すみません isn't enough with customers."),
      ("またお{越|こ}しくださいませ", "Please come again", ""),
    ]),
    ("phrases", "Talking to coworkers", [
      ("お{疲|つか}れ{様|さま}です", "Hi / good work", "Greeting when arriving, passing someone, or starting a call."),
      ("お{先|さき}に{失礼|しつれい}します", "Excuse me for leaving first", "Say it when you leave before others."),
      ("お{疲|つか}れ{様|さま}でした", "Good work today", "The reply to お先に失礼します."),
      ("{遅|おく}れて{申|もう}し{訳|わけ}ありません", "I'm sorry for being late", ""),
      ("シフト{代|か}わってもらえませんか？", "Could you cover my shift?", ""),
      ("{確認|かくにん}します", "I'll check", "Better than guessing. Locals say it constantly."),
    ]),
    ("gram", "バイト敬語: the keigo purists hate", "[[〜になります]] · [[〜のほう]] · [[〜でよろしかったでしょうか]]",
     "Service workers developed their own polite style, nicknamed <b>バイト敬語</b> or <b>コンビニ敬語</b>. Language columns criticize it, but you'll hear it everywhere, and it's fine to recognize and use at work.",
     [("こちら、アイスコーヒーになります。", "This is your iced coffee. (lit. \"this becomes\"; standard: でございます)"),
      ("お{会計|かいけい}のほう、{八百円|はっぴゃくえん}です。", "Your total (\"in the direction of the check\") is 800 yen."),
      ("ご{注文|ちゅうもん}は{以上|いじょう}でよろしかったでしょうか？", "Will that be all? (past tense for politeness; standard: よろしいでしょうか)"),
      ("{千円|せんえん}からお{預|あず}かりします。", "Out of 1,000 yen. (lit. \"I'll hold from 1,000\")")]),
    ("ch", "Phones and emails", "Phone & email"),
    ("scene", "Calling to say you're sick", "You wake up with a fever and call the café manager.", [
      ("店", "はい、カフェ・ミドリでございます。", "Hello, this is Café Midori."),
      ("A", "お{疲|つか}れ{様|さま}です。アルバイトのスミスです。{店長|てんちょう}はいらっしゃいますか？", "Hi, this is Smith, the part-timer. Is the manager there?"),
      ("店", "{少々|しょうしょう}お{待|ま}ちください。", "One moment, please."),
      ("長", "はい、{店長|てんちょう}の{山田|やまだ}です。", "Yes, this is Yamada, the manager."),
      ("A", "{朝早|あさはや}くに{申|もう}し{訳|わけ}ありません。{熱|ねつ}が{出|で}てしまって、{今日|きょう}お{休|やす}みをいただけないでしょうか。", "Sorry for calling so early. I've come down with a fever. Could I take today off?"),
      ("長", "わかりました。お{大事|だいじ}にね。", "Understood. Take care of yourself."),
      ("A", "ご{迷惑|めいわく}をおかけしてすみません。{失礼|しつれい}します。", "Sorry for the trouble. Goodbye."),
    ], "[[お休みをいただく]] (humbly receive a day off) and [[ご迷惑をおかけします]] (I'm causing you trouble) are the golden phrases for calling in. Phone calls end with [[失礼します]], not さようなら."),
    ("phrases", "Phone phrases", [
      ("もしもし", "Hello? (on the phone)", "For personal calls. Businesses answer with [[はい、〜でございます]]."),
      ("〜と{申|もう}します", "My name is ~", "Humble 言う."),
      ("〜さんはいらっしゃいますか？", "Is ~ there?", ""),
      ("{折|お}り{返|かえ}しお{電話|でんわ}いたします", "I'll call you back", ""),
      ("お{電話|でんわ}{遠|とお}いようなのですが…", "You sound far away (I can't hear you well)", "The polite way to say the connection is bad."),
      ("{失礼|しつれい}いたします", "Goodbye (formal)", "Wait for the other person to hang up first."),
    ]),
    ("html", "A polite email to a teacher", """<p>Japanese emails follow a template. Here's one asking to reschedule. Notice the opening and closing formulas.</p>
<div class="gp-pat" style="display:block;font-weight:500">[[山田先生]]<br><br>[[お世話になっております。]]<br>[[二年のスミスです。]]<br><br>[[明日の面談の件ですが、急用ができてしまい、伺うことができなくなりました。]]<br>[[大変申し訳ございませんが、来週のご都合はいかがでしょうか。]]<br><br>[[お忙しいところ恐れ入りますが、よろしくお願いいたします。]]<br><br>[[スミス]]</div>
<p><b>Line by line:</b> Teacher Yamada. / Thank you for your continued support (fixed opener). / This is Smith, second year. / About tomorrow's meeting: something urgent came up and I can't come. / I'm very sorry, but how is your schedule next week? / I know you're busy, but I'd appreciate it. / Smith.</p>"""),
    ("local", "Textbook vs. real life (at work)", [
      ("わかりました。", "かしこまりました。", "\"Understood.\" To customers and bosses, わかりました sounds too plain."),
      ("すみません。", "{申|もう}し{訳|わけ}ございません。", "\"I'm very sorry.\" When something actually went wrong."),
      ("{帰|かえ}ります。", "お{先|さき}に{失礼|しつれい}します。", "\"I'm heading out.\" Never just leave silently."),
      ("{休|やす}みたいです。", "お{休|やす}みをいただけないでしょうか。", "\"Could I take the day off?\""),
      ("{見|み}ました。", "{拝見|はいけん}しました。", "\"I've seen it (your document).\" Humble 見る."),
    ]),
    ("culture", "Work culture: 報連相 and the senpai system", """[[報連相]] (hōrensō, also \"spinach\") is drilled into every new worker: [[報告]] report results, [[連絡]] keep people informed, [[相談]] consult before deciding. Asking questions is seen as responsible, not weak. Seniority matters: your [[先輩]] trains you and may treat you to food; you show respect and do the small chores. People arrive 5–10 minutes early, say お疲れ様です to everyone, and nobody leaves without お先に失礼します. Part-time jobs ([[バイト]]) are super common for students and are where many learners get fluent fast."""),
  ],
  quiz=[
    Q("A customer asks a question you can't answer. Best response?", ["[[確認いたしますので、少々お待ちください。]]", "[[わかりません。]]", "[[知らない。]]", "[[それはちょっと…]]"], 0, "", "l"),
    Q("Respectful (for a customer) form of [[食べる]]:", ["[[召し上がる]]", "[[いただく]]", "[[参る]]", "[[申す]]"], 0, "いただく is humble (for yourself).", "g"),
    Q("Humble form of [[言う]] (introducing yourself):", ["[[申します]]", "[[おっしゃいます]]", "[[言われます]]", "[[ご覧になります]]"], 0, "〜と申します = my name is.", "g"),
    Q("Respectful form of [[いる]] (\"Is the manager in?\"):", ["[[いらっしゃいますか]]", "[[おりますか]]", "[[ございますか]]", "[[参りますか]]"], 0, "", "g"),
    Q("\"Let me carry your bags\" (humble):", ["[[お荷物、お持ちします。]]", "[[お荷物、お持ちになります。]]", "[[お荷物、持ってあげます。]]", "[[お荷物、召し上がります。]]"], 0, "お + stem + する = humble.", "g"),
    Q("Talking to a customer about your own manager Tanaka:", ["[[田中はただいま席を外しております。]]", "[[田中さんはいらっしゃいません。]]", "[[田中様はお休みになっています。]]", "[[田中先生はいません。]]"], 0, "Your own side gets humble forms and no さん.", "l"),
    Q("You leave work before your coworkers. Say:", ["[[お先に失礼します。]]", "[[さようなら。]]", "[[いってきます。]]", "[[お疲れ様でした。]]"], 0, "They reply お疲れ様でした.", "l"),
    Q("You bring a customer's drink after 10 seconds. You say:", ["[[お待たせいたしました。]]", "[[少々お待ちください。]]", "[[いらっしゃいませ。]]", "[[かしこまりました。]]"], 0, "", "l"),
    Q("[[こちら、アイスコーヒーになります]] is an example of…", ["バイト敬語 (service-job keigo)", "humble keigo", "Kansai dialect", "a mistake nobody makes"], 0, "Standard would be でございます.", "c"),
    Q("Calling in sick: the polite request?", ["[[お休みをいただけないでしょうか。]]", "[[休みます。]]", "[[休んでもいい？]]", "[[休みたいです。]]"], 0, "", "l"),
    Q("How do business phone calls end?", ["[[失礼します / 失礼いたします]]", "[[さようなら]]", "[[バイバイ]]", "[[もしもし]]"], 0, "", "l"),
    Q("What does [[報連相]] stand for?", ["report, inform, consult", "rest, eat, sleep", "greet, bow, thank", "phone, email, meet"], 0, "", "c"),
    Q("Opening line of a work or school email:", ["[[お世話になっております。]]", "[[おはよう！]]", "[[はじめまして、元気？]]", "[[お疲れ様でした。]]"], 0, "", "l"),
    Q("Humble form of [[見る]] (\"I've seen your document\"):", ["[[拝見しました]]", "[[ご覧になりました]]", "[[見られました]]", "[[お見えになりました]]"], 0, "", "g"),
  ])
