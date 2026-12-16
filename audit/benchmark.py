"""Single-thread scoring benchmark. Inputs are already engineered."""
from time import perf_counter
import os, gc, tracemalloc
import joblib,numpy as np,pandas as pd
from phase4 import configs,panel,sim
from audit.physics import lib
from revision2.checks import held_score, Controls

def bench(label,fun,n,repeat,loops):
    fun()
    times=[]
    for _ in range(repeat):
        t=perf_counter()
        for j in range(loops): fun()
        times.append((perf_counter()-t)/loops/n*1e6)
    tracemalloc.start()
    result=fun()
    peak=tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    print(label,n,repeat,*np.percentile(times,[25,50,75]),peak,flush=True)

def main():
    assert os.environ['OMP_NUM_THREADS']=='1'
    model=joblib.load('cache/model.bin')
    model.n_jobs=1
    d=pd.read_pickle('cache/C00.pkl')
    d=d[d.time_of_first_stall.isna()|(d.time<d.time_of_first_stall)].sample(n=2048,random_state=20261216)
    a=sim.config_envelope(configs.design()[0])
    ac=a['aircraft']
    b=a['boundary'].alpha_at_cl_peak
    p=np.array([ac.mass,ac.wing_area,ac.Iyy,ac.CD0,ac.k,ac.CL0,ac.CL_alpha,ac.alpha_stall,
        ac.stall_transition_rate,ac.post_stall_decay_rate,ac.thrust_max,ac.elevator_effectiveness,
        ac.pitch_damping,ac.alpha_stiffness,a['rho'],b],float)
    print('method rows repeats q25 median q75 (microseconds/row) peak_traced_bytes_per_call')
    for n in (1,2048):
        f=d.iloc[:n]
        alpha=f.alpha.to_numpy(float)
        rate=f.dalpha_dt.to_numpy(float)
        X=np.ascontiguousarray(f[panel.FEATURES_D],dtype=np.float32)
        z=np.ascontiguousarray(f[['V','gamma','alpha','altitude','pitch_rate','throttle','elevator']],dtype=float)
        z[:,2]+=z[:,1]
        def hold():
            out=np.empty(n)
            lib.solve(n,z,p,out)
            return out
        bench('angle',lambda:abs(alpha),n,11,1000)
        bench('linear',lambda:np.maximum(abs(alpha+.01*rate),abs(alpha+5*rate))-b,n,11,500)
        bench('forest',lambda:model.predict_proba(X)[:,1],n,11,1)
        bench('compiled_hold',hold,n,7,1)
        if n==1:
            bench('python_hold',lambda:held_score(z[0,:5],Controls(*z[0,5:]),ac,a['rho'],b),1,7,1)
if __name__=='__main__': main()
