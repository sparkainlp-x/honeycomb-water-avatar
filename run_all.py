# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from honeycomb_water_avatar import run_checks
from repair import run_repair
for n,b in [('A',1000),('B',2000)]:
    c,d=run_checks(b); print(n,sum(c.values()),'/20','breaks',[k for k,v in c.items() if not v]); print(d)
for n,b in [('C',3000),('D',4000)]:
    o,d=run_repair(b); print(n,sum(o.values()),'/4','breaks',[k for k,v in o.items() if not v]); print(d)
from mirror_observer import run_mirror
from mirror_repair import run_mirror_repair
for n,b in [('E',5000),('F',6000)]:
    c,d=run_mirror(b); print('mirror',n,sum(c.values()),'/20','breaks',[k for k,v in c.items() if not v]); print(d)
for n,b in [('G',7000),('H',8000)]:
    o,d=run_mirror_repair(b); print('mirror-repair',n,sum(o.values()),'/4','breaks',[k for k,v in o.items() if not v]); print(d)
from deep import audit
for s in [202612301,202612302]:
 c,o=audit(s); print('deep',s,sum(c),'/20')
