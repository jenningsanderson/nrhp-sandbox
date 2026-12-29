#!/usr/bin/env python3
# 90000280 Tayler-Phipps Building, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/90000280-*.pdf).
# 2st Chicago/Commercial 50x85ft, glazed brick, pilasters, large 2nd double-hung, Carrara-glass storefront, awnings; photo SE front
# Match: REASSIGNED/SWAP 39085149 423m2 contains 221/225 E Main, 15.6x28.5m vs 15.2x25.9m; old 9d757716 contains 209/213 rejected, 23fe33d6 215 rejected oversize. 39085149 was Wilkinson held polygon
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='90000280'; EAVE=8.4; TOTAL=8.8; AZ=325 # JUDGE r1: azimuth to SE Main front
b=B(REF,wall=(0.72,0.62,0.52),roof=(0.32,0.30,0.28),trim=(0.86,0.82,0.74))
b.colors['glass']=(0.35,0.55,0.52)
volume(b,8.4,'flat'); band(b,3.9,4.25,'trim',0.16); band(b,7.9,8.55,'trim',0.24)
storefront(b,0,5,h=3.5,w=2.0); panels(b,0,6,4.9,7.5,w=1.25)
panels(b,1,6,4.9,7.5,w=1.1); panels(b,7,6,4.9,7.5,w=1.1)
porch_cols(b,0,width_frac=0.92,h=3.7,depth=1.1,ncols=6)  # awning
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
