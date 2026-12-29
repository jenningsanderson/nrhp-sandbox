#!/usr/bin/env python3
# 88001115 Lucas and Rose Houses, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/88001115-*.pdf).
# Mirror-image pair 2.5st tri-gabled ell Queen Anne, wrap verandas, weatherboard, shingle gables, oriel, shed dormer; photos E/N elevations 59 Sixth
# Match: PAIR: f3635a16 contains 59 6th 143m2 + 8e18be63 contains 77 6th 227m2; old eacb0fb7 55m2 fragment (65 6th) rejected. GERS=59 polygon, 77 GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='88001115'; EAVE=6.2; TOTAL=9.8; AZ=80
b=B(REF,wall=(0.82,0.78,0.70),roof=(0.36,0.33,0.30),trim=(0.93,0.90,0.84))
for i in (0,1):
 b.set_poly(i); volume(b,6.2,'gable',9.8); band(b,0,0.5,'stone',0.08)
 fe=6 if i==0 else 15
 panels(b,fe,3,0.9,2.6,w=0.95,doors={1}); panels(b,fe,3,3.8,5.6,w=0.95)
 porch_cols(b,fe,width_frac=0.85,h=3.0,depth=1.9,ncols=4)
 gablet(b,fe,t=0.5,w=3.6,h0=5.4,h=9.6)
 dormer(b,b.cx,b.cy,6.4,w=1.3,d=1.4,h=1.2,yaw=0.3)
 # JUDGE r2: blank long side
 se=b.longest_edge(); panels(b,se,5,0.9,2.6,w=0.9); panels(b,se,5,3.8,5.6,w=0.9)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
