"""Main analysis for one panel.  Run after build_data.py:
    python -I -X utf8 code/analysis.py zihui     (main panel, 18 Zihui dialects)
    python -I -X utf8 code/analysis.py wide      (39 varieties)
    python -I -X utf8 code/analysis.py check     (same cities from two sources; lookup only)
Writes work/results_<panel>.json."""
import os, sys, json, pickle, collections, statistics, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sxcore as S
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'work'); T0 = time.time()
PANEL = sys.argv[1] if len(sys.argv) > 1 else 'zihui'
log = lambda *a: print(f'[{PANEL} {time.time() - T0:5.0f}s]', *a, flush=True)

D = pickle.load(open(os.path.join(W, f'readings_{PANEL}.pkl'), 'rb'))
read, VARS = D['read'], D['varieties']
T4 = ['Korean', 'Go-on', 'Kan-on', 'Vietnamese']; TALL = D['targets']
chars = sorted(read); SRC = VARS + ['MC']

classes = collections.defaultdict(set)
for ln in open(os.path.join(ROOT, 'data/unihan/Unihan_DictionaryLikeData.txt'), encoding='utf8'):
    if '\tkPhonetic\t' in ln:
        cp, _, v = ln.rstrip('\n').split('\t')
        classes[chr(int(cp[2:], 16))] = {''.join(ch for ch in x if ch.isdigit()) for x in v.split()}
fam = S.families(chars, classes)
FF = S.folds(chars, 1, fam); FR = S.folds(chars, 1)
sizes = collections.Counter(fam.values())
R = {'panel': PANEL, 'n_chars': len(chars), 'varieties': VARS, 'n_groups': len(sizes), 'largest_group': max(sizes.values()),
     'n_in_family': sum(c in classes for c in chars)}
log(f"{len(chars)} characters, {len(VARS)} varieties, {len(sizes)} family groups (largest {max(sizes.values())})")
acc = lambda right, s, t, w='syllable', cs=None: S.acc(right, s, t, cs or chars, w)

