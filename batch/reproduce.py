"""Recalculate all necessary checks and verify saved evidence without a new search."""
import hashlib
import subprocess
import sys
from check import ROOT, run, write
from independent import rows,run as crosscheck

F=ROOT/'batch'
def execute(*args,wd=ROOT):
    subprocess.run(args,cwd=wd,check=True)
def r(folder,script='verify.R'):
    execute('Rscript','--vanilla',script,wd=ROOT/'studies'/folder)
def verify():
    cohort=[r for r in rows(ROOT/'screening/calibration/shortlist.csv') if r['action']=='joint']
    ids=[r['pmcid'] for r in cohort]
    assert len(set(ids))==len(ids)==20
    source=rows(F/'sources.csv')
    pdf=rows(F/'pdfs.csv')
    assert ids==[r['pmcid'] for r in source]==[r['pmcid'] for r in pdf]
    metrics=[]
    for paper,xml,article in zip(cohort,source,pdf):
        pid=paper['pmcid']
        assert paper['doi'].casefold()==xml['registered_doi'].casefold()
        for path,record in [(ROOT/f'screening/calibration/.cache/xml/{pid}.xml',xml),
                            (F/f'.cache/{pid}.pdf',article)]:
            if path.exists():
                assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256'],path
        folder=ROOT/'studies'/pid
        for file in ['README.md','analysis.md','inputs.csv']:
            assert (folder/file).is_file(),(folder,file)
        margins,crude,adjusted=run(folder)
        for m in dict.fromkeys(x['model'] for x in margins):
            rec=dict(pmcid=pid,topic=paper['topic_query'],model=m,source=paper['article'],
                     report=f'../studies/{pid}/README.md')
            rec['distinct_outcome_totals']=len(set((x['cases'],x['controls']) for x in margins if x['model']==m))
            for key,results,ok in [('crude',crude,'pass'),('adjusted',adjusted,'open')]:
                group=[x for x in results if x['model']==m]
                rec[key+'_contrasts']=len(group)
                for band in ('printed','wider'):
                    rec[key+'_necessary_fail_'+band]=sum(x[band]!=ok for x in group)
            metrics.append(rec)
    assert len(metrics)==21
    write(F,'checks',metrics,list(metrics[0]))
    crosscheck()
    execute('Rscript','--vanilla','batch/verify.R')
    for id in ['PMC11676556','PMC11104620','PMC11682220','PMC11581797','PMC11220119']:
        execute('Rscript','--vanilla','studies/PMC11220119/verify.R',id)
    for id in ['PMC11104620','PMC11581797']:
        r(id,'secondary.R')
    for id in ['PMC11153174','PMC11665452','PMC11628244','PMC10912183','PMC11054689',
               'PMC10796940','PMC11616239','PMC11261082']:
        r(id)
    execute(sys.executable,'studies/PMC11047027/certificate.py')
    print('Completed 20 papers and 21 outcome models.')
if __name__=='__main__':
    verify()
