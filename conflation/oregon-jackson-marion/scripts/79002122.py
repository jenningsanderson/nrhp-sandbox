#!/usr/bin/env python3
# 79002122 Starkey-McCully Block, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/79002122-*.pdf).
# 2st brick 1867 originally 80x120ft, cast-iron arcade, trabeated 2nd openings, bracketed cornice/parapet, remaining northerly 70ft/10 bays; photos Court/Commercial historic
# Match: SLICES: old 4387dc35 contains 233 Commercial 8.4m slice + f1278f5b contains 223 14.1m slice, combined 22.5m frontage vs remaining ~21.3m, depth oversize rear; d4e809bb 247 claimed neighbour rejected. GERS=233, 223 GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='79002122'; EAVE=8.8; TOTAL=9.1; AZ=15 # JUDGE r1: azimuth to Commercial front
b=B(REF,wall=(0.60,0.38,0.30),roof=(0.32,0.30,0.28),trim=(0.84,0.78,0.68))
for i in (0,1):
 b.set_poly(i); volume(b,8.8,'flat'); band(b,4.1,4.45,'trim',0.16); band(b,8.2,8.95,'trim',0.26)
 fe=4; storefront(b,fe,2 if i==0 else 4,h=3.7,w=1.8); panels(b,fe,2 if i==0 else 4,5.2,7.8,w=1.1)
 panels(b,0,7,5.2,7.8,w=1.05)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
