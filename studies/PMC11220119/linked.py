"""Check only the aligned rows in assigned model and supporting tables.
The source files are the PMC XML recorded in screening/calibration/manifest.csv.
The row numbers below are zero-based indices within the JATS table body."""
import csv, hashlib, re, sys
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[2]
batch = root/'screening/calibration'
pid = sys.argv[1]
folder = root/'studies'/pid
with (folder/'inputs.csv').open() as f: data=list(csv.DictReader(f))
with (batch/'manifest.csv').open() as f: sha=next(r['sha256'] for r in csv.DictReader(f) if r['pmcid']==pid)
xml = (batch/'.cache/xml'/f'{pid}.xml').read_bytes()
assert hashlib.sha256(xml).hexdigest()==sha
tables = {k:[[re.sub(r'\s+',' ',''.join(cell.itertext())).strip() for cell in row]
             for row in t.findall('.//tbody/tr')]
          for k,t in enumerate(ET.fromstring(xml).findall('.//table-wrap'),1)}
records=[]
def add(t,i,r,kind,printed,count,pc='',den=None):
    calc=100*printed/den if den else ''
    ok = (abs(calc-float(pc))<=.5*10**(-len(pc.partition('.')[2]))+1e-10 if pc else '')
    records.append([t,i,r['variable'],r['level'],kind,printed,count,printed==count,pc,
                    den or '',calc,ok])
def shared(t,indices,items,mode,den=None):
    assert len(indices)==len(items)
    for i,r in zip(indices,items):
        cells=tables[t][i]
        a,b=int(r['cases']),int(r['controls'])
        if mode=='total':
            add(t,i,r,'N',int(cells[-2]),a+b,cells[-1],den)
        if mode=='prison':
            n,p=re.match(r'(\d+) \(([0-9.]+)\)',cells[-1]).groups()
            add(t,i,r,'N',int(n),a+b,p if den else '',den)
        if mode=='prevalence':
            pc,case,n=re.findall(r'[0-9.]+',cells[1].replace(',',''))
            add(t,i,r,'N',int(n),a+b)
            add(t,i,r,'cases',int(case),a,pc,int(n))
        if mode=='Zhejiang':
            assert cells[0]==r['level']
            for col,kind,needed in [(1,'N',a+b),(2,'controls',b),(3,'cases',a)]:
                n,p=re.match(r'([0-9,]+) \(([0-9.]+)',cells[col]).groups()
                add(t,i,r,kind,int(n.replace(',','')),needed,p,30744 if col==1 else a+b)
        if mode in ('row','column'):
            if pid=='PMC11676556': pair=cells[2],cells[1]
            elif pid=='PMC11581797': pair=cells[-5:-3] if t==5 else [v for v in cells if re.match(r'\d+\s*\(',v)][:2]
            elif t==4: pair=cells[-2:]
            else: pair=cells[1:3]
            for text,kind,needed,D in zip(pair,('cases','controls'),(a,b),den or (a+b,a+b)):
                n,p=re.match(r'(\d+)\s*\(([0-9.]+)',text).groups()
                add(t,i,r,kind,int(n),needed,p,D)

if pid=='PMC11676556':
    shared(1,[9,10,*range(6),11,12,13,14],data[:12],'total',498)
    shared(2,[10,11],data[14:16],'total',498)
    # Exercise pools moderate and vigorous. Check both totals in source.R.
    n=sum(int(tables[2][i][-2]) for i in (8,9))
    add(2,'8+9',data[16],'N',n,int(data[16]['cases'])+int(data[16]['controls']))
    shared(2,[7],data[-1:],'total',498)
    shared(6,[1,2,*range(4,10),*range(11,15),16,17,19,20,22,23],data,'row')
elif pid=='PMC11104620':
    shared(2,[27,28,35,36],data[:4],'total',422)
    shared(3,[9,10,11],data[4:7],'total',422)
    shared(4,[10,11,13,14,7,8,1,2],data[7:],'row')
    shared(5,[1,2,4,5,7,8,9,11,12,14,15,17,18,20,21],data,'row')
elif pid=='PMC11682220':
    for idx,t,i in [(0,2,0),(2,3,0),(4,2,12),(6,3,15),(8,4,2),(10,3,21),
                    (12,3,23),(14,4,0),(16,4,4),(18,4,6),(20,4,10),(22,4,16),
                    (24,5,4),(26,5,10),(28,5,12),(30,5,14)]:
        shared(t,[i,i+1],data[idx:idx+2],'total',360)
elif pid=='PMC11581797':
    shared(1,[0,1,2,3,29,30],data[:6],'prison',420)
    shared(2,[0,1],data[6:8],'prison',420)
    shared(2,[12,13],data[8:10],'prison') # eligibility unresolved
    shared(2,[15,16,18,19,25,24,27,28],data[10:],'prison',420)
    shared(4,[0,1,2,3,11,12],data[:6],'column',(165,255))
    shared(5,[i for i,x in enumerate(tables[5]) if any(x)],data,'column',(165,255))
elif pid=='PMC11220119':
    shared(1,[2,3,12,13,14,19,20,21,22,24,25,26,28,29,30,*range(32,35),*range(36,40)],data,'Zhejiang')
    shared(2,[3,4,6,7,8,10,11,12,13,15,16,17,19,20,21,23,24,25,27,28,29,30],data,'prevalence')
else: raise ValueError(pid)
with (folder/'linked.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('table,xml_row,variable,level,quantity,published,model_cells,counts_equal,published_pct,denominator,calculated_pct,rounding_match'.split(','))
    w.writerows(records)
for r in records:
    if r[7] is False or r[-1] is False: print(r)
