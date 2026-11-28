"""Pinyin / zhuyin helpers with Taiwan readings."""
import re, unicodedata
from pypinyin import pinyin, Style, load_phrases_dict, load_single_dict
from pypinyin.constants import PINYIN_DICT
from pypinyin.contrib.tone_convert import to_normal, to_tone3
from pypinyin.style.bopomofo import BopomofoConverter

_BO = BopomofoConverter()
HAN = re.compile(r"[㐀-鿿豈-﫿]")

# Taiwan (Ministry of Education) readings that differ from mainland dictionaries
TW_PHRASES = {
    "垃圾": "lè sè", "星期": "xīng qí", "危險": "wéi xiǎn", "微笑": "wéi xiào", "研究": "yán jiù", "頭髮": "tóu fǎ",
    "企業": "qì yè", "企鵝": "qì é", "時期": "shí qí", "期待": "qí dài", "期間": "qí jiān", "日期": "rì qí", "假期": "jià qí",
    "學期": "xué qí", "期末": "qí mò", "期中": "qí zhōng", "暑期": "shǔ qí", "週期": "zhōu qí", "期限": "qí xiàn",
    "質量": "zhí liàng", "品質": "pǐn zhí", "暫時": "zhàn shí", "微波爐": "wéi bō lú", "細微": "xì wéi",
    "認識": "rèn shì", "知識": "zhī shì", "意識": "yì shì", "誰": "shéi", "和": "hé", "跟": "gēn",
    "頻率": "pín lǜ", "曝光": "pù guāng", "說服": "shuì fú", "血": "xiě", "熟悉": "shóu xī", "成熟": "chéng shóu", "熟": "shóu",
    "一下": "yí xià", "一個": "yí ge", "一樣": "yí yàng", "一定": "yí dìng", "一起": "yì qǐ", "一點": "yì diǎn",
    "不是": "bú shì", "不要": "bú yào", "不會": "bú huì", "不對": "bú duì", "不用": "bú yòng", "不錯": "bú cuò",
    "不客氣": "bú kè qì", "不好意思": "bù hǎo yì si", "東西": "dōng xi", "衣服": "yī fú", "時候": "shí hòu",
    "這裡": "zhè lǐ", "那裡": "nà lǐ", "哪裡": "nǎ lǐ", "這邊": "zhè biān", "那邊": "nà biān", "什麼": "shén me",
    "怎麼": "zěn me", "我們": "wǒ men", "你們": "nǐ men", "他們": "tā men", "朋友": "péng yǒu", "知道": "zhī dào",
    "喜歡": "xǐ huān", "先生": "xiān shēng", "小姐": "xiǎo jiě", "便宜": "pián yí", "漂亮": "piào liàng", "休息": "xiū xí",
    "告訴": "gào sù", "客氣": "kè qì", "時間": "shí jiān", "地方": "dì fāng", "麻煩": "má fán", "舒服": "shū fú",
    "認真": "rèn zhēn", "部分": "bù fèn", "身分": "shēn fèn", "那麼": "nà me", "這麼": "zhè me", "多少": "duō shǎo",
    "了解": "liǎo jiě", "還是": "hái shì", "還有": "hái yǒu", "還好": "hái hǎo", "還沒": "hái méi",
    "生意": "shēng yì", "姊姊": "jiě jie", "妹妹": "mèi mei", "爸爸": "bà ba", "媽媽": "mā ma", "哥哥": "gē ge", "弟弟": "dì di",
    "這個": "zhè ge", "那個": "nà ge", "哪個": "nǎ ge", "好喔": "hǎo o", "覺得": "jué de", "蚵仔煎": "é zǎi jiān", "蚵仔": "é zǎi",
    "幹嘛": "gàn má", "蛤": "há", "欸": "èi", "齁": "hō", "沒有": "méi yǒu", "什麼時候": "shén me shí hòu", "怎麼樣": "zěn me yàng",
    "不得不": "bù dé bù", "免得": "miǎn de", "懂得": "dǒng de", "值得": "zhí dé", "取得": "qǔ dé", "獲得": "huò dé",
    "著名": "zhù míng", "顯著": "xiǎn zhù", "著作": "zhù zuò", "著急": "zháo jí", "著涼": "zháo liáng", "著火": "zháo huǒ", "撇步": "piě bù", "睡著": "shuì zháo", "找不著": "zhǎo bù zháo", "肚子": "dù zi", "相處": "xiāng chǔ", "記得": "jì de", "倒垃圾": "dào lè sè", "垃圾桶": "lè sè tǒng", "垃圾車": "lè sè chē", "沒空": "méi kòng", "有空": "yǒu kòng", "西門町": "xī mén dīng", "一切": "yí qiè", "親切": "qīn qiè", "切記": "qiè jì", "感應": "gǎn yìng", "反應": "fǎn yìng", "適應": "shì yìng", "答應": "dā yìng", "應該": "yīng gāi",
    "謝謝": "xiè xie", "看看": "kàn kàn", "聊天": "liáo tiān", "捷運": "jié yùn", "機車": "jī chē", "腳踏車": "jiǎo tà chē",
}
TW_SINGLE = {ord("期"): "qí", ord("危"): "wéi", ord("微"): "wéi", ord("究"): "jiù", ord("髮"): "fǎ", ord("企"): "qì",
             ord("暫"): "zhàn", ord("質"): "zhí", ord("誰"): "shéi", ord("熟"): "shóu", ord("識"): "shì", ord("垃"): "lè", ord("圾"): "sè", ord("喔"): "o", ord("切"): "qiē", ord("囉"): "luo", ord("呷"): "xiā", ord("咧"): "lie", ord("耶"): "ye", ord("著"): "zhe", ord("欸"): "èi", ord("蛤"): "há", ord("齁"): "hō"}
