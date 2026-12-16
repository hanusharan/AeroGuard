from phase4 import sim, panel, configs
from multiprocessing import Pool
import pandas as pd

def generate(item):
    i,c=item
    f,m,e=sim.generate_config(c,i,20261015)
    d=panel.build_usable_panel(f)
    m=m.set_index("trajectory_id")
    for k in ("split","time_of_first_stall"):
        d[k]=d.trajectory_id.map(m[k])
    name=c['config_id']
    d.to_pickle("cache/"+name+".pkl")
    print(name,len(d),flush=True)

if __name__=="__main__":
    with Pool(8) as pool:
        pool.map(generate,enumerate(configs.design()),chunksize=1)
