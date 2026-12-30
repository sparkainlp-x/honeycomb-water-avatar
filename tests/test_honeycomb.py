# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
from honeycomb_water_avatar import *
from repair import run_repair
def test_hex(): assert len(neighbours((0,0),set(hex_cells(4))))==6
def test_gate(): assert gate_delta(True,False,1.0)==0.0 and gate_delta(True,True,0.0)>0
def test_inverter():
    import numpy as np; b=np.zeros(10); assert align(b+np.pi,0)<-0.9 and align(b+2*np.pi,0)>0.9
def test_anchor():
    a,_,_,_=avatar_leak(anchor=2.0,seed=1); u,p,_,_=avatar_leak(anchor=0.0,seed=1)
    assert a>u+0.2 and p>0.9
def test_repair():
    o,_=run_repair(3000); assert sum(o.values())>=3
