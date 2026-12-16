from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from aeroguard.aircraft import Aircraft
from aeroguard.aerodynamics import lift_coefficient
p=Path(__file__).parent
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'AG16','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#777777','text.color':'#181818'})
df=pd.read_csv(p/'section.csv')
fig,ax=plt.subplots(figsize=(8,4.5),layout='constrained')
x=np.linspace(-4,18,501)
ax.plot(x,lift_coefficient(np.deg2rad(x),Aircraft()),color='#202326',lw=2,label='AeroGuard default')
for name,marker,color in [('WSU_clean','s','#126663'),('WSU_grit','o','#a8421c')]:
    s=df[df.series==name]
    ax.errorbar(s.alpha_deg,s.cl_section,xerr=.20,yerr=.025,label=name.replace('_',' ')+' (approx.)',fmt=marker,color=color,markersize=4,elinewidth=.7,capsize=1.5,mfc='white')
ax.set(xlabel='Angle of attack (degrees)',ylabel='Lift coefficient',xticks=range(-4,19,2))
ax.grid(axis='y',alpha=.25)
ax.legend(frameon=False,loc='upper left')
ax.set_title('Static lift curve and NACA 2412 section readings',loc='left',fontweight='bold',pad=12)
fig.savefig(p/'lift.svg',metadata={'Date':None})
if (p/'metrics.csv').exists():
    df=pd.read_csv(p/'metrics.csv')
    fig,ax=plt.subplots(figsize=(8,4.4),layout='constrained')
    for i,(method,label,color) in enumerate(zip(['angle','linear','held','forest'],['Absolute angle','Constant rate','Held controls','Temporal forest'],['#777777','#b95322','#126663','#16191d'])):
        d=df[(df.method==method)&(df.group!='VAL')]
        ax.bar(np.arange(len(d))+(i-1.5)*.19,d.AP,.175,label=label,color=color)
    ax.set(ylim=(0,1),xticks=range(4),xticklabels=['Seen','Held out','Unfamiliar','Reference'],ylabel='Average precision')
    ax.set_axisbelow(True)
    ax.grid(axis='y',alpha=.25)
    ax.legend(ncol=4,loc='lower center',bbox_to_anchor=(.5,1),frameon=False)
    fig.savefig(p/'ranking.svg',metadata={'Date':None})
