#!/usr/bin/env python3
# 81000509 Minto Houses, Salem -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/81000509-*.pdf).
# Ensemble: 841 John Minto 2st frame vernacular L-plan gable hip front porch; 835 Colonial Bungalow hip; 821 Douglas house; photos ensemble/841 S+E
# Match: ENSEMBLE: old 4be71a67 contains 821 + da5b30ee contains 835 + 868f89dc contains 841, all exact Saginaw addresses; 74248fd4 830 opposite rejected. GERS=821, other GERS recorded
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='81000509'; EAVE=6.0; TOTAL=9.4; AZ=180
b=B(REF,wall=(0.84,0.80,0.72),roof=(0.37,0.34,0.31),trim=(0.94,0.91,0.85))
# 821 (poly0)
volume(b,5.4,'gable',8.6); panels(b,8,3,0.9,2.7,w=0.95,doors={1}); panels(b,8,3,3.7,5.2,w=0.9); porch_cols(b,8,width_frac=0.7,h=2.9,depth=1.8,ncols=3)
# 835 bungalow (poly1)
b.set_poly(1); volume(b,4.2,'hip',7.0); panels(b,7,3,0.9,2.7,w=0.95,doors={1}); porch_cols(b,7,width_frac=0.8,h=2.9,depth=1.9,ncols=4); dormer(b,b.cx,b.cy,4.8,w=1.6,d=1.3,h=1.0,yaw=3.14)
# 841 John Minto (poly2)
b.set_poly(2); volume(b,6.0,'gable',9.4); panels(b,2,4,0.9,2.8,w=0.95,doors={1}); panels(b,2,4,3.9,5.7,w=0.95); porch_cols(b,2,width_frac=0.75,h=3.0,depth=1.9,ncols=4); b.chimney(3,0,h=10.0)  # JUDGE r1: chimney was floating (absolute coords)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
