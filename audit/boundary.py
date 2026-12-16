"""D0 C00 outcome sensitivity only. Never modifies the generator or fits a model."""
from pathlib import Path
import numpy as np
import pandas as pd
from phase4 import sim, configs, panel
from aeroguard.aircraft import Aircraft
from aeroguard.aerodynamics import lift_coefficient
from aeroguard_dataset.events import resolve_stall_boundary
from sklearn.metrics import average_precision_score

def main():
    a=Aircraft()
    original=resolve_stall_boundary(a).alpha_at_cl_peak
    print("default peak deg",np.rad2deg(original))
    for angle in [12.4,14,14.4,16,16.4,18,20]:
        al=np.deg2rad(angle)
        print(angle,round(lift_coefficient(al,a),5),bool(al>original))
    frames,meta,_=sim.generate_config(configs.design()[0],0,20261015)
    d=panel.build_usable_panel(frames)
    cached=pd.read_pickle('cache/C00.pkl')
    pd.testing.assert_frame_equal(d,cached[d.columns])
    scores=np.load('cache/C00.npy')
    assert len(frames)==300 and len(d)==len(scores)==320415
    dates={}
    for f in frames:
        alpha=np.abs(f.alpha.to_numpy())
        dates[f.trajectory_id.iloc[0]]=[f.time.iloc[np.argmax(alpha>b)] if np.any(alpha>b) else np.inf
                                       for b in (original,np.deg2rad(14),np.deg2rad(14.4),np.deg2rad(16))]
    first=pd.DataFrame.from_dict(dates,orient='index',columns=['original','14','14.4','16'])
    assert np.allclose(first.original,meta.set_index('trajectory_id').time_of_first_stall.reindex(first.index).fillna(np.inf))
    lead=first.loc[d.trajectory_id].to_numpy()-d.time.to_numpy()[:,None]
    keep=(lead>0).all(axis=1)
    labels=lead<=5+1e-9
    print('common rows',keep.sum())
    table=[]
    for i,k in enumerate(first):
        both=np.isfinite(first.original)&np.isfinite(first[k])
        y=labels[keep,i]
        table.append([k,int(np.isfinite(first[k]).sum()),int((np.isfinite(first[k])&~np.isfinite(first.original)).sum()),
                      (first.original[both]-first[k][both]).median(),int(y.sum()),int((y!=labels[keep,0]).sum()),
                      average_precision_score(y,scores[keep])])
    out=pd.DataFrame(table,columns='boundary_deg crossings additional median_advance_s positive_rows changed_rows AP'.split())
    print(out.to_string(index=False))
    out.to_csv(Path(__file__).with_name('boundary.csv'),index=False)
if __name__=='__main__': main()