load_phrases_dict({k: [[s] for s in v.split()] for k, v in TW_PHRASES.items()})
load_single_dict(TW_SINGLE)

def strip_tones(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").replace("ü", "v")
SYL = set()
for v in PINYIN_DICT.values():
    for p in v.split(","):
        n = to_normal(p).replace("ü", "v")
        if n.isalpha(): SYL.add(n)
SYL |= {"r"}  # erhua tail

def tone_of(syl):
    for c in unicodedata.normalize("NFD", syl):
        if c == "̄": return 1
        if c == "́": return 2
        if c == "̌": return 3
        if c == "̀": return 4
    return 5

def split_pinyin(p, n=None):
    """Split a pinyin word like 'wǒmen' into syllables. If n is given, require exactly n syllables."""
    raw = re.sub(r"[\s'’\-·]+", " ", p.strip().lower())
    out = []
    for chunk in raw.split():
        base = strip_tones(chunk)
        if len(base) != len(chunk):  # combining chars normalised differently; fall back to char-by-char
            chunk = unicodedata.normalize("NFC", chunk); base = strip_tones(chunk)
        L = len(base); best = {L: []}
        for i in range(L - 1, -1, -1):
            for j in range(min(L, i + 6), i, -1):
                if base[i:j] in SYL and j in best:
                    cand = [(i, j)] + best[j]
                    if i not in best or len(cand) < len(best[i]): best[i] = cand
        if 0 not in best: return None
        out += [chunk[i:j] for i, j in best[0]]
    if n is not None and len(out) != n:
        return None
    return out

def zhuyin(syl):
    t = tone_of(syl)
    try: z = _BO.to_bopomofo(unicodedata.normalize("NFC", syl.replace("v", "ü")))
    except Exception: return syl
    z = z.replace("˙", "")
    return ("˙" + z) if t == 5 else z

def word_readings(word, given=None):
    """Return list of (char, pinyin, zhuyin) for each Han char in word. Uses the given pinyin (TOCFL) if it splits cleanly."""
    chars = [c for c in word if HAN.match(c)]
    syls = split_pinyin(given, len(chars)) if given else None
    if syls is None:
        syls = [x[0] for x in pinyin(word, style=Style.TONE, heteronym=False, errors="ignore")]
        syls = [s for s in syls if s]
        if len(syls) != len(chars): syls = [pinyin(c, style=Style.TONE)[0][0] for c in chars]
    syls = list(syls)
    for k, c in enumerate(chars[:-1]):
        nt = tone_of(syls[k + 1])
        if c == "不" and strip_tones(syls[k]) == "bu" and nt == 4: syls[k] = "bú"
        if c == "一" and syls[k] == "yī" and (k == 0 or chars[k - 1] not in "第十") and chars[k + 1] not in "二三四五六七八九十":
            syls[k] = "yí" if nt in (4, 5) else "yì"
    return [(c, s, zhuyin(s)) for c, s in zip(chars, syls)]

def sentence_readings(text):
    """Per-character readings for a sentence (Taiwan overrides applied). Returns list of (token, pinyin or None)."""
    out = []; segs = pinyin(text, style=Style.TONE, errors=lambda x: [[ch] for ch in x])
    # pypinyin returns one item per Han char and passes other chars through
    i = 0
    for s in segs:
        r = s[0]
        if i < len(text) and HAN.match(text[i]): out.append([text[i], r]); i += 1
        else:
            out.append([text[i], None]); i += 1
    # tone sandhi for 不 and 一, written the way it is actually pronounced
    for k, (ch, r) in enumerate(out):
        nxt = out[k + 1][1] if k + 1 < len(out) else None
        prv = out[k - 1][0] if k else ""
        if ch == "不" and r in ("bù", "bu") and nxt and tone_of(nxt) == 4: out[k][1] = "bú"
        if ch == "得" and k + 1 < len(out) and r == "dé" and prv not in ("不", "值", "取", "獲", "獲", "難", "心", "所"):
            n1 = out[k + 1][0]
            if prv and prv in "我你他她們就也還" and n1 not in "到了出": out[k][1] = "děi"
            elif n1 in "很好不太超真非多快慢清蠻滿挺有懂完起下動見更越這那亂要": out[k][1] = "de"
            elif n1 == "到" and prv and prv not in "我你他她它們": out[k][1] = "de"
        if ch == "一" and r == "yī" and nxt and (not prv or prv not in "第十") and HAN.match(out[k + 1][0]) and out[k + 1][0] not in "二三四五六七八九十":
            out[k][1] = "yí" if tone_of(nxt) in (4, 5) else "yì"
    return [tuple(x) for x in out]

if __name__ == "__main__":
    for w, p in [("我們", "wǒmen"), ("謝謝", "xièxie"), ("垃圾", None), ("不好意思", "bùhǎoyìsi"), ("西安", "xī'ān"), ("女兒", "nǚér")]:
        print(w, word_readings(w, p))
    print(sentence_readings("我們星期六去捷運站，好不好？"))
