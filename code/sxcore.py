"""Core methods for the Sino-Xenic predictability study (generic over any table of readings).

read[c][v] = (onset, rime, tone) for character c in variety/target v (strings; tone '' when unused).
Everything here is deterministic given the seed.
"""
import collections, math, random

PARTS = ('onset', 'rime', 'syllable', 'tone')
syl = lambda p: p[0] + '|' + p[1]
TGT = {'onset': lambda p: p[0], 'rime': lambda p: p[1], 'syllable': syl, 'tone': lambda p: p[2]}
# back-off keys, most specific first
KEYS = {'onset': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[0]],
        'rime': [lambda p: p, lambda p: (p[1], p[2]), lambda p: p[1]],
        'syllable': [lambda p: p, lambda p: (p[0], p[1])],
        'tone': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[2]]}
# Middle Chinese class label (initial, rhyme group+openness+division+rhyme, tone class): coarser back-off
KEYS_MC = {'onset': [lambda p: p, lambda p: (p[0], p[2]), lambda p: (p[0], p[1][2]), lambda p: p[0]],
           'rime': [lambda p: p, lambda p: (p[1], p[2]), lambda p: p[1], lambda p: (p[1][:3], p[2]), lambda p: p[1][:3],
                    lambda p: p[1][0] + p[1][2], lambda p: p[1][0]],
           'syllable': [lambda p: p, lambda p: (p[0], p[1])],
           'tone': [lambda p: p, lambda p: (p[0], p[2]), lambda p: p[2]]}
MIN, K = 3, 10
keyset = lambda src: KEYS_MC if src == 'MC' else KEYS


