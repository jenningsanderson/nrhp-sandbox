#!/usr/bin/env python3
# 96001050 Victor Point School, Silverton -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/96001050-*.pdf).
# 1889 1st one-room balloon-frame front-gabled 24x32ft facing west, centred gabled vestibule, rock-pier foundation, shiplap, boxed eaves pent hood, tall 4/4 sash, north bank of 7; photos SW/across road
# Match: REASSIGNED 8c75920a 89m2 8.4x10.6m contains 1156 Victor Point across road vs 7.3x9.8m; old f9295f77 named Victor Point Elementary 2179m2 modern school rejected, a862fdfa fragment rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='96001050'; EAVE=4.2; TOTAL=7.4; AZ=180
b=B(REF,wall=(0.88,0.85,0.79),roof=(0.36,0.34,0.31),trim=(0.95,0.93,0.88))
volume(b,4.2,'gable',7.4); band(b,0,0.5,'stone',0.09)
panels(b,3,1,0.2,2.9,w=1.1,doors={0}); panels(b,2,5,1.2,3.6,w=0.95); panels(b,0,2,1.2,3.6,w=0.95)
gablet(b,3,t=0.5,w=2.6,h0=3.0,h=6.2); porch_cols(b,3,width_frac=0.35,h=2.9,depth=1.4,ncols=2)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
