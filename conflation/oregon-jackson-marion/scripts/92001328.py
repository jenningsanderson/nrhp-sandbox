#!/usr/bin/env python3
# 92001328 Peerless Rooms Building, Ashland -- MANUAL bespoke re-sculpt, Oregon Jackson/Marion held rematch 2026-12-28.
# Evidence read/viewed 2026-12-28: nomination Text PDF (Section 7) + Photos PDF
# pages viewed (cache conflation/oregon-jackson-marion/cache/92001328-*.pdf).
# 2st vernacular brick commercial 25x65ft, flat roof cornice band, dual storefront transoms, paired arch-top 2nd windows; historic photo
# Match: LOBE/merged: old 0d765a37 named Peerless Hotel contains 243 4th, width 8.1m vs 7.6m, length 25.8m vs 19.8m rear addition merged; 4350317d 233/237 and 65fdf406 Peerless Restaurant 265 rejected
# Latest Overture 2026-12-16.0 via STAC, per-target +1km envelope (phase1.json).
import sys,math
sys.path.insert(0,'conflation/oregon-jackson-marion/scripts'); sys.path.insert(0,'pipeline/manual')
from _builder import B,finish,ROOT,HERE
from _helpers import *
REF='92001328'; EAVE=7.8; TOTAL=8.1; AZ=350
b=B(REF,wall=(0.56,0.33,0.25),roof=(0.31,0.29,0.27),trim=(0.82,0.76,0.66))
volume(b,7.8,'flat'); band(b,3.7,4.0,'trim',0.14); band(b,7.3,7.95,'trim',0.22)
storefront(b,2,2,h=3.4,w=2.0); panels(b,2,4,4.7,7.0,w=0.95,arch=True)
panels(b,1,6,4.7,7.0,w=0.95,arch=True); panels(b,3,6,4.7,7.0,w=0.95)
n=sys.argv[1] if len(sys.argv)>1 else '1'
county='jackson' if REF in ('86002921','96000172','90000280','82003727','80003319','88001115','91000043','92000664','92001328','98000626','82001506','80003318','96000629','91000168','92001331','81000492') else 'marion'
from _builder import CHOSEN
finish(b,ROOT/f'models/oregon/{county}/models-by-gers/{CHOSEN[REF][0]}.gltf',f'{REF}-render{n}.png',az=AZ)
