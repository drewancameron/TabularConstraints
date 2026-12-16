"""Read the frozen XML table layouts for three handoffs. Rebuild cache via calibrate.py."""
import csv
from pathlib import Path
import re
from xml.etree import ElementTree as ET
from check import ROOT

def text(node):
    return ' '.join(''.join(node.itertext()).split())

def table(pid,num):
    path=ROOT/'screening/calibration/.cache/xml'/f'PMC{pid}.xml'
    t=ET.parse(path).findall('.//table-wrap')[num-1]
    return [[text(c) for c in r if c.tag in ('td','th')] for r in t.findall('.//tr')]

def save(pid,rows):
    with (ROOT/f'studies/PMC{pid}/inputs.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('model variable level reference cases controls cor cl cu aor al au'.split())
        for row in rows:
            assert len(row)==12,row
            w.writerow(row)

def triple(s):
    if s in ('','Reference','Ref'):
        return ['']*3
    vals=re.findall(r'[0-9]+(?:\.[0-9]+)?',s)
    if len(vals)!=3:
        raise ValueError(s)
    return vals

def maldives():
    labels=iter('sex age education marital occupation income family living'.split())
    for r in table(11047027,2)[3:]:
        if not r[1]:
            var=next(labels)
            continue
        ref=int(r[3]=='1.00' and not r[4])
        yield ['glycaemia',var,r[0],ref,r[1].split()[0],r[2].split()[0],
                *triple('' if ref else r[3]+ ' '+r[4]),
                *triple(r[6]+' '+r[7] if r[7] else '')]

def uganda():
    for r in table(10927344,3)[2:]:
        if len(r)==1 or not r[1]:
            var=r[0].rstrip('∗')
            continue
        yield ['ida',var,r[0],int(r[3]=='Ref'),r[2].split()[0],r[1].split()[0],
               *triple(r[3]),*triple(r[5])]
    yield ['ida','Deworming in last 3 months','not_listed',0,30,44,*['']*6]

def myanmar():
    margins={}
    for t in (1,2,3):
        for r in table(11261082,t)[2:]:
            if len(r)<4 or not r[1]:
                var=r[0]
                continue
            margins[var,r[0]]=(r[3].split()[0],r[2].split()[0])
    for r in table(11261082,4)[2:]:
        if not r[1]:
            var=r[0]
            continue
        k=r[0] if r[0]!='Othersb' else 'Othersc'
        yield ['postpartum',var,r[0],int(r[1]=='Reference'),*margins[var,k],*triple(r[1]),*triple(r[3])]
if __name__=='__main__':
    for pid,reader in [(11047027,maldives),(10927344,uganda),(11261082,myanmar)]:
        save(pid,list(reader()))
