"""Wide sweep: every MCPDict variety (modern Chinese dialect tables only) that covers at least 90% of the
characters with all four Sino-Xenic readings and a Zihui Middle Chinese label. For each variety, whole-syllable
lookup accuracy for each target (phonetic families held out), and the accuracy of the Middle Chinese class
labels on the same characters, so varieties with different character sets can be compared by their margin over MC.
Run: python -I -X utf8 code/sweep.py   (about 10-20 minutes) -> work/sweep.json"""
import os, sys, json, pickle, collections, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sxcore as S, mcp_load, parse
pick = parse.mcp_pick
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'work'); T0 = time.time()

D = pickle.load(open(os.path.join(W, 'readings_zihui.pkl'), 'rb'))
TG = D['targets']; tread = D['tread']; mc = D['mc']
TG = TG[:4]
base = D['base']
classes = collections.defaultdict(set)
for ln in open(os.path.join(ROOT, 'data/unihan/Unihan_DictionaryLikeData.txt'), encoding='utf8'):
    if '\tkPhonetic\t' in ln:
        cp, _, v = ln.rstrip('\n').split('\t')
        classes[chr(int(cp[2:], 16))] = {''.join(ch for ch in x if ch.isdigit()) for x in v.split()}
info = mcp_load.info()
SKIP = ('戲劇', '歷史音', '域外方音', '民語漢字音', '現代標準漢語', '白語', '蔡家話', '')
cands = [l for l, d in info.items() if (d['音典分區'] or '').split('－')[0] not in SKIP]
print(len(base), 'base characters;', len(cands), 'candidate tables', flush=True)
DATA = mcp_load.load(cands)
out = {}
for i, v in enumerate(cands):
    rd = {}
    for c in base:
        rows = DATA[v].get(c)
        if rows:
            p = pick(rows)
            if p: rd[c] = p
    if len(rd) < 0.9 * len(base): continue
    cs = sorted(rd)
    read = {c: {'V': rd[c], 'MC': mc[c], **tread[c]} for c in cs}
    fam = S.families(cs, classes); F = S.folds(cs, 1, fam)
    right = S.lookup_eval(read, cs, ['V', 'MC'], TG, F, parts=('syllable',))
    out[v] = {'n': len(cs), 'group': info[v]['音典分區'], 'source': (info[v]['字表來源'] or '')[:80],
              **{t: S.acc(right, 'V', t, cs) for t in TG}, **{'MC_' + t: S.acc(right, 'MC', t, cs) for t in TG}}
    if len(out) % 50 == 0: print(f'{len(out)} varieties, {time.time() - T0:.0f}s', flush=True)
json.dump(out, open(os.path.join(W, 'sweep.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('done', len(out), f'{time.time() - T0:.0f}s')
