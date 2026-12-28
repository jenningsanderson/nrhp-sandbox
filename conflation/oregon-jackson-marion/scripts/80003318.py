#!/usr/bin/env python3
# 80003318 Eddings-Provost House, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/80003318-*.pdf).
# Queen Anne/Eastlake 36x32ft + west 2.5st polygonal bay, steep gables imbricated shingles, wraparound veranda tapered columns, stone foundation; photos north front/W
# Match: REASSIGNED 0a9db3f9 contains exact 364 Vista, 182m2 articulated vs 107m2+bay/veranda; old e28b832c 45m2 contains 364-1/2 fragment rejected, ff66ce2d 385 Pearl rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='80003318'; EAVE=6.0; TOTAL=10.4; AZ=90
b=B(REF,wall=(0.85,0.81,0.73),roof=(0.36,0.33,0.30),trim=(0.94,0.91,0.85))
volume(b,6.0,'gable',10.4); band(b,0,0.6,'stone',0.1)
panels(b,4,4,0.9,2.8,w=0.95,doors={2}); panels(b,4,4,3.9,5.7,w=0.95)
porch_cols(b,4,width_frac=0.9,h=3.1,depth=2.0,ncols=5)
gablet(b,4,t=0.5,w=4.6,h0=5.5,h=10.2); turret(b,-7,0,r=1.9,h=7.6,spire=2.6)
# JUDGE r1: blank side elevations
for e,c in [(0,4),(3,4),(7,3)]: panels(b,e,c,0.9,2.8,w=0.95); panels(b,e,c,3.9,5.7,w=0.9)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
