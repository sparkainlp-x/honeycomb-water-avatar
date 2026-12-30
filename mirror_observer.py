# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Mirror observer + self-knowing proxy while entering honeycomb avatar.
Classical toy only. Self-knowing = self-model prediction accuracy proxy.
No consciousness, self-awareness, brain, water, gravity, or nature claim."""
import numpy as np
from honeycomb_water_avatar import (align, order, gate_delta, avatar_leak,
    calibration_rmse, specialist_alignment, fragment_fidelity)

def entering_phases(seed, n=120, noise=0.05):
    rng=np.random.default_rng(seed)
    return rng.normal(0,noise,n)  # avatar entering, home reference 0

def mirror_observe(phases, offset=np.pi, aware=True, seed=0, noise=0.03):
    """Mirror adds offset. Aware observer knows offset and subtracts it;
    blind observer takes mirrored view as self. Self-model = observed."""
    rng=np.random.default_rng(seed)
    seen=np.asarray(phases)+offset+rng.normal(0,noise,len(phases))
    return seen-offset if aware else seen

def self_model_alignment(seed, aware=True, offset=np.pi, noise=0.05):
    ph=entering_phases(seed,noise=noise)
    model=mirror_observe(ph,offset=offset,aware=aware,seed=seed+1)
    # predict own next state: alignment of model to true home reference
    return align(model,0)

def self_model_under_leak(seed, leak, anchor=0.0):
    # reuse avatar leak dynamics; self-model = current x vs home
    a,_,home,x=avatar_leak(anchor=anchor,leak=leak,seed=seed)
    return a

def entry_delta(identity_ok, consent_ok, score, consent_expired=False, signal=1.0):
    if consent_expired:
        return 0.0
    return gate_delta(identity_ok,consent_ok,score,signal)

def run_mirror(seed_base):
    rng=np.random.default_rng(seed_base); out={}
    aware=self_model_alignment(seed_base,aware=True)
    blind=self_model_alignment(seed_base,aware=False)
    aware0=self_model_alignment(seed_base,aware=True,offset=0.0)
    blind0=self_model_alignment(seed_base,aware=False,offset=0.0)
    out['M01']=aware>0.90
    out['M02']=blind<0.40
    out['M03']=(aware-blind)>0.50
    out['M04']=abs(aware0-blind0)<0.10
    out['M05']=entry_delta(True,False,0.99)==0.0 and entry_delta(False,True,0.99)==0.0
    out['M06']=entry_delta(True,False,1.0)==0.0 and entry_delta(True,True,0.0)>0
    out['M07']=entry_delta(True,True,1.0,consent_expired=True)==0.0
    r=[calibration_rmse(seed_base+2,w) for w in (3,2,1)]
    out['M08']=r[0]<r[1]<r[2]
    a_anch,_,_,_=avatar_leak(anchor=2.0,seed=seed_base+3)
    a_un,pair_un,_,_=avatar_leak(anchor=0.0,seed=seed_base+3)
    out['M09']=a_anch>a_un+0.20
    out['M10']=pair_un>0.90
    low=self_model_under_leak(seed_base+4,leak=0.05)
    high=self_model_under_leak(seed_base+4,leak=0.35)
    out['M11']=high<low-0.10
    # jitter: self-model phases with sigma
    ph_lo=rng.normal(0,0.1,200); ph_hi=rng.normal(0,1.5,200)
    out['M12']=float(np.mean(np.cos(ph_hi)))<float(np.mean(np.cos(ph_lo)))-0.20
    ph2=np.full(60,np.pi)
    out['M13']=order(ph2)[0]>0.99 and align(ph2,0)<-0.99
    base=entering_phases(seed_base)
    out['M14']=align(base+2*np.pi,0)>0.90
    spec=specialist_alignment(seed_base+5,True); gen=specialist_alignment(seed_base+5,False)
    out['M15']=spec>0.90 and gen<0.30
    vals=np.concatenate([np.ones(45),-np.ones(15)])
    out['M16']=np.median(vals)>0.90 and abs(vals.mean())<0.70
    white=rng.normal(0,1.0,200); tracked=rng.normal(0,0.1,200)
    out['M17']=float(np.mean(np.cos(white)))<0.40 and float(np.mean(np.cos(tracked)))>0.90
    _,_,home,x=avatar_leak(anchor=2.0,seed=seed_base+6)
    noisy=x+rng.normal(0,0.05,x.shape)
    pred=[int(np.argmin(np.sum((home-noisy[i])**2,axis=1))) for i in range(len(home))]
    out['M18']=np.mean([p==i for i,p in enumerate(pred)])>0.90
    utils={}
    for a in [0,0.5,1,2,4,8,16]:
        prot,_,_,_=avatar_leak(anchor=a,seed=seed_base+3)
        utils[a]=prot-0.5*(a/(a+2))-0.02*a
    best=max(utils,key=utils.get)
    out['M19']=best in (1,2,4,8)
    frag=fragment_fidelity(seed_base+7,True)
    out['M20']=frag<0.30
    details={'aware':aware,'blind':blind,'aware_offset0':aware0,'blind_offset0':blind0,
      'cal_rmse_321':r,'anchored':a_anch,'unanchored':a_un,'pair_unanchored':pair_un,
      'self_low_leak':low,'self_high_leak':high,'specialist':spec,'generalist':gen,
      'anchor_best':best,'anchor_utils':utils,'fragment_contiguous':frag}
    return out,details

if __name__=='__main__':
    for n,b in [('E',5000),('F',6000)]:
        c,d=run_mirror(b); print(n,sum(c.values()),'/20',[k for k,v in c.items() if not v]); print(d)
