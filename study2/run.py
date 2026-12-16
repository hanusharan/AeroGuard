"""Paired sensitivity study. Execute python -m study2.run from repository root."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score
from revision2.checks import Aircraft,trim_level_flight,resolve_stall_boundary,held_score,Controls
from aeroguard.aerodynamics import lift_coefficient

A=Aircraft()
B=resolve_stall_boundary(A).alpha_at_cl_peak
OUT=Path(__file__).parent
policies=['hold','return','increase','gradual']
methods=['angle','rate','propagate','fixed','mixed']

def rhs(x,u,w,scaled):
    v,g,t,h,q=x
    a=t-g
    cl=lift_coefficient(a,A)
    qs=.5*1.225*v*v*A.wing_area
    thrust=A.thrust_max*w
    r=v/45 if scaled else 1.
    return np.array([(thrust*np.cos(a)-qs*(A.CD0+A.k*cl**2))/A.mass-9.81*np.sin(g),
       (qs*cl+thrust*np.sin(a)-A.mass*9.81*np.cos(g))/(A.mass*v),q,v*np.sin(g),
       (r*r*(A.elevator_effectiveness*u-A.alpha_stiffness*a)-r*A.pitch_damping*q)/A.Iyy])

def integrate(x,control,seconds,dt,scaled):
    peak=np.full(x.shape[1],-np.inf)
    for i in range(round(seconds/dt)):
        t=i*dt
        u,w=control(t+dt/2)
        a=rhs(x,*control(t),scaled)
        b=rhs(x+dt*a/2,u,w,scaled)
        c=rhs(x+dt*b/2,u,w,scaled)
        d=rhs(x+dt*c,*control(t+dt),scaled)
        prev=x[2]-x[1]
        x=x+dt/6*(a+2*b+2*c+d)
        assert np.isfinite(x).all() and x[0].min()>0 and x[3].min()>0
        peak=np.maximum(peak,abs(x[2]-x[1])-B)
    return x,peak,(x[2]-x[1]-prev)/dt

def simulate(X,e,w,delta,ramp,dt,scaled):
    x,early,rate=integrate(X,lambda t:(e+delta*t,w),1,dt,scaled)
    al=x[2]-x[1]
    origin=e+delta
    def future(t):
        z=min(1,t/3)
        return np.concatenate([origin,e,origin+np.deg2rad(3),origin+ramp*z]),np.concatenate([w,w,w,w*(1-.5*z)])
    _,peaks,_=integrate(np.tile(x,(1,4)),future,5,dt,scaled)
    P=peaks.reshape(4,-1).T
    features=np.column_stack([x[0],al,x[1],x[4],x[3],w,origin,rate])
    if not scaled and dt==.01:
        for i in np.flatnonzero(early<=0)[:4]:
            ref=held_score(x[:,i],Controls(w[i],origin[i]),A,1.225,B)[0]
            assert abs(ref-P[i,0])<1e-8
    return early,features,P

def draw(seed):
    rng=np.random.default_rng(seed)
    v=rng.uniform(40,55,900)
    e0,w,e=np.array([trim_level_flight(A,s) for s in v]).T
    X=np.array([v,v*0,e0,1000+0*v,v*0])
    delta=np.deg2rad(rng.uniform(0,7,900))
    ramp=np.deg2rad(rng.uniform(0,5,900))
    mix=rng.integers(3,size=900)
    sims={}
    for scaled in (False,True):
        residual=abs(rhs(X,e,w,scaled)).max()
        print(seed,scaled,'trim max',residual,flush=True)
        assert residual<1e-6
        for dt in (.01,.005):
            sims[scaled,dt]=simulate(X,e,w,delta,ramp,dt,scaled)
    valid=np.logical_and.reduce([s[0]<=0 for s in sims.values()])
    train=valid & (np.arange(900)<600)
    test=valid & ~train
    print('retained',train.sum(),test.sum(),flush=True)
    for scaled in (False,True):
        _,F,P=sims[scaled,.01]
        fine=sims[scaled,.005][2]
        Y=(P>0).astype(int)
        print('step check',scaled,'changed',np.sum((P[valid]>0)!=(fine[valid]>0)),
              'of',P[valid].size,'max peak change rad',abs(P[valid]-fine[valid]).max(),flush=True)
        def predict(y):
            model=RandomForestClassifier(n_estimators=100,min_samples_leaf=3,random_state=seed)
            model.fit(F[train],y[train])
            return model.predict_proba(F[test])[:,1]
        a,r=F[test,1],F[test,-1]
        S=np.column_stack([abs(a),np.maximum(abs(a+.01*r),abs(a+5*r))-B,P[test,0],
                            predict(Y[:,0]),predict(Y[np.arange(900),mix])])
        frame=pd.DataFrame(S,columns=methods)
        frame[policies]=Y[test]
        frame['seed']=seed
        frame['engine']='scaled' if scaled else 'original'
        frame['parent']=np.flatnonzero(test)
        frame['initial_speed']=v[test]
        frame['history_deg']=np.rad2deg(delta[test])
        frame['future_deg']=np.rad2deg(ramp[test])
        yield frame

def ap(y,s):
    return average_precision_score(y,s) if len(np.unique(y))==2 else np.nan

def summarize(df):
    rows=[]
    for engine,g in df.groupby('engine'):
        for seed,d in [('pooled',g),*g.groupby('seed')]:
            for k in policies:
                y=d[k].to_numpy()
                rows.append([engine,seed,k,len(y),y.sum(),*[ap(y,d[m]) for m in methods],
                    *[np.mean((d[m]-y)**2) for m in ['fixed','mixed']]])
        print(engine,'discordant',int((g[policies].nunique(axis=1)>1).sum()),'of',len(g))
    out=pd.DataFrame(rows,columns=['engine','seed','policy','N','crossings',*methods,'fixed_brier','mixed_brier'])
    out.to_csv(OUT/'scores.csv',index=False)
    paired=[]
    for engine,g in df.groupby('engine'):
        rng=np.random.default_rng(20261223)
        groups=list(g.reset_index(drop=True).groupby('seed').indices.values())
        y=g.gradual.to_numpy()
        s=g[['mixed','fixed']].to_numpy()
        def diff(i): return ap(y[i],s[i,0])-ap(y[i],s[i,1])
        reps=np.array([diff(np.concatenate([rng.choice(h,size=len(h)) for h in groups])) for _ in range(2000)])
        paired.append([engine,diff(np.arange(len(y))),*np.nanpercentile(reps,[2.5,97.5]),np.isfinite(reps).sum()])
    pd.DataFrame(paired,columns=['engine','delta','low','high','valid']).to_csv(OUT/'paired.csv',index=False)
    print(paired)
if __name__=='__main__':
    df=pd.concat([d for seed in range(20261220,20261223) for d in draw(seed)],ignore_index=True)
    df.to_csv(OUT/'parents.csv',index=False)
    summarize(df)
