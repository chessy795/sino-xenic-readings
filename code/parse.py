"""Turn each source's reading notation into (onset, rime, tone)."""
import re

# ---------- Hanyu Fangyin Zihui (DOC / beidazihui XML): 't.a.i.²²' ----------
SUP = set('⁰¹²³⁴⁵⁶⁷⁸⁹/')


def zihui(s):
    s = s.replace(' ', '.').rstrip('.')
    m = re.match(r'^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹/]*)$', s)
    s, tone = m.group(1).rstrip('.'), m.group(2)
    f = s.split('.')
    if not f: return None
    onset, rime = f[0], ''.join(f[1:])
    if not rime and onset:  # syllabic nasal written as onset only
        rime, onset = onset, ''
    return onset, rime, tone.split('/')[0]


def mch(s):
    """Zihui Middle Chinese label, e.g. 果開一去箇定 = 攝 呼 等 聲 韻 母."""
    if len(s) != 6: return None
    return s[5], s[0] + s[1] + s[2] + s[4], s[3]


# ---------- MCPDict dialect tables: IPA + tone category, e.g. 'nɐp7a' ----------
VOW = set('aeiouyɑɐɒæɛɜəɘɵɤɯʉɨøœɶɪʏʊɔʌᴀᴇɿʅʮʯɚɝɞɷᴇᴀɩɷ')
TONE_RE = re.compile(r'^(.*?)([0-9][0-9a-z]*)?$')


def mcp(s):
    s = re.sub(r'[*`|_=\-~\[\]{}<>]', '', s).strip()
    m = TONE_RE.match(s); seg, tone = m.group(1), m.group(2) or ''
    if not seg: return None
    i = next((k for k, ch in enumerate(seg) if ch in VOW), None)
    if i is None:
        return '', seg, tone
    return seg[:i], seg[i:], tone


# ---------- targets (Maigo MCPDict 2016 database) ----------
def clean_list(v, historical=False):
    """'[1]*dai*[2]|da|' -> ['dai', 'da'] in listed order. Japanese 'tyou(tyau)': modern spelling, or the
    historical kana spelling in brackets when historical=True."""
    if not v: return []
    v = re.sub(r'\[\d+\]', ',', v)
    out = []
    for x in v.split(','):
        if historical and '(' in x:
            m = re.search(r'\((.*?)\)', x); x = re.sub(r'[*|`]', '', m.group(1))
        x = re.sub(r'\(.*?\)', '', x)
        x = re.sub(r'[*|`\[\] ]', '', x).strip()
        if x: out.append(x)
    return out


def korean(s):  # Revised Romanization
    i = next((k for k, ch in enumerate(s) if ch in 'aeiouwy'), len(s))
    return s[:i], s[i:], ''


def japanese(s):  # Kunrei romaji, modern kana spelling
    i = next((k for k, ch in enumerate(s) if ch in 'aeiou'), len(s))
    return s[:i], s[i:], ''


VI_ON = sorted(['ngh', 'ng', 'nh', 'ch', 'gh', 'gi', 'kh', 'ph', 'th', 'tr', 'qu', 'dd', 'b', 'c', 'd', 'g', 'h', 'k', 'l',
                'm', 'n', 'p', 'r', 's', 't', 'v', 'x'], key=len, reverse=True)


def vietnamese(s):  # Telex: tone letter last (s f r x j), none = level
    tone = '0'
    if len(s) > 1 and s[-1] in 'sfrxj': tone, s = s[-1], s[:-1]
    for o in VI_ON:
        if s.startswith(o) and len(s) > len(o):
            if o == 'gi' and s[2:3] not in 'aeiouwy': o = 'g'  # 'gin' type
            return o, s[len(o):], tone
    return '', s, tone


def mcp_pick(rows):
    """MCPDict rows [(reading, note)] in table order -> one reading. Prefer a reading marked literary (文),
    then unmarked rows, then rows not marked colloquial (白) or semantic loan (訓), then anything."""
    lit = [r for r, n in rows if n.startswith('文') or n.startswith('(文)')]
    plain = [r for r, n in rows if not n]
    nonwhite = [r for r, n in rows if '白' not in n[:3] and '訓' not in n[:3]]
    for group in (lit, plain, nonwhite, [r for r, _ in rows]):
        for r in group:
            p = mcp(r)
            if p: return p
    return None
