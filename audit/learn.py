import numpy as np, pandas as pd, joblib, time, sklearn, sys
from pathlib import Path
from phase4 import configs,panel
from ml.temporal_config_v03 import FROZEN_RF_PARAMS
from sklearn.ensemble import RandomForestClassifier
from time import perf_counter

def read(c):
    path=Path('cache/'+c['config_id']+'.pkl')
    while not path.exists(): time.sleep(2)
    for attempt in range(10):
        try: return pd.read_pickle(path)
        except Exception:
            if attempt==9: raise
            time.sleep(1)

if __name__=='__main__':
    print(sys.version,np.__version__,pd.__version__,sklearn.__version__,flush=True)
    train=[]
    for c in configs.design():
        if c['set']!='TRAIN': continue
        d=read(c)
        train.append(panel.stride_rows(d[d.split=='train'],5))
    df=pd.concat(train,ignore_index=True)
    print('training',len(df),df.trajectory_id.nunique(),flush=True)
    assert len(df)==560348
    forest=RandomForestClassifier(**FROZEN_RF_PARAMS,random_state=20260817,n_jobs=6)
    X=df[panel.FEATURES_D].to_numpy(np.float32)
    start=perf_counter()
    forest.fit(X,df.future_stall_5s.to_numpy())
    print('fit wall seconds',perf_counter()-start,flush=True)
    forest.n_jobs=1
    joblib.dump(forest,'cache/model.bin')
    print('bytes',Path('cache/model.bin').stat().st_size,'nodes',sum(t.tree_.node_count for t in forest.estimators_),flush=True)
    for c in configs.design():
        d=read(c)
        if c['set']=='TRAIN': d=d[d.split!='train']
        pred=forest.predict_proba(d[panel.FEATURES_D].to_numpy(np.float32))[:,1]
        np.save('cache/'+c['config_id']+'.npy',pred)
        print(c['config_id'],len(pred),flush=True)