# ---------------- folds ----------------
def families(chars, classes):
    """classes[c] = set of phonetic-class ids. Union-find: characters sharing any class form one group."""
    parent = {}
    def f(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for c in chars:
        f(('c', c))
        for k in sorted(classes.get(c, ())): parent[f(('c', c))] = f(('k', k))
    root = {c: f(('c', c)) for c in chars}
    # canonical id = smallest member character, so folds do not depend on hash order (python -I randomises it)
    first = {}
    for c in sorted(chars): first.setdefault(root[c], c)
    return {c: first[root[c]] for c in chars}


def folds(chars, seed=1, group=None):
    """K folds. group[c] = group id: whole groups go to one fold (largest first, to the smallest fold)."""
    rnd = random.Random(seed)
    if group is None:
        order = sorted(chars); rnd.shuffle(order)
        return [order[i::K] for i in range(K)]
    G = collections.defaultdict(list)
    for c in sorted(chars): G[group[c]].append(c)
    keys = sorted(G, key=str); rnd.shuffle(keys)
    F = [[] for _ in range(K)]
    for k in sorted(keys, key=lambda k: -len(G[k])): min(F, key=len).extend(G[k])
    return F


# ---------------- lookup rules ----------------
def train(read, tr, src, tgt, what):
    ks = keyset(src)[what]
    tabs = [collections.defaultdict(collections.Counter) for _ in ks]; glob = collections.Counter()
    for c in tr:
        t = TGT[what](read[c][tgt]); glob[t] += 1
        p = read[c][src]
        for tab, kf in zip(tabs, ks): tab[kf(p)][t] += 1
    return tabs, glob.most_common(1)[0][0], ks


def predict(model, p, what):
    tabs, g, ks = model
    for tab, kf in zip(tabs, ks):
        cnt = tab.get(kf(p))
        if cnt:
            n = sum(cnt.values())
            if n >= MIN:
                v, k = cnt.most_common(1)[0]; return v, k / n
    return (None, 0.0) if what == 'syllable' else (g, 0.0)


def guess1(models, p):
    g = {w: predict(models[w], p, w) for w in PARTS}
    if g['syllable'][0] is None:
        g['syllable'] = (g['onset'][0] + '|' + g['rime'][0], g['onset'][1] * g['rime'][1])
    return g


def lookup_eval(read, chars, sources, targets, F, pairs=(), parts=PARTS):
    """Returns right[(src, tgt)] = {char: {part: bool}}; src may be 'base' or a tuple (a, b) for a pair.
    Pair rule: the target value most often seen with the joint source values (3+ training characters),
    else the more confident one-source guess; whole syllable backs off to pair onset + pair rime."""
    right = collections.defaultdict(dict)
    for fi, te in enumerate(F):
        tr = [c for j, f in enumerate(F) if j != fi for c in f]
        for tgt in targets:
            srcs = [s for s in sources if s != tgt]
            M = {s: {w: train(read, tr, s, tgt, w) for w in PARTS} for s in srcs}
            base = {w: M[srcs[0]][w][1] for w in PARTS}
            G = {}
            for c in te:
                truth = {w: TGT[w](read[c][tgt]) for w in PARTS}
                right[('base', tgt)][c] = {w: base[w] == truth[w] for w in PARTS}
                G[c] = {s: guess1(M[s], read[c][s]) for s in srcs}
                for s in srcs: right[(s, tgt)][c] = {w: G[c][s][w][0] == truth[w] for w in PARTS}
            for a, b in pairs:
                if tgt in (a, b): continue
                J = {w: collections.defaultdict(collections.Counter) for w in ('onset', 'rime', 'syllable')}
                for c in tr:
                    pa, pb, pt = read[c][a], read[c][b], read[c][tgt]
                    J['onset'][(pa[0], pb[0])][pt[0]] += 1
                    J['rime'][(pa[1], pb[1])][pt[1]] += 1
                    J['syllable'][(pa[0], pa[1], pb[0], pb[1])][syl(pt)] += 1
                for c in te:
                    pa, pb, pt = read[c][a], read[c][b], read[c][tgt]; out = {}
                    keys = {'onset': (pa[0], pb[0]), 'rime': (pa[1], pb[1]), 'syllable': (pa[0], pa[1], pb[0], pb[1])}
                    for w in ('onset', 'rime', 'syllable'):
                        cnt = J[w].get(keys[w])
                        if cnt and sum(cnt.values()) >= MIN: out[w] = cnt.most_common(1)[0][0]
                        elif w == 'syllable': out[w] = out['onset'] + '|' + out['rime']
                        else:
                            ga, gb = G[c][a][w], G[c][b][w]; out[w] = (ga if ga[1] >= gb[1] else gb)[0]
                    right[((a, b), tgt)][c] = {w: out[w] == TGT[w](pt) for w in out}
    return right


def acc(right, src, tgt, chars, w='syllable'):
    r = right[(src, tgt)]
    return sum(r[c][w] for c in chars) / len(chars)


def sign_test(right, a, b, tgt, chars, w='syllable'):
    x = sum(right[(a, tgt)][c][w] and not right[(b, tgt)][c][w] for c in chars)
    y = sum(right[(b, tgt)][c][w] and not right[(a, tgt)][c][w] for c in chars)
    n = x + y
    if not n: return x, y, 1.0
    # normal approximation for large n, exact otherwise
    if n > 1000:
        z = (abs(x - y) - 1) / math.sqrt(n); p = math.erfc(z / math.sqrt(2))
    else:
        p = min(1.0, 2 * sum(math.comb(n, i) for i in range(min(x, y) + 1)) / 2 ** n)
    return x, y, p


def group_bootstrap(right, a, b, tgt, chars, group, B=2000, seed=7, w='syllable'):
    """95% interval for acc(a) - acc(b), resampling phonetic families (groups) with replacement."""
    G = collections.defaultdict(list)
    for c in chars: G[group[c]].append(c)
    keys = list(G); rnd = random.Random(seed); d = []
    stats = {k: (sum(right[(a, tgt)][c][w] for c in G[k]) - sum(right[(b, tgt)][c][w] for c in G[k]), len(G[k])) for k in keys}
    for _ in range(B):
        s = n = 0
        for k in rnd.choices(keys, k=len(keys)):
            s += stats[k][0]; n += stats[k][1]
        d.append(s / n)
    d.sort()
    return d[int(0.025 * B)], d[int(0.975 * B)]


# ---------------- second model ----------------
def _f1(p, x='', mc=False):
    d = {x + 'o': p[0], x + 'r': p[1], x + 't': p[2], x + 'or': p[0] + '|' + p[1], x + 'ort': '|'.join(p)}
    if mc:  # Middle Chinese label components: 攝 呼 等 韻 and useful combinations
        r = p[1]
        d.update({x + 'she': r[0], x + 'hu': r[1], x + 'deng': r[2], x + 'shedeng': r[0] + r[2], x + 'shehudeng': r[:3],
                  x + 'o_deng': p[0] + r[2], x + 'o_hu': p[0] + r[1], x + 'o_she': p[0] + r[0], x + 'she_t': r[0] + p[2]})
    return d


def _lr_one(read, src, targets, F, C):
    import warnings
    from sklearn.feature_extraction import DictVectorizer
    from sklearn.linear_model import LogisticRegression
    warnings.filterwarnings('ignore')
    def feat(c):
        if isinstance(src, str): return _f1(read[c][src], mc=src == 'MC')
        d = {}
        for s in src: d.update(_f1(read[c][s], s + ':', mc=s == 'MC'))
        return d
    right = collections.defaultdict(dict)
    for fi, te in enumerate(F):
        tr = [c for j, f in enumerate(F) if j != fi for c in f]
        if True:
            dv = DictVectorizer(); Xtr = dv.fit_transform([feat(c) for c in tr]); Xte = dv.transform([feat(c) for c in te])
            for tgt in targets:
                if tgt == src or (isinstance(src, tuple) and tgt in src): continue
                g = {}
                for w in ('onset', 'rime'):
                    y = [TGT[w](read[c][tgt]) for c in tr]
                    if len(set(y)) == 1: g[w] = [y[0]] * len(te); continue
                    g[w] = LogisticRegression(C=C, max_iter=300).fit(Xtr, y).predict(Xte)
                for i, c in enumerate(te):
                    t = read[c][tgt]
                    right[(src, tgt)][c] = {'onset': g['onset'][i] == t[0], 'rime': g['rime'][i] == t[1],
                                            'syllable': g['onset'][i] == t[0] and g['rime'][i] == t[1]}
    return dict(right)


def lr_eval(read, chars, sources, targets, F, C=10.0, n_jobs=4):
    """Logistic regression (onset and rime classifiers) from one or two sources (str or tuple), one process per source."""
    from joblib import Parallel, delayed
    parts = Parallel(n_jobs=n_jobs)(delayed(_lr_one)(read, s, targets, F, C) for s in sources)
    right = collections.defaultdict(dict)
    for p in parts: right.update(p)
    return right


# ---------------- chance-corrected information ----------------
def _H(cnt, n):
    return -sum(v / n * math.log2(v / n) for v in cnt.values())


def mi(xs, ys):
    n = len(xs)
    return _H(collections.Counter(xs), n) + _H(collections.Counter(ys), n) - _H(collections.Counter(zip(xs, ys)), n)


def adjusted_share(xs, ys, shuffles=200, seed=3):
    """(I - E) / (H(Y) - E): mutual information above its permutation mean, as a share of the target
    uncertainty left above that mean (Theil's uncertainty coefficient with permutation chance correction,
    cf. adjusted mutual information, Vinh et al. 2010). 0 = chance, 1 = source fixes target."""
    I = mi(xs, ys); H = _H(collections.Counter(ys), len(ys)); rnd = random.Random(seed); xs2 = list(xs); E = 0.0
    for _ in range(shuffles):
        rnd.shuffle(xs2); E += mi(xs2, ys)
    E /= shuffles
    return (I - E) / (H - E) if H > E else float('nan'), I, E, H
