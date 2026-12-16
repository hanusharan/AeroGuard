import pandas as pd, numpy as np
from sklearn.metrics import average_precision_score as ap
from phase4 import configs
from pathlib import Path
from time import sleep

methods=['angle','linear','held','forest']
expected={'SEEN':597794,'IDH':1318736,'OOD':1901346,'C00':320415}
def load(c):
    path='cache/'+c['config_id']
    d=pd.read_pickle(path+'.pkl')
    if c['set']=='TRAIN': d=d[d.split!='train']
    d=d[['trajectory_id','time','time_of_first_stall','split','alpha','future_stall_5s']].copy()
    d['angle']=d.alpha.abs()
    with np.load(path+'.npz') as a:
        for k in ('held','linear'): d[k]=a[k]
    d['forest']=np.load(path+'.npy')
    return d

def stats(d):
    dt=d.time_of_first_stall-d.time
    pre=dt.isna()|(dt>0)
    common=pre&np.isfinite(d.held)
    a=d[common].copy()
    a['lead']=dt[common].fillna(np.inf)
    a['y']=a.lead<=5+1e-9
    return a,int(pre.sum()),int((~np.isfinite(d.held)).sum())

def prepare(a):
    ids=pd.factorize(a.trajectory_id)[0]
    breaks=np.r_[True,(np.diff(ids)!=0)|(np.diff(a.time)>.010001)]
    y=a.y.to_numpy()
    lead=np.where(y,a.lead.to_numpy(),0.)
    eligible=np.bincount(ids,weights=y)>0
    hours=np.bincount(ids)*.01/3600
    return ids,breaks,y,lead,eligible,hours

def evaluate(s,t,p):
    ids,br,y,lead,eligible,hours=p
    warn=s>t
    starts=warn & (br | ~np.r_[False,warn[:-1]])
    false=np.bincount(ids,weights=starts & ~y)
    best=np.zeros(len(hours))
    np.maximum.at(best,ids,lead*warn)
    return np.column_stack([eligible,best>0,best,false,hours]),warn.mean()

def select(s,p):
    ids,br,y,lead,eligible,hours=p
    ts=np.r_[-np.inf,np.unique(np.quantile(s,np.linspace(0,1,1001)))]
    prev=np.where(br,-np.inf,np.r_[-np.inf,s[:-1]])
    rising=(s>prev)&~y
    starts=np.searchsorted(np.sort(prev[rising]),ts,'right')-np.searchsorted(np.sort(s[rising]),ts,'right')
    rates=starts/hours.sum()
    best=np.full(len(hours),-np.inf)
    np.maximum.at(best,ids[y],s[y])
    recalled=eligible.sum()-np.searchsorted(np.sort(best[eligible]),ts,'right')
    _,_,t=max((n,-r,t) for n,r,t in zip(recalled,rates,ts) if r<=30)
    tab,_=evaluate(s,t,p)
    assert tab[:,3].sum()/hours.sum()<=30+1e-7 and tab[:,1].sum()==recalled[ts==t][0]
    return t

def estimates(x):
    n,w,l,f,h=x.T
    return np.column_stack([w/n,l/n,f/h])

def main():
    groups={}
    for c in configs.design():
        k=c['set']
        groups.setdefault(k,[]).append(c)
    thresholds={}
    rows=[]; intervals=[]; checks=[]; detail=[]
    for name in ('VAL','SEEN','IDH','OOD','C00'):
        pieces=[]
        for c in groups['TRAIN' if name in ('VAL','SEEN') else name]:
            d=load(c)
            if name in ('VAL','SEEN'): d=d[d.split==('val' if name=='VAL' else 'test')]
            pieces.append(d)
            a,n,bad=stats(d)
            detail.append([name,c['config_id'],len(d),n,len(a),bad,int(a.y.sum())]+[ap(a.y,a[k]) if a.y.nunique()==2 else np.nan for k in methods])
        d=pd.concat(pieces,ignore_index=True)
        del pieces
        if name!='VAL': assert len(d)==expected[name]
        a,n,bad=stats(d)
        p=prepare(a)
        checks.append([name,len(d),ap(d.future_stall_5s,d.forest),bad,n,len(a),a.y.sum(),a.y.mean(),len(p[-1])])
        print('check',checks[-1],flush=True)
        rng=np.random.default_rng(20261218)
        weights=rng.multinomial(len(p[-1]),np.full(len(p[-1]),1/len(p[-1])),size=2000)
        reps={}
        for k in methods:
            s=a[k].to_numpy()
            if name=='VAL': thresholds[k]=select(s,p)
            tab,duty=evaluate(s,thresholds[k],p)
            e=estimates(tab.sum(0,keepdims=True))[0]
            rows.append([name,k,thresholds[k],ap(a.y,s),*tab.sum(0),*e,duty])
            reps[k]=estimates(weights@tab)
        for k in methods[:-1]:
            delta=reps['forest']-reps[k]
            diff=np.array(rows[-1][-4:-1])-np.array(rows[-4+methods.index(k)][-4:-1])
            for j,m in enumerate(['recall','lead','rate']):
                intervals.append([name,k,m,diff[j],*np.quantile(delta[:,j],[.025,.975])])
    for file,data,cols in [
        ('metrics',rows,'group method threshold AP eligible warned total_lead false hours recall lead rate duty'),
        ('paired',intervals,'group baseline metric forest_minus_baseline low high'),
        ('counts',checks,'group full_rows historical_target_AP invalid_held_all pre usable positives prevalence trajectories'),
        ('config',detail,'group configuration full pre usable invalid_held_all positives angle_AP linear_AP held_AP forest_AP')]:
        pd.DataFrame(data,columns=cols.split()).to_csv('audit/'+file+'.csv',index=False)

if __name__=='__main__': main()
