"""Reconstruct common-row statistics without the threshold sweep implementation."""
from audit.compare import load,methods
from phase4 import configs
from sklearn.metrics import average_precision_score as ap
import pandas as pd, numpy as np
from pathlib import Path
p=Path('audit')
m=pd.read_csv(p/'metrics.csv',float_precision='round_trip')
summary=[]
for group in ['VAL','SEEN','IDH','OOD','C00']:
    target='TRAIN' if group in ('SEEN','VAL') else group
    d=pd.concat([load(c) for c in configs.design() if c['set']==target],ignore_index=True)
    if target=='TRAIN': d=d[d.split==('val' if group=='VAL' else 'test')]
    d=d[(d.time<d.time_of_first_stall)|d.time_of_first_stall.isna()].copy()
    d['lead']=d.time_of_first_stall-d.time
    d['positive']=d.lead.le(5+1e-9)
    invalid=d.held.isna()
    full=ap(d.positive,d.forest)
    removed=int(d.positive[invalid].sum())
    eligible=d[d.positive].trajectory_id.nunique()
    d=d[~invalid].copy()
    common=ap(d.positive,d.forest)
    summary.append([group,invalid.sum(),removed,eligible,d[d.positive].trajectory_id.nunique(),full,common,common-full])
    reset=d.trajectory_id.ne(d.trajectory_id.shift())|d.time.diff().gt(.010001)
    for k in methods:
        r=m[(m.group==group)&(m.method==k)].iloc[0]
        on=d[k]>r.threshold
        starts=on&(reset|~on.shift(fill_value=False))
        hit=d[d.positive&on].groupby('trajectory_id').lead.max()
        assert len(hit)==r.warned and np.isclose(hit.sum(),r.total_lead)
        assert (starts&~d.positive).sum()==r.false
        assert np.isclose(r.duty,on.mean()) and np.isclose(r.hours,len(d)/360000)
        assert np.isclose(ap(d.positive,d[k]),r.AP)
    print(group,'checked',flush=True)
pd.DataFrame(summary,columns='group excluded excluded_positive eligible_before eligible_after forest_AP_before forest_AP_after delta'.split()).to_csv(p/'exclusions.csv',index=False)
