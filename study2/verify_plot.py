from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt

p=Path(__file__).parent
d=pd.read_csv(p/'parents.csv',float_precision='round_trip')
s=pd.read_csv(p/'scores.csv')
methods=['angle','rate','propagate','fixed','mixed']
engines=['original','scaled']
assert len(d)==1800 and not d.duplicated(['engine','seed','parent']).any()
assert (d.parent>=600).all() and (d.parent<900).all()
for key in ['initial_speed','history_deg','future_deg']:
    assert d.groupby(['seed','parent'])[key].nunique().max()==1
def ap(y,score):
    counts=y.groupby(score).agg(['sum','size']).sort_index(ascending=False)
    return (counts['sum']*counts['sum'].cumsum()/counts['size'].cumsum()).sum()/y.sum()
for _,r in s.iterrows():
    a=d[d.engine==r.engine]
    if r.seed!='pooled': a=a[a.seed==int(r.seed)]
    y=a[r.policy]
    assert len(y)==r.N and y.sum()==r.crossings
    for m in methods:
        if y.nunique()==1: assert pd.isna(r[m])
        else: assert abs(ap(y,a[m])-r[m])<1e-10
    for m in ['fixed','mixed']:
        assert abs(((y-a[m])**2).mean()-r[m+'_brier'])<1e-10
print('Verified 32 rows of counts, AP and Brier scores.')
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'study2','font.size':10,
 'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False})
fig,axs=plt.subplots(1,2,figsize=(10,3.65),sharey=True,layout='constrained')
for ax,e,title in zip(axs,engines,['Original pitch equation','Speed-dependent pitch equation']):
    g=s[(s.engine==e)&(s.policy=='gradual')]
    a=g[g.seed=='pooled'].iloc[0]
    for i,m in enumerate(methods):
        x=g[g.seed!='pooled'][m]
        ax.plot([min(x),max(x)],[i,i],color='#939799',lw=2)
        ax.scatter(a[m],i,color='#126663' if m in ['fixed','mixed'] else '#24242b',s=40,zorder=3)
        ax.text(1.01,i,format(a[m],'.3f'),va='center')
    ax.set(xlim=(.72,1.07),ylim=(4.6,-.6),xticks=[.75,.8,.85,.9,.95,1],xlabel='Average precision')
    ax.set_yticks(range(5),['Absolute angle','Constant rate','Held controls','Hold-trained forest','Mixed-trained forest'])
    ax.grid(axis='x',alpha=.2)
    ax.set_title(title+'  /  '+str(int(a.crossings))+' of 900 cross',fontsize=11,loc='left')
    ax.tick_params(length=0)
fig.savefig(p/'gradual.svg',metadata={'Date':None})
