"""Collect version pointers for the joint-study cohort. No regression fitting."""
import csv, hashlib, json, pathlib, xml.etree.ElementTree as ET, re
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from urllib.parse import quote
import time
B=pathlib.Path(__file__).resolve().parent
F=B.parent/'screening/calibration'
C=B/'.cache'
C.mkdir(exist_ok=True)
def get(path,url):
    p=C/path
    if not p.exists():
        for wait in (1,3,6):
            try:
                with urlopen(Request(url,headers={'User-Agent':'TabularConstraints-study/1.0'}),timeout=20) as f:
                    p.write_bytes(f.read())
                break
            except OSError:
                if wait==6:raise
                time.sleep(wait)
    return p.read_bytes()
def read(r):
    pid,doi=r['pmcid'],r['doi']
    source=(F/'.cache/xml'/f'{pid}.xml').read_bytes()
    root=ET.fromstring(source)
    rel=[e.get('{http://www.w3.org/1999/xlink}href','') for e in root.findall('./front/article-meta/related-article') if e.get('related-article-type','') in ['correction-forward','retraction-forward']]
    rec=dict(pmcid=pid,doi=doi,sha256=hashlib.sha256(source).hexdigest(),pmc_notices=' '.join(rel))
    try:
        meta=json.loads(get(pid+'.json','https://api.crossref.org/works/'+quote(doi,safe='/')))['message']
        rec['registered_doi']=meta['DOI']
        rec['publisher']=meta.get('resource',{}).get('primary',{}).get('URL','')
        rec['updates']=','.join(x['DOI'] for x in meta.get('updated-by',[]))
    except Exception as e:print(pid,'metadata',e,flush=True)
    try:
        lst=ET.fromstring(get(pid+'.list','https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix='+pid+'.'))
        versions=[t.text for t in lst.findall('.//{*}Key') if re.fullmatch(pid+r'\.\d+/'+pid+r'\.\d+\.xml',t.text)]
        rec['xml_versions']=' '.join(versions)
    except Exception as e:print(pid,'versions',e,flush=True)
    print(pid,rec.get('updates'),rec.get('xml_versions'),flush=True)
    return rec
if __name__=='__main__':
    cohort=[r for r in csv.DictReader((F/'shortlist.csv').open()) if r['action']=='joint']
    with ThreadPoolExecutor(1) as pool, (C/'source_check.csv').open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames='pmcid doi sha256 pmc_notices registered_doi publisher updates xml_versions'.split())
        w.writeheader()
        w.writerows(pool.map(read,cohort))

    if (C/'source_check.csv').read_bytes()!=(B/'sources.csv').read_bytes():
        raise ValueError('Source listing differs. Inspect .cache/source_check.csv before using it.')
    for r in csv.DictReader((B/'pdfs.csv').open()):
        raw=get(r['pmcid']+'.pdf',r['source'])
        if hashlib.sha256(raw).hexdigest()!=r['sha256']:
            raise ValueError('Check source PDF version for '+r['pmcid'])
