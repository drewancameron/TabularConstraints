"""Find all six-cell tables for the two crude stroke-duration contrasts.

Run from any directory. Uses only the Python standard library.
"""
from collections import Counter
import csv
from decimal import Decimal as Dec, getcontext
from itertools import groupby
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
getcontext().prec = 50
# sqrt(2) * erfinv(0.95), well beyond the precision used below.
Z = Dec('1.95996398454005423552459443052055152795555007786954839847695')
YES, NO = 169, 394 - 169
with (HERE / 'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
LEVELS = [r['level'] for r in rows]
assert LEVELS == ['lt6', 'mo6_12', 'gt12']
assert [r['reference'] for r in rows] == ['0', '0', '1']
TOTALS = tuple(int(r['table3_total']) for r in rows)
LITERAL = tuple(int(r[k]) for k in ['table4_yes', 'table4_no'] for r in rows)
CELLS = [f'{outcome}_{level}' for outcome in ('yes', 'no') for level in LEVELS]
SUMS = [f'total_{level}' for level in LEVELS]
COMPONENTS = [f'{part}_{level}' for level in LEVELS[:2] for part in ('or', 'lower', 'upper')]
TARGET = tuple(Dec(r[k]) for r in rows[:2] for k in ('or', 'lower', 'upper'))
H = Dec('.0005')
TOL = {'printed': [H] * 6,
       'wider': [max(H, min(Dec('.02'), Dec('.05') * x)) for x in TARGET]}
ODDS, LIMITS = (0, 3), (1, 2, 4, 5)
SCALE = 100000  # all comparison bounds are exact multiples of 1/100000


def save(name, fields, records):
    with (HERE / name).open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(fields)
        writer.writerows(records)


def bounds(band):
    limits = []
    for i in ODDS:
        for sign in (-1, 1):
            scaled = (TARGET[i] + sign * TOL[band][i]) * SCALE
            assert scaled == int(scaled)
            limits.append(int(scaled))
    return limits


def candidates():
    """Exact intersection of both wider OR constraints for all positive tables."""
    lo1, hi1, lo2, hi2 = bounds('wider')
    assert lo1 < lo2 and hi1 < hi2
    for c in range(1, YES - 1):
        v = YES - c  # A+B
        for f in range(1, NO - 1):
            w = NO - f  # D+E
            sf = SCALE * f
            # F*V/(C*W) is the mean OR weighted by D,E.
            if not lo1 * c * w <= sf * v <= hi2 * c * w:
                continue
            for d in range(1, w):
                e = w - d
                # ceil(x/y) = (x+y-1)//y for positive integers
                low = max(1, (lo1*c*d + sf-1)//sf, v - (hi2*c*e)//sf)
                high = min(v-1, (hi1*c*d)//sf, v - (lo2*c*e + sf-1)//sf)
                for a in range(low, high + 1):
                    yield (a, v-a, c, d, e, f)


def fit(cells):
    c, f = cells[2], cells[5]
    result = []
    for a, d in zip(cells[:2], cells[3:5]):
        odds = Dec(a*f) / (c*d)
        se = sum(Dec(1)/n for n in (a, d, c, f)).sqrt()
        factor = (Z * se).exp()
        result.extend((odds, odds/factor, odds*factor))
    return tuple(result)


def check_odds(cells, band):
    a, b, c, d, e, f = cells
    lo1, hi1, lo2, hi2 = bounds(band)
    left = (lo1*c*d, lo2*c*e)
    right = (hi1*c*d, hi2*c*e)
    values = (SCALE*a*f, SCALE*b*f)
    ok = all(lo <= x <= hi for lo, x, hi in zip(left, values, right))
    tie = any(x in (lo, hi) for lo, x, hi in zip(left, values, right))
    return ok, tie


def results(cells):
    actual = fit(cells)
    diff = [x-y for x, y in zip(actual, TARGET)]
    return [*cells, *[format(x, '.16f') for x in (*actual, *diff)]]


def totals(cells):
    return tuple(x+y for x, y in zip(cells[:3], cells[3:]))


def edits(cells):
    diff = [abs(x-y) for x, y in zip(cells, LITERAL)]
    return sum(d > 0 for d in diff), sum(diff)


def intervals(values):
    """Compact representation of the attained integers, preserving any gaps."""
    groups = []
    for _, terms in groupby(enumerate(sorted(set(values))), lambda p: p[1] - p[0]):
        entries = [x for _, x in terms]
        groups.append(str(entries[0]) if len(entries) == 1 else f'{entries[0]}-{entries[-1]}')
    return ' '.join(groups)


def summarize(band, rule, tables):
    changes = Counter(edits(c)[0] for c in tables)
    distances = Counter(edits(c)[1] for c in tables)
    retained = [sum(c[i] == LITERAL[i] for c in tables) for i in range(6)]
    fixed = [sum(totals(c)[i] == TOTALS[i] for c in tables) for i in range(3)]
    return [band, rule, len(tables), sum(totals(c) == TOTALS for c in tables),
            sum(c[:3] == LITERAL[:3] for c in tables), sum(c[3:] == LITERAL[3:] for c in tables),
            *fixed, *retained, *(changes[i] for i in range(7)),
            min(distances), distances[min(distances)]]


def main():
    n_total = comb(YES+2, 2) * comb(NO+2, 2)
    n_positive = comb(YES-1, 2) * comb(NO-1, 2)
    print(f'{n_total} tables, {n_positive} positive, {n_total-n_positive} with a zero')
    save('targets.csv', ['component', 'target', 'printed_half_width', 'wider_half_width'],
         zip(COMPONENTS, TARGET, TOL['printed'], TOL['wider']))
    literal_result = results(LITERAL)
    pools = {(band, rule): [] for band in TOL for rule in ('odds', 'joint')}
    endpoints = {band: Counter() for band in TOL}
    min_gap = {band: Dec('Infinity') for band in TOL}
    ties = Counter()
    diagnostic = []
    for cells in candidates():
        assert min(cells) > 0 and sum(cells[:3]) == YES and sum(cells[3:]) == NO
        actual = fit(cells)
        diff = [abs(x-y) for x, y in zip(actual, TARGET)]
        flags = []
        for band, tol in TOL.items():
            odds_ok, tie = check_odds(cells, band)
            if band == 'wider':
                assert odds_ok
            passed = [diff[i] <= tol[i] for i in LIMITS]
            joint = odds_ok and all(passed)
            flags.extend((int(odds_ok), int(joint)))
            if odds_ok:
                pools[band, 'odds'].append(cells)
                ties[band, 'odds'] += int(tie)
                min_gap[band] = min(min_gap[band], *(abs(diff[i]-tol[i]) for i in LIMITS))
                mask = sum(int(p) << j for j, p in enumerate(passed))
                endpoints[band][mask] += 1
            if joint:
                pools[band, 'joint'].append(cells)
                ties[band, 'joint'] += int(tie)
        diagnostic.append([*cells, *flags, *edits(cells)])
    save('odds.csv', CELLS + ['printed_odds', 'printed_joint', 'wider_odds', 'wider_joint',
                             'changed_cells', 'absolute_change'], diagnostic)
    save('checks.csv', ['scenario', *CELLS, *COMPONENTS, *['diff_' + k for k in COMPONENTS]],
         [['literal', *literal_result]] +
         [['printed' if c in pools['printed', 'joint'] else 'wider_only', *results(c)]
          for c in pools['wider', 'joint']])
    summary, ranges, retained = [], [], []
    for (band, rule), tables in pools.items():
        assert len(tables) == len(set(tables))
        print(band, rule, len(tables), 'with OR ties:', ties[band, rule])
        summary.append(summarize(band, rule, tables))
        cols = list(zip(*(c + totals(c) for c in tables)))
        for j, (name, values) in enumerate(zip(CELLS + SUMS, cols)):
            outer_high = YES-2 if j < 3 else NO-2 if j < 6 else YES+NO-4
            ranges.append([band, rule, name, 1 if j < 6 else 2, outer_high, min(values),
                           max(values), len(set(values)), intervals(values)])
    for band in TOL:
        print(band, 'smallest CI boundary gap among OR matches:', min_gap[band])
        assert min_gap[band] > Dec('1e-30')
        for required in range(16):
            included = [(required >> j) & 1 for j in range(4)]
            n = sum(k for mask, k in endpoints[band].items() if mask & required == required)
            retained.append([band, *included, n])
    save('summary.csv', ['band', 'rule', 'n', 'fixed_totals', 'fixed_yes', 'fixed_no',
                         *['fixed_' + x for x in SUMS + CELLS],
                         *[f'changed_{j}' for j in range(7)], 'min_absolute_change', 'n_at_min_absolute'],
         summary)
    save('ranges.csv', ['band', 'rule', 'quantity', 'outer_min', 'outer_max', 'min', 'max',
                        'n_values', 'attained'], ranges)
    save('endpoints.csv', ['band', *[COMPONENTS[i] for i in LIMITS], 'n_with_both_odds'], retained)


if __name__ == '__main__':
    main()
