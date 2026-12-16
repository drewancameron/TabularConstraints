import sys
import numpy as np
from refine import Model, folder, load, run
m=Model(folder)
mask=np.ones(m.want.size,dtype=bool)
label=sys.argv[1]
need=17 if label=='range' else 0
omit='upper' if need else label
mask[6+['point','lower','upper'].index(omit)]=False
c=load(m,folder/(('fit_' if need else 'miss_')+omit+'.csv'))
for seed in range(822,831):
    err,d=run(m,c,seed,mask,700,need)
    print(seed,err,flush=True)
    c=d
    if err<=1:
        m.save(c,'fit_'+label)
        break
else:
    m.save(c,'near_'+label)
