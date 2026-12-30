# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..'))
from mirror_observer import *
from mirror_repair import run_mirror_repair
def test_aware_blind():
    assert self_model_alignment(5000,True)>0.9 and self_model_alignment(5000,False)<0.4
def test_no_magic_offset0():
    assert abs(self_model_alignment(5000,True,offset=0)-self_model_alignment(5000,False,offset=0))<0.1
def test_entry_gate():
    assert entry_delta(True,False,1.0)==0.0 and entry_delta(True,True,0.0)>0
    assert entry_delta(True,True,1.0,consent_expired=True)==0.0
def test_mirror_run():
    o,_=run_mirror(5000); assert sum(o.values())>=16
def test_mirror_repair():
    o,_=run_mirror_repair(7000); assert sum(o.values())>=3
