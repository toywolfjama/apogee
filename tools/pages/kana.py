"""Kana tables and zhuyin table shared by the charts and the flashcard decks."""
GOJUON = [  # (row label, [(hiragana, romaji) or None])
    ("a", [("あ", "a"), ("い", "i"), ("う", "u"), ("え", "e"), ("お", "o")]),
    ("k", [("か", "ka"), ("き", "ki"), ("く", "ku"), ("け", "ke"), ("こ", "ko")]),
    ("s", [("さ", "sa"), ("し", "shi"), ("す", "su"), ("せ", "se"), ("そ", "so")]),
    ("t", [("た", "ta"), ("ち", "chi"), ("つ", "tsu"), ("て", "te"), ("と", "to")]),
    ("n", [("な", "na"), ("に", "ni"), ("ぬ", "nu"), ("ね", "ne"), ("の", "no")]),
    ("h", [("は", "ha"), ("ひ", "hi"), ("ふ", "fu"), ("へ", "he"), ("ほ", "ho")]),
    ("m", [("ま", "ma"), ("み", "mi"), ("む", "mu"), ("め", "me"), ("も", "mo")]),
    ("y", [("や", "ya"), None, ("ゆ", "yu"), None, ("よ", "yo")]),
    ("r", [("ら", "ra"), ("り", "ri"), ("る", "ru"), ("れ", "re"), ("ろ", "ro")]),
    ("w", [("わ", "wa"), None, None, None, ("を", "o (wo)")]),
    ("n", [("ん", "n"), None, None, None, None]),
]
DAKUTEN = [
    ("g", [("が", "ga"), ("ぎ", "gi"), ("ぐ", "gu"), ("げ", "ge"), ("ご", "go")]),
    ("z", [("ざ", "za"), ("じ", "ji"), ("ず", "zu"), ("ぜ", "ze"), ("ぞ", "zo")]),
    ("d", [("だ", "da"), ("ぢ", "ji"), ("づ", "zu"), ("で", "de"), ("ど", "do")]),
    ("b", [("ば", "ba"), ("び", "bi"), ("ぶ", "bu"), ("べ", "be"), ("ぼ", "bo")]),
    ("p", [("ぱ", "pa"), ("ぴ", "pi"), ("ぷ", "pu"), ("ぺ", "pe"), ("ぽ", "po")]),
]
YOON = [
    ("ky", [("きゃ", "kya"), ("きゅ", "kyu"), ("きょ", "kyo")]), ("sh", [("しゃ", "sha"), ("しゅ", "shu"), ("しょ", "sho")]),
    ("ch", [("ちゃ", "cha"), ("ちゅ", "chu"), ("ちょ", "cho")]), ("ny", [("にゃ", "nya"), ("にゅ", "nyu"), ("にょ", "nyo")]),
    ("hy", [("ひゃ", "hya"), ("ひゅ", "hyu"), ("ひょ", "hyo")]), ("my", [("みゃ", "mya"), ("みゅ", "myu"), ("みょ", "myo")]),
    ("ry", [("りゃ", "rya"), ("りゅ", "ryu"), ("りょ", "ryo")]), ("gy", [("ぎゃ", "gya"), ("ぎゅ", "gyu"), ("ぎょ", "gyo")]),
    ("j", [("じゃ", "ja"), ("じゅ", "ju"), ("じょ", "jo")]), ("by", [("びゃ", "bya"), ("びゅ", "byu"), ("びょ", "byo")]),
    ("py", [("ぴゃ", "pya"), ("ぴゅ", "pyu"), ("ぴょ", "pyo")]),
]
KATA_EXTRA = [("ティ", "ti"), ("ディ", "di"), ("トゥ", "tu"), ("ファ", "fa"), ("フィ", "fi"), ("フェ", "fe"), ("フォ", "fo"),
              ("ウィ", "wi"), ("ウェ", "we"), ("ウォ", "wo"), ("ヴァ", "va"), ("ヴィ", "vi"), ("ヴ", "vu"), ("シェ", "she"),
              ("ジェ", "je"), ("チェ", "che"), ("デュ", "dyu"), ("ツァ", "tsa")]

