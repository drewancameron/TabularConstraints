"""Recheck the thirteen joint assignments, without rerunning stochastic searches."""
import argparse
import hashlib
from pathlib import Path
from collections import Counter
import subprocess
import sys
from tempfile import TemporaryDirectory
import shutil

D = Path(__file__).resolve().parent
B = D.parent
ROOT = B.parent
S = ROOT/'screening/round3'
sys.path.insert(0,str(B))
from check import run, write
from independent import rows, run as crosscheck

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check_sources(cohort):
    records = rows(D/'sources.csv')
    assert len(cohort)==13 and [r['pmcid'] for r in cohort]==[r['pmcid'] for r in records]
    versions = {r['pmcid']:r for r in rows(S/'versions.csv')}
    notices = {r['pmcid']:r for r in rows(S/'notices.csv')}
    verified = 0
    for paper,record in zip(cohort,records):
        pid = paper['pmcid']
        assert paper['doi'].lower()==record['doi'].lower()
        assert not record['updated_by'] and not notices[pid]['xml_forward']
        assert notices[pid]['pubmed_status']=='no relevant link'
        assert versions[pid]['xml_versions']==f'{pid}.1/{pid}.1.xml'
        for path,k in [(S/'.cache/xml'/f'{pid}.xml','xml_sha256'),
                       (B/'.cache'/f'{pid}.pdf','pdf_sha256')]:
            if path.is_file():
                assert digest(path)==record[k],path
                verified+=1
    supplements = [r for r in rows(S/'supplements.csv') if r['pmcid'] in {x['pmcid'] for x in cohort}]
    extra = 0
    for r in supplements:
        paths = list((S/'.cache').glob('*/*'+r['url'].split('/')[-1]))
        if paths:
            assert any(digest(path)==r['sha256'] for path in paths),paths
            extra+=1
    print(f'Local source hashes confirmed for {verified}/26 XML/PDF and {extra}/{len(supplements)} linked attachments.')

def check_rows(cohort):
    metrics=[]
    for paper in cohort:
        pid=paper['pmcid']
        folder=ROOT/'studies'/pid
        margins,crude,adjusted=run(folder,model_based=pid!='PMC11524500')
        for model in dict.fromkeys(x['model'] for x in margins):
            rec=dict(pmcid=pid,topic=paper['topic_query'],model=model,source=paper['article'],
                     report=f'../../studies/{pid}/README.md')
            rec['distinct_outcome_totals']=len({(x['cases'],x['controls']) for x in margins if x['model']==model})
            for key,results,ok in [('crude',crude,'pass'),('adjusted',adjusted,'open')]:
                group=[x for x in results if x['model']==model]
                rec[key+'_contrasts']=len(group)
                for band in ['printed','wider']:
                    rec[key+'_necessary_fail_'+band]=sum(x[band]!=ok for x in group)
            metrics.append(rec)
    findings = rows(D/'findings.csv')
    assert len(metrics)==len(findings)==14
    assert [(r['pmcid'],r['model']) for r in metrics]==[(r['pmcid'],r['model']) for r in findings]
    primary=[r for r in findings if r['assignment']=='primary']
    assert len(primary)==13 and len({r['pmcid'] for r in primary})==13
    assert Counter(r['wider'] for r in primary)==dict(compatible=3,incompatible=9,unresolved=1)
    assert all(r['printed']=='incompatible' for r in findings)
    for r,f in zip(metrics,findings):
        if f['wider']=='compatible':
            assert r['distinct_outcome_totals']==1
            assert r['crude_necessary_fail_wider']==r['adjusted_necessary_fail_wider']==0
    for key,amount in [('crude',108),('adjusted',115)]:
        assert sum(r[key+'_contrasts'] for r in metrics)==amount
    crosscheck('round3')
    subprocess.run(['Rscript','--vanilla','batch/verify.R','round3'],cwd=ROOT,check=True)
    write(D,'checks',metrics,list(metrics[0]))
    for label in ['crude','adjusted']:
        print(label, {k:sum(r[k] for r in metrics) for k in metrics[0] if k.startswith(label)})

def enumerate_again(pid):
    # Recompute exhaustive counts in a scratch folder and compare to the archive.
    folder=ROOT/'studies'/pid
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for f in ['inputs.csv','enumerate.py','pools.cpp','splits.cpp']:
            if (folder/f).is_file():
                shutil.copy(folder/f,tmp/f)
        subprocess.run([sys.executable,'enumerate.py'],cwd=tmp,check=True)
        for f in tmp.glob('*.csv'):
            expected,actual=rows(folder/f.name),rows(f)
            assert len(expected)==len(actual),f.name
            for a,b in zip(expected,actual):
                assert a.keys()==b.keys()
                for k in a:
                    assert a[k]==b[k] or abs(float(a[k])-float(b[k]))<1e-9,(f.name,k,a[k],b[k])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--enumerate',action='store_true',help='Also regenerate the paired study and sandwich study enumerations (C++17).')
    args=parser.parse_args()
    cohort=[r for r in rows(S/'shortlist.csv') if r['action']=='joint']
    check_sources(cohort)
    check_rows(cohort)
    for r in cohort:
        pid=r['pmcid']
        folder=ROOT/'studies'/pid
        for file in ['analysis.md','inputs.csv','README.md','verify.R']:
            assert (folder/file).is_file(),(pid,file)
        if args.enumerate and pid in ['PMC10920864','PMC11524500']:
            enumerate_again(pid)
        print('Verifying',pid,flush=True)
        subprocess.run(['Rscript','--vanilla','verify.R'],cwd=folder,check=True)
    print('Complete. 13 papers, 14 outcome models.')

if __name__=='__main__':
    main()
