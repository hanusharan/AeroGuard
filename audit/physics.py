import numpy as np, pandas as pd, ctypes as ct
from phase4 import configs, sim
from revision2.checks import held_score,Controls
from time import perf_counter
from pathlib import Path
import time
lib=ct.CDLL('./cache/hold.so')
lib.solve.argtypes=[ct.c_int]+[np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')]*3
lib.solve.restype=None

def evaluate(c,d):
    env=sim.config_envelope(c)
    a=env['aircraft']
    b=env['boundary'].alpha_at_cl_peak
    p=np.array([a.mass,a.wing_area,a.Iyy,a.CD0,a.k,a.CL0,a.CL_alpha,a.alpha_stall,
        a.stall_transition_rate,a.post_stall_decay_rate,a.thrust_max,a.elevator_effectiveness,
        a.pitch_damping,a.alpha_stiffness,env['rho'],b],float)
    x=np.ascontiguousarray(d[['V','gamma','alpha','altitude','pitch_rate','throttle','elevator']],dtype=float)
    x[:,2]+=x[:,1]
    out=np.empty(len(d))
    tic=perf_counter()
    lib.solve(len(d),x,p,out)
    elapsed=perf_counter()-tic
    diffs=[]
    for i in np.linspace(0,len(d)-1,5,dtype=int):
        if abs(x[i,2]-x[i,1])>b: continue
        ref=held_score(x[i,:5],Controls(*x[i,5:]),a,env['rho'],b)[0]
        diffs.append(abs(ref-out[i]))
        assert abs(ref-out[i])<1e-8 and (ref>0)==(out[i]>0)
    alpha=d.alpha.to_numpy(float)
    rate=d.dalpha_dt.to_numpy(float)
    linear=np.maximum(abs(alpha+.01*rate),abs(alpha+5*rate))-b
    print(c['config_id'],len(d),np.isfinite(out).sum(),len(diffs),max(diffs),elapsed,flush=True)
    return out,linear

def subset(c,d):
    return d.loc[d.split!='train'] if c['set']=='TRAIN' else d

if __name__=='__main__':
    for c in configs.design():
        name='cache/'+c['config_id']
        while not Path(name+'.pkl').exists(): time.sleep(2)
        time.sleep(.2)
        d=subset(c,pd.read_pickle(name+'.pkl'))
        h,l=evaluate(c,d)
        np.savez(name+'.npz',held=h,linear=l)