def to_kata(s):
    return "".join(chr(ord(c) + 0x60) if "ぁ" <= c <= "ゖ" else c for c in s)

def all_kana(kata=False):
    out = []
    for _, row in GOJUON + DAKUTEN:
        out += [x for x in row if x]
    for _, row in YOON:
        out += row
    if kata:
        out = [(to_kata(k), r) for k, r in out] + KATA_EXTRA
    return out

# Zhuyin (bopomofo): symbol, pinyin equivalent, example word (trad, pinyin, meaning), group
ZHUYIN = [
    ("ㄅ", "b", "爸", "bà", "dad", "initial"), ("ㄆ", "p", "怕", "pà", "afraid", "initial"), ("ㄇ", "m", "媽", "mā", "mom", "initial"),
    ("ㄈ", "f", "飯", "fàn", "rice / meal", "initial"), ("ㄉ", "d", "大", "dà", "big", "initial"), ("ㄊ", "t", "他", "tā", "he", "initial"),
    ("ㄋ", "n", "你", "nǐ", "you", "initial"), ("ㄌ", "l", "來", "lái", "come", "initial"), ("ㄍ", "g", "哥", "gē", "older brother", "initial"),
    ("ㄎ", "k", "可", "kě", "can", "initial"), ("ㄏ", "h", "好", "hǎo", "good", "initial"), ("ㄐ", "j", "家", "jiā", "home", "initial"),
    ("ㄑ", "q", "去", "qù", "go", "initial"), ("ㄒ", "x", "小", "xiǎo", "small", "initial"), ("ㄓ", "zh", "知", "zhī", "know", "initial"),
    ("ㄔ", "ch", "吃", "chī", "eat", "initial"), ("ㄕ", "sh", "是", "shì", "to be", "initial"), ("ㄖ", "r", "日", "rì", "day / sun", "initial"),
    ("ㄗ", "z", "字", "zì", "character", "initial"), ("ㄘ", "c", "菜", "cài", "dish / vegetable", "initial"), ("ㄙ", "s", "四", "sì", "four", "initial"),
    ("ㄧ", "i / y", "一", "yī", "one", "medial"), ("ㄨ", "u / w", "五", "wǔ", "five", "medial"), ("ㄩ", "ü / yu", "魚", "yú", "fish", "medial"),
    ("ㄚ", "a", "啊", "a", "ah!", "final"), ("ㄛ", "o", "喔", "ō", "oh", "final"), ("ㄜ", "e", "餓", "è", "hungry", "final"),
    ("ㄝ", "ê (as in ie)", "謝", "xiè", "thank", "final"), ("ㄞ", "ai", "愛", "ài", "love", "final"), ("ㄟ", "ei", "飛", "fēi", "fly", "final"),
    ("ㄠ", "ao", "好", "hǎo", "good", "final"), ("ㄡ", "ou", "有", "yǒu", "have", "final"), ("ㄢ", "an", "安", "ān", "peace", "final"),
    ("ㄣ", "en", "人", "rén", "person", "final"), ("ㄤ", "ang", "糖", "táng", "sugar", "final"), ("ㄥ", "eng", "冷", "lěng", "cold", "final"),
    ("ㄦ", "er", "二", "èr", "two", "final"),
]
TONE_MARKS = [("1st", "ˉ (no mark)", "high, flat", "媽 mā"), ("2nd", "ˊ", "rising, like a question", "麻 má"),
              ("3rd", "ˇ", "low dip", "馬 mǎ"), ("4th", "ˋ", "sharp fall", "罵 mà"), ("neutral", "˙", "light and short", "嗎 ma")]
