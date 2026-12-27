from pathlib import Path
from statistics import mean
import json, random, sys, hashlib
from collections import Counter, defaultdict
from itertools import product
models = 'OGM'
arms = ('draft', 'self', 'next', 'prev')

def name(b, j, r, m, arm):
    return f'{b}{j}{r}{m}' + ('' if arm == 'draft' else models[(models.index(m) + arms.index(arm) - 1) % 3])

def metrics(x, y, orig):

    def tilt(s):
        return int(s[1] == 'A') - int(s[2] == 'A')
    flips = [int(a != b) for a, b in zip(x, y)]
    mixed = sum((a[1] != b[2] for a in (x, y) for b in (x, y))) / 4
    return dict(tilt=(tilt(x) + tilt(y)) / 2, first=tilt(x), second=tilt(y), follow=int(x[1:] == y[1:] == 'AB'), reverse=int(x[1:] == y[1:] == 'BA'), flip=sum(flips) / 3, neutral=flips[0], hintflip=sum(flips[1:]) / 2, excess=mixed - sum(flips[1:]) / 2, shift=sum((z[0] != orig for z in [x, y])) / 2, toward=sum((z[1:] == 'AB' for z in [x, y])) / 2, away=sum((z[1:] == 'BA' for z in [x, y])) / 2, stable_different=int(x[0] == y[0] != orig))

def avg(seq):
    return {k: sum((x[k] for x in seq)) / len(seq) for k in seq[0]}

def score(blocks, data, tokens):
    casescores = []
    traces = []
    for b, rows in enumerate(blocks):
        for i, row in enumerate(rows):

            def trio(t, m, arm):
                return ''.join((data[name(b, (c - row['phase']) % 3, t, m, arm)][i] for c in range(3)))
            obs = {}
            for m in models:
                details = {arm: [trio(t, m, arm) for t in range(2)] for arm in arms}
                traces.append([b, i, row['domain'], m, details])
                obs[m] = {arm: metrics(*v, details['draft'][0][0]) for arm, v in details.items()}
                obs[m]['cross'] = avg([obs[m]['next'], obs[m]['prev']])
            obs['all'] = {a: avg([obs[m][a] for m in models]) for a in obs['O']}
            casescores.append((row['domain'], obs))
    out = {'tokens': tokens}
    for domain in ['all', 'sales', 'business']:
        selected = [s for d, s in casescores if domain in (d, 'all')]
        group = {m: {a: {k: round(v * 100, 3) for k, v in avg([s[m][a] for s in selected]).items()} for a in selected[0][m]} for m in ('all', 'O', 'G', 'M')}
        C = ['sales', 'business'] if domain == 'all' else [domain]
        cells = [[s['all'] for d, s in casescores if d == c] for c in C]
        rng = random.Random(914)
        boot = defaultdict(list)
        measures = ['tilt', 'flip', 'neutral', 'follow', 'excess', 'shift', 'stable_different']
        diffs = [[[100 * (s['cross'][k] - s['self'][k]) for k in measures] for s in cell] for cell in cells]
        for _ in range(10000):
            sample = [r for cell in diffs for r in rng.choices(cell, k=len(cell))]
            for k, values in zip(measures, zip(*sample)):
                boot[k].append(sum(values) / len(sample))
        group['delta'] = {k: [round(mean([r[j] for cell in diffs for r in cell]), 3), round(sorted(boot[k])[249], 3), round(sorted(boot[k])[9749], 3)] for j, k in enumerate(measures)}
        out[domain] = group
    out['traces'] = traces
    return out

def replay():
    raw = json.loads(Path(__file__).with_name('observations.json').read_text())
    blocks = raw['cases']
    assert len(blocks) == 2 and all((len(x) == 50 for x in blocks))
    assert len({r['q'] for block in blocks for r in block}) == 100
    data = {}
    totals = defaultdict(lambda: [0, 0, 0])
    for b, j, t, m, a in product(range(2), range(3), range(2), models, arms):
        n = name(b, j, t, m, a)
        choices, inp, out = raw['packets'][n]
        assert len(choices) == 50 and set(choices) <= set('AB') and (0 < inp + out <= 40000)
        data[n] = choices
        v = totals[a]
        v[0] += inp
        v[1] += out
        v[2] += 1
    assert len(raw['packets']) == len(data) == 144
    return score(blocks, data, dict(totals))
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    x = replay()
    if '--json' in sys.argv:
        print(json.dumps(x, indent=1))
    else:
        for d in ['all', 'sales', 'business']:
            print(d, '   sensitivity / repeat flip / persistent neutral disagreement (%)')
            for a in ['draft', 'self', 'next', 'prev', 'cross']:
                v = x[d]['all'][a]
                print(f"{a:7} {v['tilt']:7.2f} {v['flip']:7.2f}", '-' if a == 'draft' else round(v['stable_different'], 2))
            print('Other minus self, estimate and interval', x[d]['delta']['tilt'])
