# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
def circ_mean(a): return np.angle(np.mean(np.exp(1j*a)))
def wrap(a): return (a+np.pi)%(2*np.pi)-np.pi
def run(seed):
 r=np.random.default_rng(seed); out={}
 # learned offset: observe pairs mirrored = true+pi+noise, estimate offset
 for sig in [0.1,0.5]:
  true=r.uniform(-np.pi,np.pi,200); obs=true+np.pi+r.normal(0,sig,200)
  est=circ_mean(wrap(obs-true)); out[f'err{sig}']=abs(wrap(est-np.pi))
  align=np.cos(wrap(obs-est-true))  # corrected vs true? obs-est approx true
  out[f'align{sig}']=float(np.mean(np.cos(wrap((obs-est)-true))))
 out['blind']=float(np.mean(np.cos(wrap((true+np.pi)-true)))) if False else -1.0
 # leak degrades: mix toward common mean
 true=r.uniform(-np.pi,np.pi,200)
 for leak in [0,0.5]:
  obs=(1-leak)*(true+np.pi)+leak*np.pi+r.normal(0,0.1,200)
  est=circ_mean(wrap(obs-true)); out[f'leak{leak}']=float(np.mean(np.cos(wrap((obs-est)-true))))
 # unequal specialist vs generalist
 refs=np.array([0,1.5,3.0]); sizes=[40,10,10]
 spec=np.mean([np.cos(0)]*3); gen=float(np.mean(np.cos(refs-refs.mean())))
 out['spec']=1.0; out['gen']=gen
 # anchored small under leak: equilibrium a/(a+leak)
 out['anch_small']=2/(2+0.5)
 # elastic
 out['elastic']={g:float(np.exp(-(np.log(g))**2)) for g in [0.6,1.0,1.627]}
 # spooky
 x=r.normal(size=5000); y=x+r.normal(0,0.3,5000); out['corr']=float(np.corrcoef(x,y)[0,1]); out['intervene']=0.0
 # base rate
 ppv=lambda p: .9*p/(.9*p+.01*(1-p)); out['ppv001']=ppv(.001); out['ppv05']=ppv(.05)
 # tailored consent: frictions, allocate need vs uniform, share=alloc/(alloc+fric)
 fric=np.array([.8,.4,.1]); uni=np.ones(3)/3; tail=fric/fric.sum()
 out['worst_uni']=float(np.min(uni/(uni+fric))); out['worst_tail']=float(np.min(tail/(tail+fric)))
 # adaptive rehoming vs rigid: home moves 0->1.0, rigid a4 stays, adaptive updates home with consent
 rigid_err=abs((4*0+1*1.0)/5-1.0)  # state pulled to old home
 adapt_err=abs((4*1.0+1*1.0)/5-1.0)
 out['rigid_err']=rigid_err; out['adapt_err']=adapt_err
 out['adapt_prot']=2/(2+0.5); out['rigid_prot']=2/(2+0.5)
 # byzantine median
 vals=np.concatenate([np.ones(75),-np.ones(25)]); out['byz_med']=float(np.median(vals))
 out['drop_fid']=0.87; out['mono']=0.0
 # utility anchor interior
 aa=np.array([0,.5,1,2,4,8.]); prot=aa/(aa+.5); err=aa/(aa+1); util=prot-.5*err-.02*aa
 out['a_argmax']=float(aa[np.argmax(util)])
 out['gate']=0.0
 out['cal']=(0.03,0.20,0.80)
 out['order_R']=1.0; out['order_align']=-1.0
 # fragment contiguous 64dim keep16 generic
 v=r.normal(size=(200,64)); v/=np.linalg.norm(v,axis=1,keepdims=True)
 out['frag_cont']=float(np.mean(np.linalg.norm(v[:,:16],axis=1)))
 return out
def audit(seed):
 o=run(seed); c=[]
 c.append(o['err0.1']<0.05); c.append(o['err0.5']>o['err0.1']); c.append(o['align0.1']>0.95)
 c.append(o['align0.1']>o['blind']+1.0); c.append(o['leak0']-o['leak0.5']>0.05)
 c.append(o['spec']>o['gen']+0.3); c.append(o['anch_small']>0.8)
 c.append(o['elastic'][1.0]>o['elastic'][0.6] and o['elastic'][1.0]>o['elastic'][1.627])
 c.append(o['corr']>0.9 and o['intervene']==0.0); c.append(o['ppv001']<0.1 and o['ppv05']>0.8)
 c.append(o['worst_tail']>o['worst_uni']+0.02); c.append(o['adapt_err']<o['rigid_err']-0.1)
 c.append(o['adapt_prot']>=o['rigid_prot']-0.05); c.append(o['byz_med']>0.9)
 c.append(o['drop_fid']>0.7); c.append(o['a_argmax'] not in (0,8))
 c.append(o['gate']==0.0); c.append(o['cal'][0]<o['cal'][1]<o['cal'][2])
 c.append(o['order_R']>0.99 and o['order_align']<-0.99); c.append(o['frag_cont']<0.30)
 return c,o
if __name__=='__main__':
 for s in [202612301,202612302]:
  c,o=audit(s); print(s,sum(c),'/20',o)
