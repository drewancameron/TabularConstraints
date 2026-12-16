"""Exploratory common display rule for positive two-place crude results."""
import csv
from decimal import Decimal as D, ROUND_DOWN
from pathlib import Path

folder = Path(__file__).resolve().parent
with (folder/'crude.csv').open() as f, (folder/'display.csv').open('w',newline='') as g:
    w=csv.writer(g)
    w.writerow(['variable','component','printed','calculated','three_places','discard_third','same'])
    for r in csv.DictReader(f):
        for key, col in zip(('cor','cl','cu'),('calc_or','calc_lower','calc_upper')):
            x = D(r[col])
            three = x.quantize(D('.001'))
            two = three.quantize(D('.01'),rounding=ROUND_DOWN)
            # The last-digit rounding of crude.csv cannot straddle a 3-place tie.
            assert abs(three-x) < D('.0004999999')
            w.writerow([r['variable'],key,r[key],x,three,two,D(r[key])==two])
