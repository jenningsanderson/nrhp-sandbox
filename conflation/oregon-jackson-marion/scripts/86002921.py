#!/usr/bin/env python3
# 86002921 Jackson County Courthouse, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/86002921-*.pdf).
# 3st+basement/attic Art Deco limestone 197x75ft, flat stepped roof, fluted pilasters, NE facade, eagles; photos facade/north/detail
# Match: REASSIGNED 4ebff3d6 named Jackson County Offices 1327m2 23.5x59.5m contains 10 S Oakdale vs 22.9x60.0m text; old 06dbf032 named courthouse fragment 727m2 rejected, 316f8c61 strip rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='86002921'; EAVE=12.6; TOTAL=14.2; AZ=35
b=B(REF,wall=(0.78,0.74,0.66),roof=(0.35,0.34,0.32),trim=(0.88,0.85,0.78))
volume(b,12.6,'flat'); band(b,0,1.2,'stone',0.1); band(b,4.2,4.45,'trim',0.12); band(b,8.4,8.65,'trim',0.12); band(b,12.2,12.75,'trim',0.22)
for e,c in [(3,3),(5,3),(13,3),(14,3)]:
 for h0 in (1.6,5.2,8.9): panels(b,e,c,h0,h0+2.2,w=1.0)
for e in (16,17):
 for h0 in (1.6,5.2,8.9): panels(b,e,6,h0,h0+2.2,w=1.0)
# stepped central pavilion on NE front + eagle blocks (abstracted, unlettered)
# JUDGE r1: blank pavilion box removed; pilaster strips + SW windows added
for e in (2,15):
 for h0 in (1.6,5.2,8.9): panels(b,e,6,h0,h0+2.2,w=1.0)
band(b,12.6,13.4,'trim',0.35)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
