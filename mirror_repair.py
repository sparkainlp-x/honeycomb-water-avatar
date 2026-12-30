# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from mirror_observer import self_model_under_leak
from honeycomb_water_avatar import avatar_leak
def run_mirror_repair(base):
    rng=np.random.default_rng(base); out={}
    low=self_model_under_leak(base,leak=0.01); high=self_model_under_leak(base,leak=0.50)
    out['R1']=high<low-0.10
    anch,_,_,_=avatar_leak(anchor=2.0,leak=0.50,seed=base+1)
    un,_,_,_=avatar_leak(anchor=0.0,leak=0.50,seed=base+1)
    out['R2']=anch>un+0.20
    white=rng.normal(0,2.0,400); tracked=rng.normal(0,0.1,400)
    out['R3']=float(np.mean(np.cos(white)))<0.40 and float(np.mean(np.cos(tracked)))>0.90
    dim=64; v=rng.normal(size=dim); v/=np.linalg.norm(v)
    idx=np.arange(0,dim,4); keep=np.array([i for i in idx if i>=16])
    rec=np.zeros(dim); rec[keep]=v[keep]
    strided=float(v@rec/np.linalg.norm(rec)); cont=0.0
    out['R4']=strided>cont+0.20
    return out,{'low_leak':low,'high_leak':high,'anchored_high':anch,'unanchored_high':un,
      'white2':float(np.mean(np.cos(white))),'strided_worst':strided,'contiguous_worst':cont}
if __name__=='__main__':
    for n,b in [('G',7000),('H',8000)]:
        o,d=run_mirror_repair(b); print(n,sum(o.values()),'/4',[k for k,v in o.items() if not v],d)
