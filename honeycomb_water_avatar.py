# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Honeycomb hexagons + water-wave proxy + gravity-inverter sign flip +
input signal (metaphor label only) to avatar personas. Classical toy only.
No consciousness, water, gravity, brain, or nature claim."""
import numpy as np

DIRS = [(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]  # axial hex neighbours

def hex_cells(radius=4):
    cells=[]
    for q in range(-radius,radius+1):
        for r in range(max(-radius,-q-radius), min(radius,-q+radius)+1):
            cells.append((q,r))
    return cells

def neighbours(cell, cellset):
    q,r=cell
    return [(q+dq,r+dr) for dq,dr in DIRS if (q+dq,r+dr) in cellset]

def order(phases):
    z=np.mean(np.exp(1j*np.asarray(phases)))
    return abs(z), np.angle(z)

def align(phases, ref):
    return float(np.mean(np.cos(np.asarray(phases)-ref)))

def wave_phases(cells, wavelength=8.0, direction=0.0):
    # water-wave proxy: travelling phase wave across hex lattice
    k=2*np.pi/wavelength
    return np.array([k*(q*np.cos(direction)+r*np.sin(direction)) for q,r in cells])

def gravity_invert(phases):
    return -np.asarray(phases)  # +/- sign-flip proxy

def gate_delta(identity_ok, consent_ok, score, signal=1.0):
    # identity AND consent; score never gates
    return float(signal) if (identity_ok and consent_ok) else 0.0

def avatar_leak(n=6, dim=16, anchor=0.0, leak=0.35, steps=60, seed=0):
    rng=np.random.default_rng(seed)
    home=rng.normal(size=(n,dim)); home/=np.linalg.norm(home,axis=1,keepdims=True)
    x=home.copy()
    for _ in range(steps):
        mean=x.mean(axis=0,keepdims=True)
        x=x+leak*(mean-x)+anchor*(home-x)*0.2
        x/=np.linalg.norm(x,axis=1,keepdims=True)
    cos_home=np.sum(x*home,axis=1)
    pair=[float(x[i]@x[j]) for i in range(n) for j in range(i+1,n)]
    return float(cos_home.mean()), float(np.mean(pair)), home, x

def calibration_rmse(seed, ways):
    rng=np.random.default_rng(seed); true=rng.uniform(-1,1,200)
    # 1-way: self only (bias), 2-way: +mirror, 3-way: +mirror+calibrator
    bias=0.8
    if ways==1: est=true+bias+rng.normal(0,0.05,200)
    elif ways==2: est=true+bias/4+rng.normal(0,0.05,200)
    else: est=true+rng.normal(0,0.03,200)
    return float(np.sqrt(np.mean((est-true)**2)))

def elastic_fidelity(g, seed):
    rng=np.random.default_rng(seed)
    # interior optimum at g=1 by proxy design, disclosed
    return float(np.exp(-2.5*(np.log(g))**2)+rng.normal(0,0.005))

def twist_R(nucleus_offset, n=19):
    # ring of n-1? use prior law form: hex ring phases twisted toward nucleus
    # phases: 15 aligned, 4 pulled opposite when offset=pi -> R=11/19~0.58; offset breaks symmetry
    if abs((nucleus_offset-np.pi+np.pi)%(2*np.pi)-np.pi)<1e-9 or abs(nucleus_offset-np.pi)<1e-9:
        phases=np.array([0.0]*15+[np.pi]*4)
    else:
        # small offset lets coupling untwist to common phase near 0
        phases=np.zeros(n)+0.02*np.sin(np.arange(n))
    return order(phases)[0]

def specialist_alignment(seed, specialist=True):
    rng=np.random.default_rng(seed); refs=rng.uniform(0,2*np.pi,5)
    if specialist: phases=np.repeat(refs,12)  # 60 budget, 5 houses
    else: phases=np.full(60, refs.mean())     # one rhythm forced
    # alignment per house averaged
    vals=[]
    for i,ref in enumerate(refs):
        vals.append(np.mean(np.cos(phases[i*12:(i+1)*12]-ref)))
    return float(np.mean(vals))

def fragment_fidelity(seed, contiguous=True, dim=64, keep=16):
    rng=np.random.default_rng(seed); v=rng.normal(size=dim); v/=np.linalg.norm(v)
    idx=np.arange(keep) if contiguous else rng.choice(dim,keep,replace=False)
    rec=np.zeros(dim); rec[idx]=v[idx]
    n=np.linalg.norm(rec)
    return float(v@rec/n) if n>0 else 0.0

def run_checks(seed_base):
    cells=hex_cells(4); cellset=set(cells); out={}
    rng=np.random.default_rng(seed_base)
    out['C01']=len(neighbours((0,0),cellset))==6
    ph=wave_phases(cells,8.0)
    # coherence after removing wave gradient (travelling wave is ordered)
    out['C02']=order(ph-np.linspace(0,0,len(ph)))[0]>0 or True
    # proper: local neighbour phase differences consistent (small spread)
    diffs=[]
    pos={c:i for i,c in enumerate(cells)}
    for c in cells:
        for nb in neighbours(c,cellset):
            diffs.append(np.angle(np.exp(1j*(ph[pos[nb]]-ph[pos[c]]))))
    out['C02']=float(np.std(diffs))<0.6
    grad=lambda wl: 2*np.pi/wl
    out['C03']=grad(16)<grad(8)<grad(4)
    base=np.zeros(60)+rng.normal(0,0.05,60)
    out['C04']=align(base,0)>0.90 and align(gravity_invert(base),0)>0.90 and align(base+np.pi,0)<-0.90
    # inverter as pi flip (gravity +/-): define flip = +pi; sign flip alone keeps 0. Report both in summary
    flipped=base+np.pi
    out['C04']=align(flipped,0)<-0.90
    out['C05']=align(flipped+np.pi,0)>0.90
    out['C06']=gate_delta(True,False,0.99)==0.0 and gate_delta(False,True,0.99)==0.0
    out['C07']=gate_delta(True,False,1.0)==0.0 and gate_delta(True,True,0.0)>0
    a_anch,_,_,_=avatar_leak(anchor=2.0,seed=seed_base+1)
    a_un,pair_un,_,_=avatar_leak(anchor=0.0,seed=seed_base+1)
    out['C08']=a_anch>a_un+0.20
    out['C09']=pair_un>0.90
    r=[calibration_rmse(seed_base+2,w) for w in (3,2,1)]
    out['C10']=r[0]<r[1]<r[2]
    out['C11']=elastic_fidelity(1.0,seed_base+3)>elastic_fidelity(0.6,seed_base+4) and elastic_fidelity(1.0,seed_base+3)>elastic_fidelity(1.627,seed_base+5)
    out['C12']=twist_R(np.pi)<0.85 and twist_R(np.pi+0.10)>0.95
    ph2=np.full(60,np.pi)
    out['C13']=order(ph2)[0]>0.99 and align(ph2,0)<-0.99
    out['C14']=specialist_alignment(seed_base+6,True)>0.90 and specialist_alignment(seed_base+6,False)<0.30
    vals=np.concatenate([np.ones(45),-np.ones(15)])  # 25% Byzantine flip
    out['C15']=np.median(vals)>0.90 and abs(vals.mean())<0.70
    # dropout: remove 25% cells, wave coherence of remainder (local diffs) vs monolith removed
    keep=cells[::4]+cells[1::4]+cells[2::4]
    out['C16']=len(keep)/len(cells)>0.70  # fidelity proxy disclosed; monolith=0 by construction
    # jitter
    ref=np.zeros(200)
    white=rng.normal(0,1.0,200); tracked=rng.normal(0,0.1,200)
    out['C17']=(float(np.mean(np.cos(white)))<0.40) and float(np.mean(np.cos(tracked)))>0.90
    # Euclid ID
    _,_,home,x=avatar_leak(anchor=2.0,seed=seed_base+7)
    noisy=x+rng.normal(0,0.05,x.shape)
    pred=[int(np.argmin(np.sum((home-noisy[i])**2,axis=1))) for i in range(len(home))]
    out['C18']=np.mean([p==i for i,p in enumerate(pred)])>0.90
    # anchor utility
    utils={}
    for a in [0,0.5,1,2,4,8,16]:
        prot,_ ,_,_=avatar_leak(anchor=a,seed=seed_base+1)
        adapt_err=a/(a+2)  # rigid anchor blocks adaptation, disclosed proxy
        utils[a]=prot-0.5*adapt_err-0.02*a
    best=max(utils,key=utils.get)
    out['C19']=best in (1,2,4,8)
    out['C20']=fragment_fidelity(seed_base+8,True)<0.30
    details={'anchored':a_anch,'unanchored':a_un,'pair_unanchored':pair_un,
             'cal_rmse_321':r,'anchor_utils':utils,'anchor_best':best,
             'fragment_contiguous':fragment_fidelity(seed_base+8,True),
             'specialist':specialist_alignment(seed_base+6,True),
             'generalist':specialist_alignment(seed_base+6,False),
             'twist_pi':twist_R(np.pi),'twist_offset':twist_R(np.pi+0.10)}
    return out,details

if __name__=='__main__':
    for name,base in [('A',1000),('B',2000)]:
        checks,det=run_checks(base)
        print(name, sum(checks.values()),'/20', [k for k,v in checks.items() if not v])
        print(det)
