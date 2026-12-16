import numpy as np, pandas as pd
from audit.compare import prepare,select,evaluate
from audit.physics import evaluate as forecast
from phase4 import configs

def thresholds():
    rng=np.random.default_rng(92)
    for n in [15,100]:
        d=pd.DataFrame({'trajectory_id':np.repeat(np.arange(n),500),'time':np.tile(np.arange(500)/100,n)})
        d['lead']=np.repeat(np.where(np.arange(n)%2,7.,np.inf),500)-d.time
        d['y']=d.lead<=5.
        d=d.drop([300,890])
        p=prepare(d)
        scores=rng.choice([0.,.3,.6],len(d))
        scores[d.y]=.9
        t=select(scores,p)
        assert t==.6
        tab,duty=evaluate(scores,t,p)
        assert tab[:,3].sum()==0 and tab[:,1].sum()==n//2
        assert np.allclose(tab[1::2,2],5.)
        tab,_=evaluate(np.ones(len(d)),0,p)
        assert tab[:,3].sum()==n+1
    print('episode, gap, threshold tie, recall and lead tests passed')
if __name__=='__main__':
    thresholds()
