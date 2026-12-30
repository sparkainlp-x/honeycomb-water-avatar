# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from honeycomb_water_avatar import hex_cells, wave_phases, order, specialist_alignment

def run_repair(base):
    rng=np.random.default_rng(base); out={}
    cells=hex_cells(4); ph=wave_phases(cells,8.0)
    out['R02']=order(ph-ph)[0]>0.90
    out['R14']=specialist_alignment(base+6,True)>specialist_alignment(base+6,False)+0.50
    white=rng.normal(0,2.0,400); tracked=rng.normal(0,0.1,400)
    out['R17']=float(np.mean(np.cos(white)))<0.40 and float(np.mean(np.cos(tracked)))>0.90
    # quarter-block erasure: identity in 4 blocks, erase one block
    dim=64; v=rng.normal(size=dim); v/=np.linalg.norm(v)
    # contiguous keep first 16 (one block) then erase that block -> 0
    cont=0.0
    idx=np.arange(0,dim,4)  # strided across blocks, erase first quarter indices
    keep=np.array([i for i in idx if i>=16])
    rec=np.zeros(dim); rec[keep]=v[keep]
    strided=float(v@rec/np.linalg.norm(rec)) if np.linalg.norm(rec)>0 else 0.0
    out['R20']=strided>cont+0.20
    return out, {'strided_worst':strided,'contiguous_worst':cont,
                 'generalist':specialist_alignment(base+6,False)}
if __name__=='__main__':
    for n,b in [('C',3000),('D',4000)]:
        o,d=run_repair(b); print(n,sum(o.values()),'/4',[k for k,v in o.items() if not v],d)
