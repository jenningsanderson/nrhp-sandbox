#!/usr/bin/env python3
# 96000172 Medford Central Firehall -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/96000172-*.pdf).
# 2st brick 50x100ft, corbeled corner tower, cast-concrete stringcourse, apparatus doors, arched upper windows; photos W/S historic
# Match: REASSIGNED 8ad64b3f 457m2 15.1x30.4m =50x100ft exact, 121 E 6th (110 renumbered/sequence); old 6d56009e Portal Brewing 1030m2 rejected, Woolworth 7239b107 rejected named
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='96000172'; EAVE=8.2; TOTAL=12.4; AZ=35
b=B(REF,wall=(0.55,0.30,0.22),roof=(0.30,0.28,0.26),trim=(0.80,0.76,0.68))
volume(b,8.2,'flat'); band(b,4.0,4.3,'trim',0.14); band(b,7.7,8.35,'trim',0.2)
storefront(b,3,3,h=3.6,w=2.6)  # apparatus doors, east front
for e,c in [(3,4),(2,7),(0,7)]: panels(b,e,c,4.9,7.3,w=1.0,arch=True)
# corbeled corner tower at SE corner
# JUDGE r1: tower was mid-facade; moved to front corner (edge3 end)
_tx,_ty=b.pts[3]; b.box('wall',_tx,_ty,0,10.6,3.0,3.0,yaw=0.61); cone(b,_tx,_ty,2.3,10.6,12.4,mat='roof',n=4,phase=0.61)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
