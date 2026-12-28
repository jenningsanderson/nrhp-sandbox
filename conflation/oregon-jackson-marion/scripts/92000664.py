#!/usr/bin/env python3
# 92000664 Sweeney House, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/92000664-*.pdf).
# 2st French Renaissance, asymmetrical, high hip clipped gables, bullseye dormers, brick/stucco, multilight casements, 32x36ft+8ft alcove; photos W front/S/N
# Match: REASSIGNED f9e80d1f 109m2 9.7x12.8m at 2336 Table Rock (address point adjacent), vs 9.8x11.0m+alcove; old/nearest 0da2e3d1 contains 2386 rejected, de040a77/ef56db92 2402 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='92000664'; EAVE=6.4; TOTAL=10.2; AZ=250
b=B(REF,wall=(0.74,0.64,0.54),roof=(0.34,0.30,0.27),trim=(0.88,0.84,0.76))
volume(b,6.4,'hip',10.2); band(b,0,0.6,'stone',0.09); band(b,3.3,3.55,'trim',0.1)
panels(b,1,4,0.9,2.8,w=1.0,doors={1}); panels(b,1,4,3.9,5.9,w=1.0)
panels(b,3,3,0.9,2.8,w=1.0); panels(b,3,3,3.9,5.9,w=1.0)
dormer(b,-2,2,7.0,w=1.2,d=1.3,h=1.1,yaw=-2.84); dormer(b,3,-2,7.0,w=1.2,d=1.3,h=1.1,yaw=0.3)
b.chimney(2,1,h=10.6)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
