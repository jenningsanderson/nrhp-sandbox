#!/usr/bin/env python3
# 82003727 Wilkinson-Swem Building, Medford -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/82003727-*.pdf).
# 2st Eastlake brick 20x140ft, narrow Main facade, bay window above storefront; historic facade detail photo
# Match: REASSIGNED/SWAP bed7d04e contains 217/219 E Main, 6.0m frontage=20ft exact, depth 28.1m truncated vs 42.7m; old 39085149 contains 221/225 reassigned Tayler-Phipps, 8496d4ff 231 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='82003727'; EAVE=8.6; TOTAL=9.0; AZ=325 # JUDGE r1: azimuth to SE Main front/bay
b=B(REF,wall=(0.58,0.34,0.26),roof=(0.30,0.27,0.25),trim=(0.84,0.78,0.68))
volume(b,8.6,'flat'); band(b,4.0,4.35,'trim',0.16); band(b,8.0,8.75,'trim',0.26)
storefront(b,5,2,h=3.6,w=1.7); bay(b,5,t=0.5,w=3.4,depth=1.0,h0=4.4,h1=7.8)
panels(b,1,6,4.9,7.4,w=1.0); panels(b,3,6,4.9,7.4,w=1.0)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
