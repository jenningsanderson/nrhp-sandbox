#!/usr/bin/env python3
# 82001506 Nininger House, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82001506-*.pdf).
# Tudor Bungalow concrete block 1.5st 30x50ft incl veranda, longitudinal+cross gables, double-tier wrap veranda NE block piers, half-timber stucco gables, 3 chimneys; photos historic/E
# Match: LOBE/merged: old d22edcda contains exact 80 Hargadine, 186m2 vs 139m2 incl veranda; e57f8964 contains 102 S Pioneer rejected (NRHP point inside it, address sequence), 2ae0c00a 106 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='82001506'; EAVE=4.4; TOTAL=7.8; AZ=70
b=B(REF,wall=(0.70,0.62,0.52),roof=(0.35,0.32,0.29),trim=(0.90,0.86,0.78))
volume(b,4.4,'gable',7.8); band(b,0,0.55,'stone',0.09)
panels(b,1,3,0.9,2.7,w=0.95,doors={1}); panels(b,0,5,0.9,2.7,w=0.95)
porch_cols(b,1,width_frac=0.9,h=3.0,depth=2.0,ncols=4); porch_cols(b,0,width_frac=0.6,h=3.0,depth=1.8,ncols=4)
gablet(b,1,t=0.5,w=4.2,h0=3.9,h=7.6)
for x,y in [(-4,4),(3,-3),(5,5)]: b.chimney(x,y,h=8.2)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
