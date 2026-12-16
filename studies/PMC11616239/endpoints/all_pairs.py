"""Continue from the four previously verified pooled intersections."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import csv
import numpy as np
from search import model, employment, unemployed, prior, yes, pair, here
import ranges

out=here/'pairs'

def read_profile(total):
    source={9:here/'conditional_9.csv',23:here/'conditional_23.csv',
            15:here.parent/'conditional_3.csv',22:here.parent/'conditional_6.csv'}[total]
    with source.open() as f:
        rows=list(csv.DictReader(f))
    lookup=[{r['level']:i for i,r in enumerate(g)} for g in model.groups]
    codes=[sum(lookup[k][row[v]]*model.stride[k] for k,v in enumerate(model.variables)) for row in rows]
    profile=np.concatenate([np.repeat(codes,[int(r[key]) for r in rows]) for key in ('cases','controls')])
    assert pair[profile].sum()==total
    return profile

def change(profile,total,rng):
    # Cross a prior-depression indicator between employed-status groups within outcome.
    v=profile.copy()
    current=pair[v].sum()
    step=1 if total>current else -1
    for _ in range(abs(current-total)):
        choices=[]
        for g in (v[:169],v[169:]):
            unemployed_flag=model.grid[g,employment]==unemployed
            history=model.grid[g,prior]==yes
            old=np.flatnonzero(history & (unemployed_flag==(step<0)))
            new=np.flatnonzero(~history & (unemployed_flag==(step>0)))
            if len(old) and len(new): choices.append((g,old,new))
        g,old,new=choices[rng.integers(len(choices))]
        i,j=rng.choice(old),rng.choice(new)
        delta=(model.grid[g[j],prior]-model.grid[g[i],prior])*model.stride[prior]
        g[i]+=delta
        g[j]-=delta
    assert pair[v].sum()==total
    return v

def series(sequence):
    model.root=out
    start,*goals=sequence
    profile=read_profile(start)
    records=[]
    for total in goals:
        for attempt in range(1,13):
            seed=1000*total+attempt
            rng=np.random.default_rng(seed)
            trial=change(profile,total,rng)
            b=np.zeros(model.X.shape[1])
            for stage in ((.12,120,5000,False),(.45,80,5000,True),(.8,60,8000,True),(1,80,8000,True)):
                trial,b,theta=model.optimize(trial,b,rng,*stage,hold_pair=pair)
                assert pair[trial].sum()==total
                err=abs(np.exp(theta)-model.target)
                if np.all(err<=model.tol): break
            record=[start,total,seed,(err/model.tol).max(),(err>model.tol).sum(),(err>.0005).sum()]
            records.append(record)
            if np.all(err<=model.tol):
                model.save(trial,total)
                profile=trial
                start=total
                break
        print('series',sequence[0],record,flush=True)
    return records

if __name__=='__main__':
    out.mkdir(exist_ok=True)
    groups=[list(range(9,-1,-1)),list(range(23,33)),list(range(9,13)),
            list(range(15,12,-1)),list(range(15,19)),list(range(22,18,-1))]
    nums=sorted(k for g in groups for k in g[1:])
    assert nums==sorted(set(range(33))-{9,15,22,23})
    with ProcessPoolExecutor(max_workers=4) as pool, (out/'search_log.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['start','pooled','seed','largest_scaled_error','failed_wider','failed_printed'])
        for result in pool.map(series,groups):
            writer.writerows(result)
    ranges.root=out
    with (out/'intersections.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['pool_target','pooled_count','lower','upper','cases_in_pair','result',
                         'cases_in_conditional_row_order'])
        for total in nums:
            if (out/f'conditional_{total}.csv').is_file():
                ranges.enumerate_intersections(total,writer)
