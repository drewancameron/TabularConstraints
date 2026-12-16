"""Fetch and verify linked publication files for the 13 joint assignments."""
import csv, hashlib, pathlib, subprocess, json, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
D = pathlib.Path(__file__).resolve().parent
B = D.parent
sys.path.insert(0, str(B))
from sources import C, get
S = B.parent/'screening/round3'

def fetch(r):
    pid, doi = r['pmcid'], r['doi']
    url = f'https://pmc-oa-opendata.s3.amazonaws.com/{pid}.1/{pid}.1.pdf'
    pdf = get(pid+'.pdf',url)
    assert pdf.startswith(b'%PDF')
    subprocess.run(['pdftotext','-layout',C/(pid+'.pdf'),C/(pid+'.txt')],check=True)
    print(pid, 'pdf',len(pdf),flush=True)
    xml = (S/'.cache/xml'/f'{pid}.xml').read_bytes()
    m = json.loads(get(pid+'.json','https://api.crossref.org/works/'+quote(doi,safe='/')))['message']
    assert m['DOI'].lower() == doi.lower()
    updates = ' '.join(x['DOI'] for x in m.get('updated-by',[]))
    return (pid,doi,hashlib.sha256(xml).hexdigest(),url,hashlib.sha256(pdf).hexdigest(),updates)

if __name__ == '__main__':
    cohort = [r for r in csv.DictReader((S/'shortlist.csv').open()) if r['action']=='joint']
    with ThreadPoolExecutor(4) as pool:
        records = list(pool.map(fetch,cohort))
    check = C/'round3_sources.csv'
    with check.open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow('pmcid doi xml_sha256 pdf pdf_sha256 updated_by'.split())
        w.writerows(records)
    target = D/'sources.csv'
    if not target.exists():
        target.write_bytes(check.read_bytes())
    if target.read_bytes() != check.read_bytes():
        raise ValueError('Version check failed. Inspect batch/.cache/round3_sources.csv')