# ---------- 1. single sources, lookup ----------
LF = S.lookup_eval(read, chars, SRC + TALL, TALL, FF)
R['single'] = {t: {s: {w: acc(LF, s, t, w) for w in S.PARTS} for s in SRC + ['base'] + [x for x in T4 if x != t]} for t in TALL}
log('lookup singles done')
if PANEL == 'check':
    json.dump(R, open(os.path.join(W, f'results_{PANEL}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1, default=float)
    sys.exit()
LRn = S.lookup_eval(read, chars, SRC, T4, FR)
R['single_random'] = {t: {s: acc(LRn, s, t) for s in SRC} for t in T4}

# ---------- 2. information, chance-corrected ----------
R['info'] = {t: {s: S.adjusted_share([S.syl(read[c][s]) for c in chars], [S.syl(read[c][t]) for c in chars])[0] for s in SRC} for t in TALL}
log('information done')

# ---------- 3. logistic regression: singles, every variety + MC ----------
pairs_mc = [(v, 'MC') for v in VARS]
LR = S.lr_eval(read, chars, SRC + pairs_mc, T4, FF)
R['lr'] = {t: {s: acc(LR, s, t) for s in SRC} for t in T4}
R['lr_parts'] = {t: {s: {w: acc(LR, s, t, w) for w in ('onset', 'rime')} for s in SRC} for t in T4}
R['lr_vmc'] = {t: {v: acc(LR, (v, 'MC'), t) for v in VARS} for t in T4}
log('logistic singles and variety+MC done')

# ---------- 4. agreement of measures ----------
from scipy.stats import spearmanr
R['agree'] = {}
for t in T4:
    a = [R['single'][t][v]['syllable'] for v in VARS]; b = [R['lr'][t][v] for v in VARS]; c = [R['info'][t][v] for v in VARS]
    R['agree'][t] = {'lookup~lr': list(spearmanr(a, b)), 'lookup~info': list(spearmanr(a, c)), 'lr~info': list(spearmanr(b, c))}

# ---------- 5. best vs Beijing, top two ----------
R['vs_beijing'] = {}; R['top2'] = {}
for t in TALL:
    o = sorted(VARS, key=lambda v: -R['single'][t][v]['syllable'])
    lo, hi = S.group_bootstrap(LF, o[0], 'Beijing', t, chars, fam); x, y, p = S.sign_test(LF, o[0], 'Beijing', t, chars)
    R['vs_beijing'][t] = {'best': o[0], 'diff': R['single'][t][o[0]]['syllable'] - R['single'][t]['Beijing']['syllable'], 'ci': [lo, hi], 'only_best': x, 'only_bj': y, 'p': p}
    lo, hi = S.group_bootstrap(LF, o[0], o[1], t, chars, fam); x, y, p = S.sign_test(LF, o[0], o[1], t, chars)
    R['top2'][t] = {'first': o[0], 'second': o[1], 'ci': [lo, hi], 'p': p, 'only_first': x, 'only_second': y}
log('bootstrap done')

# ---------- 6. pairs of varieties ----------
pairs = [(a, b) for i, a in enumerate(VARS) for b in VARS[i + 1:]]
LP = S.lookup_eval(read, chars, SRC, T4, FF, pairs=pairs)
R['pairs'] = {t: {f'{a}+{b}': acc(LP, (a, b), t) for a, b in pairs} for t in T4}
top_pairs = sorted({p for t in T4 for p in sorted(pairs, key=lambda p: -acc(LP, p, t))[:5]})
LRP = S.lr_eval(read, chars, top_pairs, T4, FF)
R['pairs_lr'] = {t: {f'{a}+{b}': acc(LRP, (a, b), t) for a, b in top_pairs} for t in T4}
log('pairs done')

# ---------- 7. Middle Chinese: retention, gain beyond the class labels, Go-on vs Kan-on ----------
R['retention'] = {}
for v in VARS:
    xs = [S.syl(read[c][v]) for c in chars]
    on = S.adjusted_share(xs, [read[c]['MC'][0] for c in chars])[0]
    ri = S.adjusted_share(xs, [read[c]['MC'][1] for c in chars])[0]
    R['retention'][v] = {'initial': on, 'rhyme': ri, 'mean': (on + ri) / 2}
R['mc_fit'] = {}
for t in T4:
    x = [R['retention'][v]['mean'] for v in VARS]; y = [R['single'][t][v]['syllable'] for v in VARS]
    mx, my = statistics.mean(x), statistics.mean(y)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x); a0 = my - b * mx
    R['mc_fit'][t] = {'r': statistics.correlation(x, y), 'slope': b, 'resid': {v: y[i] - (a0 + b * x[i]) for i, v in enumerate(VARS)},
                      'gain_over_mc': {v: R['lr_vmc'][t][v] - R['lr'][t]['MC'] for v in VARS}}
    lo_hi = {}
    for v in VARS:
        lo_hi[v] = S.group_bootstrap(LR, (v, 'MC'), 'MC', t, chars, fam, B=1000)
    R['mc_fit'][t]['gain_ci'] = lo_hi
R['go_minus_kan'] = {v: R['mc_fit']['Go-on']['gain_over_mc'][v] - R['mc_fit']['Kan-on']['gain_over_mc'][v] for v in VARS}
# per-character test of the Go-on vs Kan-on contrast for each variety: characters where adding the variety
# fixes Go-on but not Kan-on, against the reverse
R['go_kan_test'] = {}
for v in VARS:
    a = b = 0
    for c in chars:
        g = LR[((v, 'MC'), 'Go-on')][c]['syllable'] - LR[('MC', 'Go-on')][c]['syllable']
        k = LR[((v, 'MC'), 'Kan-on')][c]['syllable'] - LR[('MC', 'Kan-on')][c]['syllable']
        a += g > k; b += k > g
    n = a + b; import math
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(min(a, b) + 1)) / 2 ** n) if n and n <= 1000 else (math.erfc((abs(a - b) - 1) / math.sqrt(n) / math.sqrt(2)) if n else 1)
    R['go_kan_test'][v] = {'go_more': a, 'kan_more': b, 'p': p}
log('MC decomposition done')

# ---------- 8. codas ----------
def coda_class(c):
    m = read[c]['MC']
    if m[2] == '入': return 'entering'
    if m[1][0] in '咸深': return 'nasal_m'
    return 'other'
R['by_coda'] = {}
for t in T4:
    R['by_coda'][t] = {}
    for k in ('entering', 'nasal_m', 'other'):
        cs = [c for c in chars if coda_class(c) == k]
        R['by_coda'][t][k] = {'n': len(cs), **{v: S.acc(LF, v, t, cs) for v in SRC}}

# ---------- 9. ambiguity: accuracy on characters with one listed reading in that variety ----------
amb = D['amb']
R['ambiguity'] = {}
for v in VARS:
    cs = [c for c in chars if v not in amb.get(c, ())]
    R['ambiguity'][v] = {'share_ambiguous': 1 - len(cs) / len(chars), **{t: S.acc(LF, v, t, cs) for t in T4}}

json.dump(R, open(os.path.join(W, f'results_{PANEL}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1, default=float)
log('saved')
