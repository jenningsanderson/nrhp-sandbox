#!/usr/bin/env python3
# 81000492 Frank E. Bybee House, Jacksonville -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/81000492-*.pdf).
# c1900 Rural Gothic T-plan 1.5st arm16x36+stem12x24ft, steep gables twin dormers NE, hip porch turned posts, white clapboard, attached 18x18ft ~45ft battered water tower hip roof; photos house/tower/gable
# Match: LOBE/merged: old f93f123b named Frank E. Bybee House contains 4491 W Main, 229m2 articulated T+tower vs ~116m2; e46df03b unaddressed neighbour rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='81000492'; EAVE=4.8; TOTAL=14.2; AZ=25
b=B(REF,wall=(0.88,0.85,0.78),roof=(0.38,0.35,0.32),trim=(0.95,0.93,0.88))
volume(b,4.8,'gable',8.8); band(b,0,0.45,'stone',0.07)
panels(b,15,4,0.9,2.7,w=0.9,doors={1}); panels(b,15,3,3.7,5.4,w=0.85)
porch_cols(b,15,width_frac=0.7,h=2.9,depth=1.8,ncols=4)
dormer(b,-2,3,5.6,w=1.1,d=1.2,h=1.0,yaw=0.44); dormer(b,2,5,5.6,w=1.1,d=1.2,h=1.0,yaw=0.44)
# attached battered water tower, SE lobe
b.box('wall',6,-4,0,11.5,5.2,5.2,yaw=0.44); cone(b,6,-4,4.0,11.5,14.2,mat='roof',n=4,phase=0.44)
# JUDGE r1: water-tower openings
b.box('glass',8.6,-1.4,8.5,10.5,1.0,0.15,yaw=0.44); b.box('glass',8.6,-1.4,4.5,6.5,1.0,0.15,yaw=0.44)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
