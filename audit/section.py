"""External section checks. No calibration or finite-wing conversion."""
from aeroguard.aerodynamics import lift_coefficient
from aeroguard.aircraft import Aircraft
from aeroguard_dataset.events import resolve_stall_boundary
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from pathlib import Path

a=Aircraft()
cl=lambda x: lift_coefficient(np.deg2rad(x),a)
z=brentq(cl,-5,-.1)
peak=resolve_stall_boundary(a)
slope=np.polyfit(np.deg2rad(np.arange(-4,9,2)),cl(np.arange(-4,9,2)),1)[0]
print("Table 3 AIAA 2018-1277: model, reference, difference")
for name,m,v in [('peak',peak.cl_max,1.61),('slope per rad',slope,6.),('zero deg',z,-2.)]:
    print(name,m,v,m-v)
print('model peak degrees',np.rad2deg(peak.alpha_at_cl_peak))
d=pd.read_csv(Path(__file__).with_name('section.csv'))
for series,g in d.groupby('series'):
    x=g.alpha_deg.to_numpy()
    y=g.cl_section.to_numpy()
    diff=cl(x)-y
    i=np.argmax(y)
    print(series,'N',len(x),'sampled peak, angle',y[i],x[i],'bias',diff.mean(),'RMSE',np.mean(diff**2)**.5)
    for mask in (x<=8,x>=12):
        print(' n',mask.sum(),'MAE',np.abs(diff[mask]).mean())
    if series.startswith('WSU'):
        lower=np.minimum(cl(x-.2),cl(x+.2))
        upper=np.maximum(cl(x-.2),cl(x+.2))
        upper[np.abs(x-np.rad2deg(peak.alpha_at_cl_peak))<=.2]=peak.cl_max
        print('above upper reading at 14 deg even with digitization allowance',float(lower[x==14][0]-y[x==14][0]-.025))
# Conditional physical scale check, C172R Fig 5-3. Sea-level standard, 1g.
for mass,area in [(a.mass,a.wing_area),(2450*.45359237,174*.3048**2)]:
    knots=np.sqrt(2*mass*9.81/(1.225*area*peak.cl_max))*3600/1852
    print('kg, m^2, kt',mass,area,knots,'percent differences vs rear/forward',100*(knots/np.array([51,52])-1))
