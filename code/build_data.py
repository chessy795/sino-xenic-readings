"""Build the reading tables.  Run: python -I -X utf8 code/build_data.py
Writes work/readings_<panel>.pkl with read[c][v] = (onset, rime, tone):
  zihui  - the 18 Hanyu Fangyin Zihui dialects (DOC / Lexibank beidazihui), one data source, the main panel
  wide   - zihui + one MCPDict table per Language Atlas of China subgroup the Zihui lacks (rule below)
  check  - the same cities from MCPDict, to test whether the data source changes the scores
Targets (Maigo MCPDict 2016 database, dictionary order): Sino-Korean, Go-on, Kan-on, Sino-Vietnamese, and Go-on and
Kan-on in historical kana spelling. Middle Chinese: the Zihui's own class label for each character.
"""
import os, re, sys, pickle, sqlite3, collections, zipfile, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse, mcp_load
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'work'); os.makedirs(W, exist_ok=True)
LOG = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s)

# ---------------- Zihui (18 dialects) ----------------
ZH = ['Beijing', 'Jinan', 'Xi_an', 'Taiyuan', 'Hankou', 'Chengdu', 'Yangzhou', 'Suzhou', 'Wenzhou', 'Shanghai',
      'Changsha', 'Shuangfeng', 'Nanchang', 'Meixian', 'Guangzhou', 'Xiamen', 'Chaozhou', 'Fuzhou']
xml = open(os.path.join(ROOT, 'data/beidazihui/doc_edit.xml'), encoding='utf8').read()
AMB = collections.defaultdict(set)  # AMB[c] = varieties listing more than one segmental reading for c
zread = collections.defaultdict(dict); mc = {}; nlit = collections.Counter(); ndup = 0; nmulti = collections.Counter()
for m in re.finditer(r'<entry char="(.)">(.*?)</entry>', xml, re.S):
    ch, body = m.group(1), m.group(2)
    if ch in zread or ch in mc:  # a character with a second entry (another Middle Chinese reading): keep the first
        ndup += 1; continue
    mm = re.search(r'<mch>(.*?)</mch>', body)
    if mm and parse.mch(mm.group(1)): mc[ch] = parse.mch(mm.group(1))
    per = collections.defaultdict(list)
    for t in re.finditer(r'<taxon name="([^"]+)"[^>]*>.*?<phon>(.*?)</phon><wen>(\w+)</wen>', body, re.S):
        p = parse.zihui(t.group(2))
        if p: per[t.group(1)].append((p, t.group(3) == 'True'))
    for v, lst in per.items():
        if v not in ZH: continue
        lit = [p for p, w in lst if w]
        zread[ch][v] = lit[0] if lit else lst[0][0]
        if lit and len(lst) > 1: nlit[v] += 1
        if not lit and len({p for p, _ in lst}) > 1: nmulti[v] += 1
        if len({p[:2] for p, _ in lst}) > 1: AMB[ch].add(v)
log(f'Zihui: {len(zread)} characters kept, {ndup} later duplicate entries dropped')
log('literary reading chosen over a listed colloquial one:', dict(nlit))
log('characters with several unmarked readings (first used):', dict(nmulti))

# ---------------- targets ----------------
zp = os.path.join(ROOT, 'data/maigo/x/mcpdict.db')
if not os.path.exists(zp): zipfile.ZipFile(os.path.join(ROOT, 'data/maigo/mcpdict.zip')).extractall(os.path.join(ROOT, 'data/maigo/x'))
TG = {'Korean': ('kr', parse.korean, False), 'Go-on': ('jp_go', parse.japanese, False), 'Kan-on': ('jp_kan', parse.japanese, False),
      'Vietnamese': ('vn', parse.vietnamese, False), 'Go-on-hist': ('jp_go', parse.japanese, True), 'Kan-on-hist': ('jp_kan', parse.japanese, True)}
tread = collections.defaultdict(dict)
con = sqlite3.connect(zp); con.row_factory = sqlite3.Row
for r in con.execute('select * from mcpdict'):
    ch = chr(int(r['unicode'], 16))
    for name, (col, fn, hist) in TG.items():
        lst = parse.clean_list(r[col], hist)
        if lst: tread[ch][name] = fn(lst[0])
TARGETS = list(TG)
base = sorted(c for c in zread if c in mc and all(t in tread[c] for t in TARGETS))
log(f'base set (Zihui character with MC label and all targets): {len(base)}')

