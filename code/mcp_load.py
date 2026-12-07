"""Load readings from the osfans MCPDict database (data/osfans/x/assets/databases/mcpdict.db).
Characters keyed in simplified form are mapped to their traditional forms (Unihan kTraditionalVariant)
when the table does not list the traditional character itself."""
import sqlite3, collections, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'data/osfans/x/assets/databases/mcpdict.db')
INFO_COLS = '語言,簡稱,版本,文件名,網站,網址,方言島,地圖集二排序,地圖集二顏色,地圖集二分區,音典排序,音典顏色,音典分區,音典過渡分區,行政區級別,省,市,縣,鎮,村,自然村,地點,經緯度,地圖級別,作者,錄入人,維護人,推薦人,發音合作人,字表修改情況,字表品質,字表品質説明,字表來源,參考文獻,補充閲讀,音系說明,說明,繁簡,聲調,歷史音,解析日志,同音字表,字數,□數,音節數,不帶調音節數'.split(',')


def trad_map():
    m = collections.defaultdict(set)
    for ln in open(os.path.join(ROOT, 'data/unihan/Unihan_Variants.txt'), encoding='utf8'):
        if '\tkTraditionalVariant\t' in ln:
            cp, _, v = ln.rstrip('\n').split('\t'); s = chr(int(cp[2:], 16))
            for t in v.split():
                t = chr(int(t[2:], 16))
                if t != s: m[s].add(t)
    return m


def info():
    c = sqlite3.connect(DB)
    return {r[2]: dict(zip(INFO_COLS, r[1:])) for r in c.execute('select * from info_content')}


def load(langs):
    """-> {lang: {char: [(reading, note), ...]}} in table order, simplified mapped to traditional."""
    c = sqlite3.connect(DB); tm = trad_map(); want = set(langs)
    raw = {l: collections.defaultdict(list) for l in langs}
    for z, l, r, n in c.execute('select c0, c1, c2, c3 from langs_content order by id'):
        if l in want:
            for ch in z.split(): raw[l][ch].append((r, n or ''))
    out = {}
    for l, d in raw.items():
        e = dict(d)
        for ch, v in d.items():
            ts = tm.get(ch, ())
            if len(ts) == 1:  # skip simplified forms that stand for several traditional characters
                for t in ts:
                    if t not in d: e.setdefault(t, v)
        out[l] = e
    return out
