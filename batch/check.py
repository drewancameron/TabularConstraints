"""Necessary conditions for a joint fit with fixed outcome-by-category counts.

Run python3 batch/check.py PMC... [PMC...] from the project root.
No row-wise check of adjusted estimates certifies an allocation.
"""
from collections import defaultdict
import csv
from decimal import Decimal
from math import exp, log, sqrt, inf
from pathlib import Path
from statistics import NormalDist
import sys

Z = NormalDist().inv_cdf(.975)
ROOT = Path(__file__).resolve().parents[1]
KEY = ['model', 'variable', 'level']
EPS = 1.e-11  # inclusive comparison guard on band boundaries
BANDS = ['printed', 'wider']


def tolerance(s, band):
    half = float(Decimal('0.5').scaleb(Decimal(s).as_tuple().exponent))
    return half if band == 'printed' else max(half, min(.02, .05 * float(s)))


def se_bound(counts):
    return sqrt(sum(1/n for n in counts)) if min(counts) > 0 else inf


def envelope(values, band, se_min):
    """Project the allowable log-OR / CI region onto log OR. Empty cells skip a constraint."""
    def limits(s):
        if not s:
            return -inf, inf
        val, tol = float(s), tolerance(s, band)
        if val + tol <= 0:
            raise ValueError(f'Nonpositive upper edge for {s}')
        return (log(val - tol) if val > tol else -inf, log(val + tol))
    (bl, bh), (ll, lh), (ul, uh) = map(limits, values)
    lo = max(bl, (ll + ul) / 2, ll + Z * se_min)
    hi = min(bh, (lh + uh) / 2, uh - Z * se_min)
    return lo, hi


def write(folder, name, records, fields):
    with (folder / (name + '.csv')).open('w', newline='', encoding='utf-8') as fp:
        writer = csv.DictWriter(fp, fieldnames=fields)
        writer.writeheader()
        for r in records:
            writer.writerow({k: (format(v, '.13g') if isinstance(v, float) else v)
                             for k, v in r.items()})


def run(folder, *, model_based=True):
    """Disable the independent model-based SE floor for robust variance."""
    groups = defaultdict(list)
    with (folder / 'inputs.csv').open(encoding='utf-8-sig', newline='') as fp:
        for r in csv.DictReader(fp):
            r = {k: v.strip() for k, v in r.items()}
            for key in ('cases', 'controls', 'reference'):
                r[key] = int(r[key])
            if r['reference'] not in (0, 1) or min(r['cases'], r['controls']) < 0:
                raise ValueError(r)
            groups[r['model'], r['variable']].append(r)
    totals, crude, adj = [], [], []
    for (model, variable), rows in groups.items():
        if len(set(r['level'] for r in rows)) != len(rows):
            raise ValueError(f'Duplicate level {model} {variable}')
        refs = [r for r in rows if r['reference']]
        if len(refs) != 1:
            raise ValueError(f'Expected one reference for {model} {variable}')
        ref = refs[0]
        n1, n0 = [sum(r[k] for r in rows) for k in ('cases', 'controls')]
        totals.append(dict(model=model, variable=variable, cases=n1, controls=n0, n=n1+n0))
        for r in rows:
            if r['reference']:
                continue
            data = {k: r[k] for k in KEY}
            data['reference'] = ref['level']
            a, b, c, d = r['cases'], r['controls'], ref['cases'], ref['controls']
            se = se_bound((a, b, c, d))
            vals = [r[k] for k in ('cor', 'cl', 'cu')]
            if any(vals):
                out = {**data, 'cor': vals[0], 'cl': vals[1], 'cu': vals[2]}
                if se == inf:
                    out.update(printed='zero_cell', wider='zero_cell')
                else:
                    est = a*d/(b*c)
                    calc = (est, est * exp(-Z*se), est * exp(Z*se))
                    for k, x, s in zip(('or', 'lower', 'upper'), calc, vals):
                        out['calc_' + k] = x
                        out['delta_' + k] = x-float(s) if s else ''
                    for band in BANDS:
                        failed = [k for k, x, s in zip(('or','lower','upper'), calc, vals)
                                  if s and abs(x-float(s)) > tolerance(s, band) + EPS]
                        out[band] = '+'.join(failed) or 'pass'
                crude.append(out)
            vals = [r[k] for k in ('aor','al','au')]
            if any(vals):
                out = {**data, 'aor': vals[0], 'al': vals[1], 'au': vals[2], 'min_se': se if model_based else ''}
                for band in BANDS:
                    if model_based and se == inf:
                        out[band] = 'zero_cell'
                        continue
                    l, h = envelope(vals, band, 0)
                    lo, hi = envelope(vals, band, se if model_based else 0)
                    out[band + '_min_or'] = exp(lo)
                    out[band + '_max_or'] = exp(hi)
                    out[band] = ('wald_symmetry' if l > h + EPS else
                                 'se_bound' if lo > hi + EPS else 'open')
                adj.append(out)
    write(folder, 'margins', totals, ['model','variable','cases','controls','n'])
    write(folder, 'crude', crude, KEY+['reference','cor','cl','cu','calc_or','calc_lower',
                                     'calc_upper','delta_or','delta_lower','delta_upper',*BANDS])
    write(folder, 'adjusted', adj, KEY+['reference','aor','al','au','min_se']+
          [k for band in BANDS for k in (band+'_min_or',band+'_max_or',band)])
    for model in dict.fromkeys(t['model'] for t in totals):
        def subset(rows):
            return [t for t in rows if t['model'] == model]
        print(folder.name, model, 'outcome totals',
              sorted({(t['cases'],t['controls']) for t in subset(totals)}))
        for label, output, success in [('crude',crude,'pass'), ('adjusted',adj,'open')]:
            model_rows = subset(output)
            print(label, len(model_rows), 'contrasts. Failed necessary checks',
                  {band: sum(t[band] != success for t in model_rows) for band in BANDS})
    return totals, crude, adj


if __name__ == '__main__':
    for pid in sys.argv[1:]:
        run(ROOT / 'studies' / pid, model_based=pid != 'PMC11524500')