# ---------------- MCPDict tables ----------------
info = mcp_load.info()
ATLAS = ['東北官話', '膠遼官話', '蘭銀官話', '吳語－金衢片', '吳語－臺州片', '吳語－上麗片', '徽語', '贛語－撫廣片',
         '客家話－汀州片', '客家話－雩信片', '粤語－四邑片', '粤語－高陽片', '粤語－勾漏片', '粤語－邕潯片', '粤語－欽廉片',
         '平話和土話－桂南片', '閩語－閩北片', '閩語－閩中片', '閩語－莆仙片', '閩語－雷州片', '閩語－瓊文片', '閩語－邵將片']
SAME_CITY = {'Beijing': '北京', 'Jinan': '濟南', 'Xi_an': '西安', 'Taiyuan': '太原', 'Hankou': '武漢', 'Chengdu': '成都',
             'Yangzhou': '揚州', 'Suzhou': '蘇州', 'Wenzhou': '溫州', 'Shanghai': '上海', 'Changsha': '長沙', 'Shuangfeng': '雙峯',
             'Nanchang': '南昌', 'Meixian': '梅縣', 'Guangzhou': '廣州', 'Xiamen': '廈門', 'Chaozhou': '潮州', 'Fuzhou': '福州'}
published = lambda l: '《' in (info[l]['字表來源'] or '') and not str(info[l]['方言島'] or '').strip()
cands = [l for l, d in info.items() if any((d['地圖集二分區'] or '').startswith(a) for a in ATLAS) and published(l)]
need = cands + [v for v in SAME_CITY.values() if v in info]
D = mcp_load.load(need)
eread = collections.defaultdict(dict); nunmarked = {}
for v in need:
    k = 0
    for ch in base:
        rows = D[v].get(ch)
        if rows:
            p = parse.mcp_pick(rows)
            if p: eread[ch][v] = p
            if len({r for r, n in rows if not n}) > 1: k += 1
            if len({q[:2] for q in (parse.mcp(r) for r, _ in rows) if q}) > 1: AMB[ch].add(v)
    nunmarked[v] = k
cov = {v: sum(v in eread[c] for c in base) / len(base) for v in need}
EXTRA = []
for a in ATLAS:
    cs = [l for l in cands if (info[l]['地圖集二分區'] or '').startswith(a)]
    if not cs: log(f'  no published table for {a}'); continue
    best = max(cs, key=lambda l: (cov[l], l))
    if cov[best] < 0.85: log(f'  {a}: best {best} covers only {cov[best]:.0%}, left out'); continue
    if best not in EXTRA: EXTRA.append(best)
    log(f'  {a}: {best} ({info[best]["地圖集二分區"]}; {cov[best]:.1%} of base; {info[best]["字表來源"][:50]})')


def panel(name, vars_z, vars_e):
    read = {}
    for c in base:
        if all(v in zread[c] for v in vars_z) and all(v in eread[c] for v in vars_e):
            read[c] = {**{v: zread[c][v] for v in vars_z}, **{v: eread[c][v] for v in vars_e}, **tread[c], 'MC': mc[c]}
    pickle.dump({'read': read, 'varieties': vars_z + vars_e, 'targets': TARGETS, 'mc': mc, 'tread': dict(tread), 'base': base,
                 'unmarked': {v: nunmarked.get(v) for v in vars_e}, 'amb': {c: AMB[c] & set(vars_z + vars_e) for c in read},
                 'info': {v: {k: info[v][k] for k in ('語言', '地圖集二分區', '音典分區', '字表來源')} for v in vars_e}},
                open(os.path.join(W, f'readings_{name}.pkl'), 'wb'))
    log(f'panel {name}: {len(vars_z) + len(vars_e)} varieties, {len(read)} characters')


panel('zihui', ZH, [])
panel('wide', ZH, EXTRA)
city = [v for v in SAME_CITY.values() if v in info and cov.get(v, 0) >= 0.85]
panel('check', [z for z, v in SAME_CITY.items() if v in city], city)
log('same-city MCPDict tables used:', {z: v for z, v in SAME_CITY.items() if v in city}, 'coverage', {v: round(cov[v], 3) for v in city})
json.dump({'extra': EXTRA, 'same_city': {z: v for z, v in SAME_CITY.items() if v in city}, 'log': LOG},
          open(os.path.join(W, 'build_log.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
