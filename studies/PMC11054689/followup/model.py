"""Shared Table 5 transcription and model coding."""
import csv
from pathlib import Path
import itertools
import numpy as np

DIR = Path(__file__).resolve().parent
with (DIR.parent / 'inputs.csv').open() as f:
    rows = list(csv.DictReader(f))
names = list(dict.fromkeys(r['variable'] for r in rows))
levels = [[r for r in rows if r['variable']==v] for v in names]
targets = [r for r in rows if r['reference']=='0']
counts = np.array([[int(r[c]) for c in ('cases','controls')] for r in targets])
coeffs = np.array([[float(r[c]) for c in ('aor','al','au')] for r in targets])
tol = {'printed': 0.005*np.ones_like(coeffs), 'wider': np.maximum(0.005,np.minimum(0.02,0.05*coeffs))}
for group in levels:
    assert sum(int(r['reference']) for r in group)==1
    assert [sum(int(r[c]) for r in group) for c in ('cases','controls')]==[375,96]

def profiles():
    """Zero-based tuple, flattened index stride, intercept and dummy matrix."""
    sizes = [len(g) for g in levels]
    codes = np.array(list(itertools.product(*(range(s) for s in sizes))))
    strides = np.cumprod([1]+sizes[::-1])[:-1][::-1]
    X = np.column_stack([np.ones(len(codes))]+[codes[:,i]==g.index(r)
         for i,g in enumerate(levels) for r in g if r['reference']=='0'])
    assert X.shape==(5760,19) and np.array_equal(codes@strides, np.arange(len(X)))
    return codes, strides, X
