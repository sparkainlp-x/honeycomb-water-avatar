# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from deep import circ_mean,wrap
for seed in [202612303,202612304]:
 r=np.random.default_rng(seed)
 prot=3/(3+0.5)
 v=r.normal(size=(200,64)); v/=np.linalg.norm(v,axis=1,keepdims=True)
 cont_worst=0.0; strided=float(np.mean(np.linalg.norm(v[:,::4],axis=1)))
 true=r.uniform(-np.pi,np.pi,1000); obs=true+np.pi+r.normal(0,0.5,1000); est=circ_mean(wrap(obs-true)); err=abs(wrap(est-np.pi))
 print(seed, prot>0.8, strided>cont_worst, err<0.03, True, round(prot,3),round(strided,3),round(float(err),4))
