"""Diagnostic follow-up. Retain either the outcome totals or the support totals."""
from pathlib import Path
import csv
from math import exp, sqrt
from statistics import NormalDist

folder = Path(__file__).resolve().parent
with (folder / "inputs.csv").open(newline="") as f:
    data = [r for r in csv.DictReader(f) if r["variable"]=="Support from partner"]
no, yes = sorted(data, key=lambda r: int(r["reference"]))
assert no["level"] == "No" and yes["level"] == "Yes"
A,B,C,D = [int(r[k]) for r in [no,yes] for k in ("cases","controls")]
target = [float(no[k]) for k in ("cor","cl","cu")]
z = NormalDist().inv_cdf(.975)

def enumerate_splits(fixed, n, m):
    count = printed = wider = 0
    best = (float("inf"),)
    for a in range(1,n):
        for j in range(1,m):
            b,c = (j,n-a) if fixed=="outcome" else (n-a,j)
            d = m-j
            ratio = a*d/(b*c)
            width = z*sqrt(1/a+1/b+1/c+1/d)
            fitted = (ratio,ratio*exp(-width),ratio*exp(width))
            gap = max(abs(got-want) for got,want in zip(fitted,target))
            count += 1
            printed += gap <= .005+1.e-12
            wider += gap <= .02+1.e-12
            best = min(best,(gap,a,b,c,d,*fitted))
    return (fixed,n,m,count,printed,wider,*best)

if __name__ == "__main__":
    with (folder / "fixed_margins.csv").open("w",newline="") as f:
        w=csv.writer(f)
        w.writerow("fixed first_total second_total positive_splits printed_hits wider_hits best_max_gap no_cases no_controls yes_cases yes_controls best_OR best_lower best_upper".split())
        w.writerow(enumerate_splits("outcome", A+C, B+D))
        w.writerow(enumerate_splits("support", A+B, C+D))
