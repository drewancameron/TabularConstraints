"""Cross-check Python enumeration, then find best simultaneous crude coverage."""
import csv
from pathlib import Path
import subprocess
from io import StringIO
from math import log, sqrt

from enumerate import (AGE, PARTNER, BIRTH, INLAWS, TARGETS, TABLES, N, Z, BANDS,
                       allowed, fit, candidates, save, matches)

folder = Path('.cache')
folder.mkdir(exist_ok=True)
exe = folder/'independent'
subprocess.run(['c++','-O3','-std=c++17','independent.cpp','-o',str(exe)], check=True)
targets = ''.join(' '.join(str(round(x*1000)) for x in t)+'\n' for t in TARGETS.values())


def run(*args):
    return subprocess.run([str(exe),*args],input=targets,check=True,
                          text=True,stdout=subprocess.PIPE).stdout


def bit(name):
    return 1 << list(TARGETS).index(name)


def requiring(masks, *names):
    mask = sum(map(bit, names))
    return {pair for pair,hits in masks.items() if hits & mask == mask}


data = [tuple(map(int,r.split())) for r in run().splitlines()]
wanted = set()
maxima, counts, overlap, strict_subset = [], [], [], []
for i,h in enumerate(BANDS):
    masks = {(row[0],row[1]):row[2+i] for row in data}
    assert len(masks)==(N-3)*(N-2)//2
    assert all(masks[y,u]==masks[u,y] for y,u in masks)
    # Compare every intermediate intersection in the Python calculation.
    for scenario in ('all','omit_partner'):
        left = candidates(h)
        for rec in csv.DictReader(open('intersections.csv')):
            if float(rec['tolerance'])!=h or rec['scenario']!=scenario:
                continue
            name = rec['last_constraint_added']
            if name in TARGETS:
                left.intersection_update(requiring(masks,name))
            assert len(left)==int(rec['pairs_N_at_most_552'])
            assert sum(y+u==N for y,u in left)==int(rec['pairs_N_552'])
        assert not left
    # Tightest common-subset certificate after freeing every predictor margin.
    age_bound = log((TARGETS[AGE][2]+h)/(TARGETS[AGE][1]-h))/(2*Z)
    both = requiring(masks,BIRTH,PARTNER)
    wanted.update(both)
    for y,u in sorted(both):
        se = sqrt(4/y+4/u)
        assert se > age_bound
        overlap.append([h,y,u,se,age_bound])
    assert not requiring(masks,BIRTH,INLAWS,'Planned pregnancy')
    for name in TARGETS:
        viable = requiring(masks,name)
        full = sorted(y for y,u in viable if y+u==N)
        counts.append([h,name,len(viable),len(full),(176,376) in viable])
        if name in (BIRTH,PARTNER):
            wanted.update((y,N-y) for y in full)
    # Largest possible number of rows fitting any common (Y,U) pair.
    best = max(mask.bit_count() for mask in masks.values())
    for (y,u),mask in masks.items():
        if mask.bit_count()==best:
            wanted.add((y,u))
            maxima.append([h,y,u,best,' | '.join(name for name in TARGETS if not bit(name)&mask)])
    # Free partner recoding but retain the binary EPDS outcome among included women.
    any_subset = {(y,u) for y,u in requiring(masks,PARTNER) if y<=176 and u<=376}
    largest = max(map(sum,any_subset))
    for y,u in sorted(any_subset):
        if y+u==largest:
            wanted.add((y,u))
            strict_subset.append([h,largest,y,u,N-largest])

# Compare every integer allocation at each limiting or maximizing outcome split.
wanted_file = folder/'wanted.txt'
wanted_file.write_text(''.join(f'{y} {u}\n' for y,u in sorted(wanted)))
observed = set()
for rec in csv.DictReader(StringIO(run(str(wanted_file)))):
    name = list(TARGETS)[int(rec['index'])-1]
    row = tuple(int(rec[col]) for col in ['Y','U','a','b','c','d','printed_match'])
    observed.add((name,*row))
expected = {(name,*row[:6],int(row[-1])) for name in TARGETS for row in matches(wanted,name)}
assert observed==expected

# One split per row at each maximum, every birth/partner split at their overlap.
def select(h,y,u,name):
    rows = [r[3:7] for r in observed if r[:3]==(name,y,u) and (h==.02 or r[-1])]
    a,b,c,d = TABLES[name]
    # Prefer a printed split, then a reversed reference direction if feasible.
    def rank(cells):
        return (cells!=(a,b,c,d), cells!=(c,d,a,b), cells)
    return sorted(rows,key=rank)


def labelled(h,y,u,name,cells):
    point = fit(*cells)
    assert allowed(point,TARGETS[name],h)
    return [h,y,u,name,*cells,*point,*(a-b for a,b in zip(point,TARGETS[name]))]


examples, anchors = [], []
for h,y,u,n,omitted in maxima:
    found = 0
    for name in TARGETS:
        rows = select(h,y,u,name)
        if rows:
            found += 1
            examples.append(labelled(h,y,u,name,rows[0]))
    assert found==n
for h,y,u,*_ in overlap:
    for name in (PARTNER,BIRTH):
        for cells in select(h,y,u,name):
            anchors.append(labelled(h,y,u,name,cells))
for name,y,u,a,b,c,d,strict in sorted(observed):
    if name in (PARTNER,BIRTH) and y+u==N:
        anchors.append(labelled(.005 if strict else .02,y,u,name,(a,b,c,d)))
for h,_,y,u,_ in strict_subset:
    for cells in select(h,y,u,PARTNER):
        anchors.append(labelled(h,y,u,PARTNER,cells))
columns = ('tolerance','Y','U','contrast','a','b','c','d','OR','lower','upper','delta_OR','delta_lower','delta_upper')
save('coverage.csv',('tolerance','Y','U','max_triples','unattainable_triples'),maxima)
save('coverage_examples.csv',columns,examples)
save('anchors.csv',columns,anchors)
save('support_subsets_recoded.csv',('tolerance','max_N','Y','U','min_removed'),strict_subset)
save('projection.csv',('tolerance','contrast','pairs_N_at_most_552','pairs_N_552','allows_176_376'),counts)
save('overlap.csv',('tolerance','Y','U','minimum_SE','maximum_age_SE'),overlap)
print('Independent enumeration verified.',len(observed),'tables at',len(wanted),'selected outcome splits.')
