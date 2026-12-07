"""Fold sensitivity: lookup whole-syllable accuracy under 5 different phonetic-family fold assignments (seeds 1-5).
Run: python -I -X utf8 code/seeds.py zihui|wide -> work/seeds_<panel>.json"""
import os, sys, json, pickle, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sxcore as S
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = os.path.join(ROOT, 'work')
PANEL = sys.argv[1] if len(sys.argv) > 1 else 'zihui'
D = pickle.load(open(os.path.join(W, f'readings_{PANEL}.pkl'), 'rb')); read, VARS = D['read'], D['varieties']
T4 = ['Korean', 'Go-on', 'Kan-on', 'Vietnamese']; chars = sorted(read)
classes = collections.defaultdict(set)
for ln in open(os.path.join(ROOT, 'data/unihan/Unihan_DictionaryLikeData.txt'), encoding='utf8'):
    if '\tkPhonetic\t' in ln:
        cp, _, v = ln.rstrip('\n').split('\t')
        classes[chr(int(cp[2:], 16))] = {''.join(ch for ch in x if ch.isdigit()) for x in v.split()}
fam = S.families(chars, classes)
out = {t: {v: [] for v in VARS + ['MC']} for t in T4}
for seed in range(1, 6):
    F = S.folds(chars, seed, fam)
    LF = S.lookup_eval(read, chars, VARS + ['MC'] + T4, T4, F, parts=('onset', 'rime', 'syllable', 'tone'))
    for t in T4:
        for v in VARS + ['MC']: out[t][v].append(S.acc(LF, v, t, chars))
    print('seed', seed, flush=True)
res = {t: {v: {'mean': statistics.mean(x), 'min': min(x), 'max': max(x)} for v, x in out[t].items()} for t in T4}
# how often each variety is first
res['first_count'] = {t: dict(collections.Counter(max(VARS, key=lambda v: out[t][v][i]) for i in range(5))) for t in T4}
sizes = collections.Counter(fam.values())
res['families'] = {'groups': len(sizes), 'singletons': sum(1 for n in sizes.values() if n == 1), 'no_kphonetic': sum(c not in classes for c in chars)}
json.dump(res, open(os.path.join(W, f'seeds_{PANEL}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(json.dumps(res['first_count'], ensure_ascii=False), res['families'])
