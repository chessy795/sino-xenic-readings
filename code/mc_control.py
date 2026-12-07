"""Calibration for 'gain over the Middle Chinese label': refit logistic regression on (shuffled variety + MC label),
where each variety's readings are permuted across characters. The shuffled variety carries no information, so its
'gain' measures the cost of the extra features alone. Calibrated gain = real gain - shuffled gain.
Run after analysis.py: python -I -X utf8 code/mc_control.py zihui|wide -> work/control_<panel>.json"""
import os, sys, json, pickle, collections, random, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sxcore as S
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'work'); T0 = time.time()
PANEL = sys.argv[1] if len(sys.argv) > 1 else 'zihui'
D = pickle.load(open(os.path.join(W, f'readings_{PANEL}.pkl'), 'rb'))
R = json.load(open(os.path.join(W, f'results_{PANEL}.json'), encoding='utf8'))
read, VARS = D['read'], D['varieties']; T4 = ['Korean', 'Go-on', 'Kan-on', 'Vietnamese']
chars = sorted(read)
classes = collections.defaultdict(set)
for ln in open(os.path.join(ROOT, 'data/unihan/Unihan_DictionaryLikeData.txt'), encoding='utf8'):
    if '\tkPhonetic\t' in ln:
        cp, _, v = ln.rstrip('\n').split('\t')
        classes[chr(int(cp[2:], 16))] = {''.join(ch for ch in x if ch.isdigit()) for x in v.split()}
fam = S.families(chars, classes); FF = S.folds(chars, 1, fam)
rnd = random.Random(11)
for v in VARS:  # add a shuffled copy of each variety
    vals = [read[c][v] for c in chars]; rnd.shuffle(vals)
    for c, x in zip(chars, vals): read[c]['shuf_' + v] = x
LR = S.lr_eval(read, chars, [('shuf_' + v, 'MC') for v in VARS] + ['MC'], T4, FF)
out = {}
for t in T4:
    mc = S.acc(LR, 'MC', t, chars)
    out[t] = {'mc_lr_rerun': mc, 'mc_lr_main': R['lr'][t]['MC']}
    for v in VARS:
        sh = S.acc(LR, ('shuf_' + v, 'MC'), t, chars) - mc
        # calibrated = acc(variety + MC) - acc(shuffled variety + MC): both absolute, so the MC-alone fit cancels
        out[t][v] = {'real': R['mc_fit'][t]['gain_over_mc'][v], 'shuffled': sh, 'calibrated': R['lr_vmc'][t][v] - (sh + mc)}
# Go-on vs Kan-on on calibrated gains
out['go_minus_kan'] = {v: out['Go-on'][v]['calibrated'] - out['Kan-on'][v]['calibrated'] for v in VARS}
json.dump(out, open(os.path.join(W, f'control_{PANEL}.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'[{PANEL} {time.time() - T0:.0f}s] control saved')
