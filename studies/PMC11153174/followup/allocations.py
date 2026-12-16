"""Integer projections of the three item margins, then the exact conditional OR set."""
import csv
from fractions import Fraction
from itertools import product

N = 621
YES = (389, 262, 216)
S = sum(YES)
PATS = tuple(product((0, 1), repeat=3))
COLS = tuple('n' + ''.join(map(str, p)) for p in PATS)
# Order is adequate / inadequate. The row names always denote the printed labels.
DISPLAY = {'High': (103, 258), 'Low': (36, 224)}
EVENTS, OTHERS = map(sum, zip(*DISPLAY.values()))


def save(path, header, rows):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


def check(x):
    assert len(x) == 8 and min(x) >= 0 and sum(x) == N
    assert tuple(sum(n * p[i] for n, p in zip(x, PATS)) for i in range(3)) == YES


def at_least(x, k):
    return sum(n for n, p in zip(x, PATS) if sum(p) >= k)


def pattern_counts(h, t):
    """One table if possible, None if impossible. h is >=2 and t is all three."""
    # d[i] counts exactly-two patterns omitting item i.
    d = [max(0, h - m) for m in YES]
    remaining = h - t - sum(d)
    none = N + h + t - S
    if min(t, remaining, none) < 0:
        return None
    d[0] += remaining
    a, b, c = (m - h + q for m, q in zip(YES, d))
    x = (none, c, b, d[0], a, d[1], d[2], t)
    check(x)
    assert (at_least(x, 2), at_least(x, 3)) == (h, t)
    return x


def projection():
    by_rule = {k: {} for k in (1, 2, 3)}
    by_display = {sum(row): {} for row in DISPLAY.values()}
    for h in range(N + 1):
        for t in range(min(h, min(YES)) + 1):
            x = pattern_counts(h, t)
            if x is None:
                continue
            for k, examples in by_rule.items():
                examples.setdefault(at_least(x, k), x)
            if h in by_display:
                by_display[h][t] = x
    rows = []
    for k, examples in by_rule.items():
        lo, hi = min(examples), max(examples)
        assert set(examples) == set(range(lo, hi + 1))
        assert all((h in examples) == (k == 2) for h in by_display)
        print('at least', k, 'range:', lo, hi)
        rows.extend((k, n, *x) for n, x in sorted(examples.items()))
    save('thresholds.csv', ('threshold', 'n_high', *COLS), rows)
    save('conditional_counts.csv', ('at_least_two', 'all_three', *COLS),
         ((h, t, *x) for h, xt in by_display.items() for t, x in xt.items()))
    return by_display


def split(x, row, a, b):
    """Construct adequate and inadequate vectors with a and b in pattern 111."""
    target = {key: val[0] for key, val in DISPLAY.items()}
    target[row] -= a
    cases = [0] * 8
    cases[7] = a
    for j, pat in enumerate(PATS[:7]):
        label = row if sum(pat) >= 2 else ('High' if row == 'Low' else 'Low')
        cases[j] = min(target[label], x[j])
        target[label] -= cases[j]
    controls = [n - r for n, r in zip(x, cases)]
    assert cases[7] == a and controls[7] == b
    assert all(r == 0 for r in target.values())
    for j, counts in enumerate((cases, controls)):
        assert min(counts) >= 0 and sum(counts) == (EVENTS, OTHERS)[j]
        assert at_least(counts, 2) == DISPLAY[row][j]
    return cases, controls


def contrasts(by_display):
    all_pairs = []
    witnesses = []
    for row, (u, v) in DISPLAY.items():
        h = u + v
        xt = by_display[h]
        assert set(xt) == set(range(max(xt) + 1))
        finite = {}
        special = {'zero': [], 'infinite': [], 'undefined': []}
        for a, b in product(range(u + 1), range(v + 1)):
            if a + b not in xt:
                continue
            split(xt[a + b], row, a, b)
            num, den = a * (OTHERS - b), b * (EVENTS - a)
            if num and den:
                odds = Fraction(num, den)
                finite[a, b] = odds
                value = str(odds)
            else:
                value = 'zero' if den else ('infinite' if num else 'undefined')
                special[value].append((a, b))
            all_pairs.append((h, a, b, value))
        lo = min(finite, key=finite.get)
        hi = max(finite, key=finite.get)
        endpoints = {'positive_min': lo, 'positive_max': hi}
        endpoints.update({k: pairs[-1] for k, pairs in special.items()})
        for kind, (a, b) in endpoints.items():
            cases, controls = split(xt[a + b], row, a, b)
            for outcome, counts in (('adequate', cases), ('inadequate', controls)):
                witnesses.append((h, kind, outcome, *counts))
        print(row, 'H', h, 'T', min(xt), max(xt), 'positive pairs', len(finite),
              'distinct positive ORs', len(set(finite.values())))
        print('positive endpoints', [(p, str(finite[p]), float(finite[p])) for p in (lo, hi)])
        print('boundary counts', {k: len(v) for k, v in special.items()})
    save('pairs.csv', ('at_least_two', 'all_three_adequate', 'all_three_inadequate',
                       'exact_or'), all_pairs)
    save('endpoints.csv', ('at_least_two', 'example', 'outcome', *COLS), witnesses)


if __name__ == '__main__':
    contrasts(projection())
